"""Generate the paper's empirical figures and tables without fitting any models.

Run with the project Python from any directory. The matched comparisons are
independently reconstructed from campaign curves and checked against the CSVs.
"""
from collections import defaultdict
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT = ROOT / "manuscript"
DATASETS = ["IOT_23", "TON_IOT", "GOTHAM_2025", "CTU_13", "N_BAIOT", "UNSW_IOT_ATTACK_FLOWS"]
STRATA = DATASETS[:-1] + ["UNSW_IOT_ATTACK_FLOWS_G1", "UNSW_IOT_ATTACK_FLOWS_G2"]
SHORT = ["IoT-23", "TON_IoT", "Gotham", "CTU-13", "N-BaIoT", "UNSW G1", "UNSW G2"]
MATCH = "MEAN_ENSEMBLE_SAME_CALIBRATION"
METHODS = {MATCH: "Mean-ensemble local branch (same calibration as PACE)",
           "KITNET": "KitNET", "DIOT": "DIoT (flow-symbol adaptation)",
           "MCDE": "MCDE (primary-source adaptation)"}
CELLS = [(a,n) for a in (0.01,0.05) for n in (100,400)]
COLORS = ["#126486", "#b94925"]


def table(name, fresh=False):
    directory = ROOT / "results"
    if fresh:
        directory /= "confirmation"
    with (directory / "tables" / f"{name}.csv").open() as src:
        return list(csv.DictReader(src))


def recordings():
    grouped = defaultdict(dict)
    for file in sorted((ROOT / "outputs/campaigns").glob("*/*/results.json")):
        artifact = json.loads(file.read_text())
        assert artifact["verification_state"] == "VERIFIED" and artifact["source_verification"] == "STRICT"
        settings = artifact["scientific_configuration"]
        n = settings["local_detectors"]["local_training_rows"]
        alpha = {"ALPHA_001":0.01, "ALPHA_005":0.05}[settings["alpha"]]
        if (alpha,n) not in CELLS:
            continue
        for target in artifact["outcome"]["targets"]:
            fresh = target["study_stratum"] == "IOT_23_FRESH"
            key = (target["study_stratum"], target["target"]["dataset"], target["target"]["name"])
            group = grouped[fresh,alpha,n,key]
            existing = group.setdefault(target["seed"], target)
            assert target == existing
    assert all(set(s) == {31,32,33} for s in grouped.values())
    return grouped


def curve_value(points, rate, tolerance):
    best = {}
    for p in points:
        x = p["false_alert_rate"]
        best[x] = max(best.get(x,0), np.mean(p["detection_rates"]))
    xs = np.array(sorted(best))
    ys = np.maximum.accumulate([best[x] for x in xs])
    near = np.argmin(abs(xs-rate))
    if abs(xs[near]-rate) <= tolerance:
        return ys[near]
    if xs[0] < rate < xs[-1]:
        return np.interp(rate, xs, ys)
    return np.nan


def target_statistics(seeds, method, rate, alpha):
    values = []
    for row in seeds.values():
        read = []
        for name in ["PACE", method]:
            points = next(c["points"] for c in row["curves"] if c["method"] == name)
            nominal = next(p for p in points if p["nominal_budget"] == alpha)
            read.extend([curve_value(points,rate,0.5/row["benign_test_rows"]),
                         np.mean(nominal["detection_rates"]),nominal["false_alert_rate"]])
        values.append(read)
    return np.mean(values,axis=0)


def interval(gains):
    rng = np.random.default_rng(314159)
    samples = np.zeros(10000)
    for dataset in DATASETS:
        obs = [gain for (_,ds,name),gain in sorted(gains.items(),key=lambda kv: kv[0][2]) if ds==dataset]
        if obs:
            samples += rng.choice(obs,(10000,len(obs))).sum(axis=1)/len(gains)
    return np.quantile(samples,[0.025,0.975])


def percent(value):
    return f"{100*float(value):.2f}"


def rows_file(name,rows):
    text = "\n".join(" & ".join(map(str,row)) + r" \\" for row in rows) + "\n" + r"\bottomrule" + "\n"
    (MANUSCRIPT / "tables" / f"{name}.tex").write_text(text)


def checked_tables(grouped):
    gains_by_cell = {}
    external, nominal, primary = [], [], []
    for fresh in (False,True):
        official = table("fixed-fpr-comparison",fresh)
        for alpha,n in CELLS:
            cohort = {key:s for (conf,a,b,key),s in grouped.items() if (conf,a,b)==(fresh,alpha,n)}
            assert len(cohort) == (5 if fresh else 58)
            for method,name in METHODS.items():
                for rate_label,rate in [("0.5 alpha",alpha/2),("alpha",alpha),("2 alpha",2*alpha)]:
                    results = {k:target_statistics(s,method,rate,alpha) for k,s in cohort.items()}
                    gains = {k:v[0]-v[3] for k,v in results.items() if np.isfinite(v[0]+v[3])}
                    row = next(r for r in official if (float(r["alpha"]),int(r["local_rows"]),
                               r["comparator"],r["fpr_level"])==(alpha,n,name,rate_label))
                    assert len(gains)==int(row["matched_targets"])
                    if not gains:
                        continue
                    lo,hi = interval(gains)
                    delta = np.mean(list(gains.values()))
                    observed = [np.mean([results[k][i] for k in gains]) for i in (0,3)]
                    for field,value in zip(("pace_detection_at_level","comparator_detection_at_level",
                           "detection_difference_matched","matched_lower","matched_upper"),[*observed,delta,lo,hi]):
                        assert abs(value-float(row[field])) < 5.1e-7, (name,field,value,row)
                    if fresh or rate_label!="alpha":
                        continue
                    columns = [f"{int(alpha*100)}",str(n),len(gains),*map(percent,observed),percent(delta),
                               f"[{percent(lo)}, {percent(hi)}]"]
                    harm = sum(g < -.01 for g in gains.values())
                    severe = sum(g < -.05 for g in gains.values())
                    if method == MATCH:
                        primary.append(columns)
                        gains_by_cell[alpha,n]=gains
                    else:
                        external.append([{"KITNET":"KitNET","DIOT":"DIoT","MCDE":"MCDE"}[method],
                                         *columns,f"{harm}/{severe}"])
                    if method==MATCH:
                        means = np.mean(list(results.values()),axis=0)
                        nominal.append([int(alpha*100),n,*map(percent,means[[1,4,2,5]])])
    rows_file("primary",primary)
    rows_file("external",external)
    rows_file("nominal",nominal)
    return gains_by_cell


def finish(fig,name):
    fig.savefig(MANUSCRIPT / "figures" / f"{name}.pdf",bbox_inches="tight",
                metadata={"CreationDate":None,"ModDate":None})
    plt.close(fig)


def plots(gains):
    fig,axes = plt.subplots(1,4,figsize=(7.5,2.65),sharey=True,sharex=True,layout="constrained")
    for (a,n),ax in zip(CELLS,axes):
        for yi,st in enumerate(STRATA):
            vals = sorted(100*v for (s,_,_),v in gains[a,n].items() if s==st)
            ys = yi + np.linspace(-.19,.19,len(vals)) if len(vals)>1 else [yi]*len(vals)
            ax.scatter(vals,ys,s=12,alpha=.75,color=COLORS[int(st=="TON_IOT")],linewidth=0)
        ax.axvline(0,color="0.4",lw=.7,zorder=0)
        ax.set_title(f"FPR {a:.0%}, N={n}",fontsize=8)
        ax.set_xticks([0,20,40])
    axes[0].set_yticks(range(len(SHORT)), SHORT)
    axes[0].invert_yaxis()
    fig.supxlabel("Matched detection gain over the mean-local comparator (percentage points)",fontsize=9)
    finish(fig,"target-gains")

    records = table("targets")
    fig,axes=plt.subplots(1,2,figsize=(6.8,2.5),sharey=True,layout="constrained")
    for a,ax in zip((.01,.05),axes):
        for i,n in enumerate((100,400)):
            vals = sorted(100*float(r["pace_nominal_false_alert"]) for r in records
                          if (float(r["alpha"]),int(r["local_rows"]))==(a,n))
            ax.step([0,*vals],[0,*(np.arange(1,len(vals)+1)/len(vals))],where="post",
                    label=f"N = {n}",color=COLORS[i],linestyle=["-","--"][i])
        ax.axvline(a*100,color="0.3",lw=.9,ls=":",label="Nominal")
        ax.set(title=f"Nominal FPR {a:.0%}",xlabel="Realized target FPR (%)",xlim=(-1,69))
    axes[0].set_ylabel("Fraction of targets")
    axes[1].legend(loc="lower right",frameon=False,fontsize=8)
    finish(fig,"false-alert-distribution")

    records = table("scaling")
    fig,axes=plt.subplots(1,3,figsize=(7.5,2.65),sharey=True,layout="constrained")
    for kind,total,ax in zip(["universal_robustness","broad_scaling","high_resource"],[58,47,15],axes):
        for i,a in enumerate((.01,.05)):
            data=sorted((r for r in records if r["analysis"]==kind and float(r["alpha"])==a
                         and r["cohort"]=="targets supported at every budget"),key=lambda r:int(r["local_rows"]))
            x=np.arange(len(data))+(i-.5)*.13
            midpoint=np.array([100*float(r["gain"]) for r in data])
            lo=np.array([100*float(r["lower"]) for r in data])
            hi=np.array([100*float(r["upper"]) for r in data])
            ax.errorbar(x,midpoint,[midpoint-lo,hi-midpoint],capsize=2,color=COLORS[i],
                        marker=["o","s"][i],ls=["-","--"][i],ms=3,label=f"{a:.0%} ({data[0]['supported_targets']})")
        ax.axhline(0,color=".4",lw=.7,zorder=0)
        ax.set_xticks(range(len(data)),[f"{int(r['local_rows']):,}" for r in data],rotation=25)
        ax.set(title=f"{total} eligible targets",xlabel="Local fitting rows")
        ax.legend(fontsize=7,frameon=False,title="FPR (paired targets)",title_fontsize=7)
    axes[0].set_ylabel("Matched gain (pp)")
    finish(fig,"budget-scaling")




def architecture():
    fig, ax = plt.subplots(figsize=(7.4, 3.05))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    centers = (.104, .375, .650, .894)
    headings = ("Offline", "Target onboarding", "Calibration on C", "Inference")
    for x, heading in zip(centers, headings, strict=True):
        ax.text(x, .93, heading, ha="center", va="center", weight="bold", fontsize=9)

    colors = ("#dbeef5", "#f4e9d3", "#f6ded6")
    ys = (.72, .47, .22)
    onboarding = (
        "Peer-wise evidence\nReference margins to $R$",
        "Local anchor\nFit on $T_N$, reference to $R$",
        "Auxiliary bank\nFeature, rarity, response",
    )
    calibration = (
        "Peer thresholds\nBudget $(1-r)\\alpha$",
        "Anchor threshold\nBudget $a_0r\\alpha$",
        "Bank thresholds\nBudget $(1-a_0)r\\alpha$",
    )

    def box(x, y, w, height, label, color):
        ax.add_patch(FancyBboxPatch((x-w/2, y-height/2), w, height,
                     boxstyle="round,pad=.008,rounding_size=.013",
                     facecolor=color, edgecolor="#60717b", linewidth=.7))
        ax.text(x, y, label, va="center", ha="center", fontsize=8, linespacing=1.2)

    def arrow(start, end):
        ax.annotate("", xy=end, xytext=start,
                    arrowprops={"arrowstyle": "->", "lw": .8, "color": "#526370"})

    box(.104, .72, .175, .17, "Fixed peer MLPs\nLabeled peer data", "#f3f6f7")
    arrow((.195, .72), (.237, .72))
    for y, score, threshold, color in zip(ys, onboarding, calibration, colors, strict=True):
        box(.375, y, .260, .17, score, color)
        box(.650, y, .225, .17, threshold, color)
        arrow((.513, y), (.532, y))
    box(.894, .47, .18, .22, "Score new record\nAlert if any\nchannel fires", "#e8edf0")
    for y, end_y in zip(ys, (.535, .47, .405), strict=True):
        arrow((.770, y), (.800, end_y))
    ax.text(.51, .045, "Use $R$ to transform expert scores. Select multipliers on folds and refit thresholds on all of $C$.",
            ha="center", va="center", color="#485963", fontsize=7.5)
    finish(fig, "architecture")


def operating_points():
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.0), sharey=True, layout="constrained")
    records = table("operating-points")
    styles = [
        ("PACE", "PACE", "#126486", "-", "o"),
        (METHODS[MATCH], "Mean-local control", "#545b62", "--", "s"),
        (METHODS["MCDE"], "MCDE", "#b94925", "-.", "D"),
        (METHODS["KITNET"], "KitNET", "#885493", ":", "^"),
        (METHODS["DIOT"], "DIoT", "#457353", "--", "v"),
    ]
    for n, ax in zip((100, 400), axes, strict=True):
        for method, label, color, line, marker in styles:
            data = sorted((r for r in records if r["method"] == method and int(r["local_rows"]) == n),
                          key=lambda r: float(r["nominal_budget"]))
            x = np.asarray([100 * float(r["false_alert_rate"]) for r in data])
            y = np.asarray([100 * float(r["detection_rate"]) for r in data])
            nominal = [i for i, r in enumerate(data) if float(r["nominal_budget"]) in (.01, .05)]
            ax.plot(x, y, linestyle=line, color=color, label=label, lw=1.25)
            ax.plot(x[nominal], y[nominal], marker=marker, ls="none",
                    mfc="white", mec=color, ms=4)
        ax.set(title=f"N = {n} local fitting rows", xlabel="Mean realized FPR (%)",
               xlim=(0, 12), ylim=(22, 97))
        ax.axvline(1, color=".72", linestyle=":", lw=.6)
        ax.axvline(5, color=".72", linestyle=":", lw=.6)
        ax.grid(alpha=.22)
    axes[0].set_ylabel("Macro TPR (%)")
    axes[0].legend(loc="lower right", frameon=False, fontsize=7)
    finish(fig, "operating-points")


def additional_tables():
    variant_rows = []
    fixed = table("fixed-fpr-comparison")
    variants = [
        ("Anchor-only collapse", "anchor collapse"),
        ("In-sample block maxima", "with in-sample block-maximum"),
        ("Pooled conformal rank", "pooled conformal-rank"),
        ("Forward-chained calibration", "forward-chaining"),
        ("Without Gaussian expert", "without the Gaussian"),
    ]
    for label, fragment in variants:
        cells = []
        for alpha, n in CELLS:
            r, = [row for row in fixed if row["fpr_level"] == "alpha"
                  and float(row["alpha"]) == alpha and int(row["local_rows"]) == n
                  and fragment.lower() in row["comparator"].lower()]
            cells.append(f'{percent(r["detection_difference_matched"])} '
                         f'[{percent(r["matched_lower"])}, {percent(r["matched_upper"])}]')
        variant_rows.append([label, *cells])
    rows_file("ablation-matched", variant_rows)

    nominal = table("operating-points")
    external_rows = []
    for alpha, n in CELLS:
        values = []
        for method in ("KITNET", "DIOT", "MCDE"):
            r, = [row for row in nominal if float(row["nominal_budget"]) == alpha
                  and int(row["local_rows"]) == n and row["method"] == METHODS[method]]
            values.append(f'{percent(r["detection_rate"])} / {percent(r["false_alert_rate"])}')
        external_rows.append([f"{100*alpha:.0f}", n, *values])
    rows_file("external-nominal", external_rows)

    neighborhood = []
    for alpha, n in CELLS:
        estimates = []
        for level in ("0.5 alpha", "alpha", "2 alpha"):
            r, = [row for row in fixed if float(row["alpha"]) == alpha
                  and int(row["local_rows"]) == n and row["fpr_level"] == level
                  and row["comparator"] == METHODS[MATCH]]
            estimates.extend((percent(r["detection_difference_matched"]), r["matched_targets"]))
        neighborhood.append([f"{100*alpha:.0f}", n, *estimates])
    rows_file("support-neighborhood", neighborhood)


if __name__=="__main__":
    plt.rcParams.update({"font.size":8,"axes.spines.top":False,"axes.spines.right":False,
                         "pdf.fonttype":42,"axes.titlesize":9})
    plots(checked_tables(recordings()))
    architecture()
    operating_points()
    additional_tables()
