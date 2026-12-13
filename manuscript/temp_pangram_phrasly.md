# Pangram-flagged passages and Phrasly revisions

- Pangram report: https://www.pangram.com/history/4b5d0559-3422-4d0c-8d1e-68b8cc9b41dd (reported 42% AI; 12 parts, 504 text segments)
- Phrasly configuration: Mode Ultra, Strength Gentle, Style Academic (Text settings left at defaults)
- Original text is the LaTeX source of the flagged sentences, verbatim, so citations, math and macros are preserved in context.
- Updated versions are the unmodified output returned by Phrasly.

## Passage 001 — Abstract

**Source file:** `main.tex`

**Location:** Abstract; paragraph 1 of that section; sentences 1–13 of 13

**Original Pangram-flagged text:**

A new Internet of Things (IoT) deployment may need to detect attacks seen elsewhere before any local attacks have been labeled. Averaging transferred classifier scores can dilute a specialist's response, while even strong classifiers can miss deviations specific to the new environment. Peer-Wise Calibrated Experts (PACE) retains each fixed classifier's decision at a target-specific threshold. Two local channels model anomalies in traffic features and in patterns of peer responses using trusted benign observations. Within each of the three channels, cross-fitting estimates how often at least one expert raises an alert. The evaluation covers 58 tasks across six public corpora. Local fitting uses 100 or 400 benign records, with additional benign data for standardization, reference construction and calibration. At retrospectively matched realized false-positive rates (FPRs) of 1\% and 5\%, PACE improves target-macro detection over a same-calibration mean-local control by 2.61--3.29 percentage points, reducing macro-weighted missed detections by approximately 18--26\%. All four paired 95\% intervals favor PACE on the 33--48 supported targets per comparison. With local decisions held fixed at each nominal budget, retaining individual peer decisions improves detection over mean fusion by 2.19--2.36 points at 1\% realized FPR. Gains over an adapted Mode-Calibrated Dual-Evidence Detector range from 6.43 to 7.90 points on pair-specific subsets. Superiority was not established on additional IoT-23 captures with near-saturated control detection. Realized FPR reached 67\% on one capture, underscoring the importance of representative benign calibration data.

**Updated Phrasly version:**

For an IoT deployment in a new location, it will be desirable to recognize intrusions detected at other sites, prior to labelling examples at the local site. Taking the mean score of transferred classifiers may blunt the performance of well-tuned experts, and all classifiers may fail to recognize some abnormal behavior. Therefore, in PACE, all fixed classifiers are retained, applying an appropriate cut-off to each. Two channels detect abnormal values of measured quantities and unusual behavior of peers' responses, based on trusted examples of normal behavior. For each of the 3 channels, the proportion of observations flagged by 1 or more experts is estimated by cross-fitting. Experiments are conducted on 58 problems from 6 data sets. 100 or 400 local examples of normal behavior are fitted, plus further normal examples for standardizing, to provide peers and to calibrate cut-offs. For comparable realized FPRs of 1\% and 5\%, PACE gives 2.61--3.29 percentage points higher target-macro rates than the corresponding mean of local classifiers. This corresponds to a decrease in the macro-averaged rate of missed intrusions of 18--26\%. All 95\% confidence intervals are one-sided in favor of PACE, for 33--48 targets. Keeping all peers' decisions, rather than taking the mean score, gives 2.19--2.36 points higher rates for 1\% realized FPR. Compared with an appropriately modified MCDED, rates are 6.43--7.90 points higher for the subset of targets available in pairs. PACE could not be shown to be superior for further captures from the IoT-23 data set, where the control gave close to 100\% detection. As high as 67\% realized FPR occurred for one data set, emphasizing the desirability of adequate local normal data.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore target thresholds, reference role, matched control, paired intervals, local decisions and capture scope. Keep the abstract within 250 words.

**Final integrated version:**

A new Internet of Things (IoT) deployment may need to recognize intrusions detected elsewhere before local examples are labeled. Taking the mean score of transferred classifiers may blunt the performance of well-tuned experts, and all classifiers may fail to recognize some abnormal behavior. Peer-Wise Calibrated Experts (PACE) retains each fixed classifier at a target-specific threshold. Two local channels detect unusual traffic features and peer responses using trusted benign examples. For each of the 3 channels, the proportion of benign observations flagged by 1 or more experts is estimated by cross-fitting. Experiments cover 58 tasks across six public corpora. Local fitting uses 100 or 400 benign records, with additional benign data for standardization, reference construction and calibration. At retrospectively matched realized false-positive rates (FPRs) of 1\% and 5\%, PACE gives 2.61--3.29 percentage points higher target-macro detection than the same-calibration mean-local control. Macro-weighted miss rates decrease by approximately 18--26\%. All four paired 95\% intervals favor PACE on 33--48 supported targets per comparison. With local decisions fixed at each nominal budget, retaining individual peer decisions improves detection over mean fusion by 2.19--2.36 points at 1\% realized FPR. Compared with an adapted Mode-Calibrated Dual-Evidence Detector, detection is 6.43--7.90 points higher on pair-specific subsets. Superiority was not established on additional IoT-23 captures with near-saturated control detection. Realized FPR reached 67\% on one capture, emphasizing the importance of representative benign calibration data.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 002 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 1 of that section; sentences 1–5 of 5

**Original Pangram-flagged text:**

Traffic that is routine for one Internet of Things (IoT) device can be unusual for another. Differences in devices, protocols and operating conditions complicate intrusion detection \citep{iot2025review,jisa2025iotreview}. A compromised device can join a botnet and attack resources inside or outside its network \citep{nbaiot2018}. Yet even a small false-positive rate (FPR) can generate many alerts when benign traffic predominates \citep{sommer2010closed,saito2015precision}. Collaboration offers a way to reuse knowledge of attacks observed on other networks if transferred detectors can be adapted to local traffic \citep{jisa2025collaboration}.

**Updated Phrasly version:**

What constitutes normal traffic will vary from device to device, and so will what is considered anomalous. The variety of hardware, protocols and other factors makes this a difficult problem to solve in general \citep{iot2025review,jisa2025iotreview}. Once infected, an IoT device may participate in attacks on local or external targets \citep{nbaiot2018}. Given the large volume of normal traffic to be monitored, even a modest FPR may result in an unacceptable number of false alarms \citep{sommer2010closed,saito2015precision}. It would therefore be advantageous to leverage information about attacks seen elsewhere, provided detectors trained on remote data can be suitably adjusted.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Define abbreviations in main text and restore botnet context and collaboration citation.

**Final integrated version:**

What constitutes normal traffic will vary from one Internet of Things (IoT) device to another, and so will what is considered anomalous. The variety of hardware, protocols and other factors makes intrusion detection a difficult problem to solve in general \citep{iot2025review,jisa2025iotreview}. Once infected, an IoT device may join a botnet and participate in attacks on local or external targets \citep{nbaiot2018}. Given the large volume of normal traffic to be monitored, even a modest false-positive rate (FPR) may result in an unacceptable number of false alarms \citep{sommer2010closed,saito2015precision}. It would therefore be advantageous to leverage information about attacks seen elsewhere, provided detectors trained on remote data can be suitably adjusted \citep{jisa2025collaboration}.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 003 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 2 of that section; sentences 1–1 of 4

**Original Pangram-flagged text:**

In some cases, trusted benign observations are available as the new environment is commissioned, prior to seeing and labeling representative attacks.

**Updated Phrasly version:**

Trusted examples of normal behavior at the target site may be obtainable when deploying equipment. There will generally be time before any attacks occur, and so before labeled examples become available.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Avoid assuming an attack-free interval.

**Final integrated version:**

Trusted examples of normal behavior at the target site may be obtainable when deploying equipment. Representative attacks may only be labeled later.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 004 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 3 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

Federated learning, domain adaptation and hybrid detection offer several ways to transfer or supplement attack knowledge \citep{diot2019,nguyen2025fedmse,osdn2024,layeghy2023dinids,yue2026mcde}. At commissioning, however, compatible classifiers may already be available while another round of training is impractical. Averaging their scores can dilute a specialist's response. A peer with a long benign score tail can dominate an unadjusted maximum \citep{zimek2014,bridges2017threshold}. Even if each response is preserved, all peers may overlook a deviation specific to the target.

**Updated Phrasly version:**

A range of techniques has been proposed to transfer information about attacks from other sources, or to combine such information with local training \citep{diot2019,nguyen2025fedmse,osdn2024,layeghy2023dinids,yue2026mcde}. On the other hand, if there are suitable classifiers already trained when the system is commissioned, retraining may be undesirable. Taking a mean of peer outputs would reduce the impact of any individual expert. Alternatively, taking an unadjusted maximum would give undue weight to any peer with a long tail of scores under normal conditions \citep{zimek2014,bridges2017threshold}. Furthermore, all peers may fail to respond strongly to some abnormality characteristic of the target.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Keep named approaches and qualify dominance. Federated benign-only models need no labeled source attacks.

**Final integrated version:**

A range of techniques including federated learning, domain adaptation and hybrid detection has been proposed to learn from traffic at other sites or to combine transferred attack knowledge with local training \citep{diot2019,nguyen2025fedmse,osdn2024,layeghy2023dinids,yue2026mcde}. On the other hand, if there are suitable classifiers already trained when the system is commissioned, retraining may be undesirable. Taking a mean of peer outputs would reduce the impact of any individual expert. Alternatively, taking an unadjusted maximum can give undue weight to any peer with a long tail of scores under normal conditions \citep{zimek2014,bridges2017threshold}. Furthermore, all peers may fail to respond strongly to some abnormality characteristic of the target.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 005 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 4 of that section; sentences 1–2 of 2

**Original Pangram-flagged text:**

The problem is to preserve each peer's ability to trigger an alert, detect local deviations and account for overlapping alerts using only benign target data for adaptation. PACE separates these tasks at the decision level.

**Updated Phrasly version:**

Accordingly, we wish to retain the sensitivity of each peer to its target anomalies, remain sensitive to other abnormalities at the target, and appropriately combine possibly overlapping indications of attack. Only normal examples from the target are assumed to be available. PACE addresses each requirement separately.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Remove author pronoun and specify individual alert decisions and adaptation scope.

**Final integrated version:**

Accordingly, the aim is to retain each peer's ability to trigger an alert, remain sensitive to other abnormalities at the target, and appropriately combine possibly overlapping indications of attack. Only normal examples from the target are assumed to be available for adaptation. PACE addresses each requirement separately at the decision level.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 006 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 5 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

\textbf{Peer-wise decisions.} PACE adapts each supervised classifier's threshold to the target while keeping its learned parameters fixed. \textbf{Complementary local evidence.} An anomaly anchor summarizes feature deviations. An auxiliary expert bank retains specialized scores, including a model of unusual peer responses that can alert even when no peer crosses its own threshold. \textbf{Channel calibration.} Within each channel, cross-fitting estimates the fraction of benign records that trigger at least one expert, counting overlapping alerts once. \textbf{Controlled validation.} Across 58 tasks from six public corpora, separate comparisons vary the local architecture or peer fusion. Paired estimates quantify detection gains and target-level losses at comparable measured FPRs. \textbf{Applicability and operational behavior.} Further studies consider detection headroom, fitting budgets, withheld attack-family supervision, temporal calibration stability, computational requirements, and previously unused target captures.

**Updated Phrasly version:**

\textbf{Peer-wise decisions.} The decision threshold of each peer is adjusted based on the target normal data, with all other model parameters unchanged. \textbf{Complementary local evidence.} Deviations in the features are measured relative to an anomaly anchor. In addition, scores of a number of local experts are retained, one of which responds strongly to atypical values of the peer outputs. Hence an alarm may still be raised if all peer decisions are below their respective thresholds. \textbf{Channel calibration.} For each channel, the proportion of normal instances raising one or more expert alarms is estimated by cross-fitting. \textbf{Controlled validation.} 58 classification tasks constructed from 6 publicly available data sets allow various local models and methods of combining peer information to be compared. For each change, paired differences estimate the improvement in detection and degradation at the target, for similar empirically determined FPR. \textbf{Applicability and behavior.} Various issues are investigated, including the margin remaining for undetected attacks, the amount of data required for calibration, the effect of excluding attacks of the same family as those used to train a peer, stability over time, running time, and application to additional target data.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Preserve five items, anchor, overlapping alerts, separate controls, local fitting, family exclusion and new captures.

**Final integrated version:**

\item \textbf{Peer-wise decisions.} The decision threshold of each peer is adjusted based on normal data at the target, with all other model parameters unchanged.
\item \textbf{Complementary local evidence.} An anomaly anchor summarizes deviations in the features. In addition, scores of several experts in an auxiliary bank are retained, one of which responds strongly to atypical values of the peer outputs. Hence an alarm may still be raised if all peer scores are below their respective thresholds.
\item \textbf{Channel calibration.} For each channel, the proportion of normal instances raising one or more expert alarms is estimated by cross-fitting, counting each instance once.
\item \textbf{Controlled validation.} Across 58 tasks from six public corpora, separate comparisons vary the local architecture or peer fusion. For each change, paired differences estimate detection gains and target-level losses at similar empirically determined FPRs.
\item \textbf{Applicability and behavior.} Various issues are investigated, including detection headroom, local fitting budgets, the effect of withholding attack families from peer training, calibration stability over time, running time, and application to previously unused target captures.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 007 — Introduction

**Source file:** `sections/introduction.tex`

**Location:** Introduction; paragraph 6 of that section; sentences 1–4 of 5

**Original Pangram-flagged text:**

On supported subsets, the four primary gains of 2.61--3.29 percentage points (pp) reduce the macro-weighted miss rate by approximately 18--26\% relative to the mean-local control. The largest gains occur where the control leaves substantial detection headroom. Matching measured FPRs retrospectively leaves a separate operational question open. Will thresholds fitted on earlier benign traffic maintain the intended alert rate?

**Updated Phrasly version:**

For the eligible subsets, the average improvements of 2.61--3.29 pp correspond to an 18--26\% reduction in the macro-weighted miss rate compared with the mean-local baseline. As expected, improvements will tend to be greatest where there is most room for improvement under the baseline. However, this analysis conditions on realized FPRs; it remains to be seen whether thresholds determined using past benign data would achieve the desired false positive rate in operation.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Specify support, pp and retrospective headroom.

**Final integrated version:**

For the supported subsets, the four primary gains of 2.61--3.29 percentage points (pp) correspond to an approximately 18--26\% reduction in the macro-weighted miss rate compared with the mean-local baseline. Improvements were greatest where the baseline left substantial detection headroom. However, this analysis retrospectively matches realized FPRs. It remains to be seen whether thresholds determined using past benign data would achieve the desired false positive rate in operation.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 008 — Benign-only monitoring and collaborative learning

**Source file:** `sections/related-work.tex`

**Location:** Benign-only monitoring and collaborative learning; paragraph 2 of that section; sentences 6–10 of 10

**Original Pangram-flagged text:**

These methods make collaboration part of fitting the detector or its representation. PACE starts from a library trained separately at its sources. With compatible model inputs and a fixed scaler, target adaptation estimates score references, local models, and thresholds from benign traffic without another round of aggregation. This provides a decision-level mechanism for reusing heterogeneous supervised models alongside federated learning infrastructure while preserving their individual decision functions. The trusted-peer setting is narrower than the security model of collaborative systems that explicitly address malicious clients or poisoned updates \citep{jisa2025collaboration}.

**Updated Phrasly version:**

All of these approaches involve some collaboration in learning either the detector itself or a suitable input representation. In particular, PACE assumes access to pre-trained models from each peer. Provided these can accept a common input format, all parameters required for scoring, modeling and setting thresholds can then be learned on local benign examples only. Thus it allows combination of a range of pre-trained supervised detectors at the level of their outputs, complementing existing approaches based on federated learning, but retaining the original local detectors. Of course, this assumes only a benign set of peers, in contrast to various schemes robust to adversarial peers \citep{jisa2025collaboration}.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore shared scaler, fixed peers, local estimates and trusted peer boundary.

**Final integrated version:**

All of these approaches involve some collaboration in learning either the detector itself or a suitable input representation. PACE assumes access to models trained separately at each peer. Provided these can accept a common input format with a fixed shared scaler, target score references, local models and thresholds can then be learned on local benign examples only. Thus it allows combination of a range of pre-trained supervised detectors at the level of their outputs, complementing existing approaches based on federated learning, but retaining the individual peer decision functions. This assumes trusted peers, whereas other schemes explicitly address malicious clients or poisoned updates \citep{jisa2025collaboration}.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 009 — Empirical calibration, conformal tests, and distribution shift

**Source file:** `sections/related-work.tex`

**Location:** Empirical calibration, conformal tests, and distribution shift; paragraph 4 of that section; sentences 2–4 of 4

**Original Pangram-flagged text:**

The distinctive choice in PACE is to retain fixed peers as individual decision makers while also treating their response vector as a representation of benign target behavior. Separate cross-fitted thresholds let feature and response anomalies contribute alongside supervised alerts. Two controlled comparisons test this design at matched realized FPRs by changing the local architecture with peers fixed and changing peer fusion with local channels fixed.

**Updated Phrasly version:**

Thus, in PACE, the peers retain their own independent threshold decisions. In addition, the set of peer responses provides an input representation capturing aspects of normal behavior at the target. Thresholds, independently cross-fit, can therefore detect deviations both in other features and in the peer responses. We examine the effect of each extension, keeping the rest of the system constant, in two experiments, again matching the overall achieved FPR.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Remove first person and restore both controlled interventions without implying statistical independence.

**Final integrated version:**

Thus, in PACE, the fixed peers retain their own threshold decisions. In addition, the set of peer responses provides an input representation capturing aspects of normal behavior at the target. Separate cross-fitted thresholds let feature and response anomalies contribute alongside supervised alerts. Two controlled comparisons test this design at matched realized FPRs by changing the local architecture with peers fixed and changing peer fusion with local channels fixed.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 010 — Detection objective and information access

**Source file:** `sections/problem-formulation.tex`

**Location:** Detection objective and information access; paragraph 1 of that section; sentences 1–3 of 3

**Original Pangram-flagged text:**

The aim is to transfer supervision learned from compatible peers, but adapt their decisions to benign behavior observed at the target. Attack labels determine benchmark eligibility and measure detection. Only trusted benign target observations enter fitting and calibration for that target.

**Updated Phrasly version:**

The idea is to learn from one or more peers' experience of detecting attacks, and specialize this to match benign behaviour seen at the target. Ground truth of attacks at the target is used only for benchmarking. All other target data used to fit parameters and calibrate thresholds is assumed benign.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Specify attack-label uses and trusted benign data.

**Final integrated version:**

The idea is to learn from one or more peers' experience of detecting attacks, and specialize this to match benign behaviour seen at the target. Ground truth of attacks at the target is used only to determine benchmark eligibility and measure detection. Only trusted benign target observations enter fitting and calibration.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 011 — Target, peers, and threat model

**Source file:** `sections/problem-formulation.tex`

**Location:** Target, peers, and threat model; paragraph 1 of that section; sentences 1–1 of 8

**Original Pangram-flagged text:**

Let \(x\in\mathbb{R}^d\) be an individual retained traffic record expressed in a shared feature space.

**Updated Phrasly version:**

Let \(x\in\mathbb{R}^d\) denote one traffic observation, with all features computed consistently.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Retain record and shared-space definition.

**Final integrated version:**

Let \(x\in\mathbb{R}^d\) denote one retained traffic observation in a shared feature space, with all features computed consistently.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 012 — Target, peers, and threat model

**Source file:** `sections/problem-formulation.tex`

**Location:** Target, peers, and threat model; paragraph 1 of that section; sentences 6–8 of 8

**Original Pangram-flagged text:**

Transfer assumes compatible feature definitions, order, units and standardization. Peers have earlier benign and malicious traffic, including attack types that may overlap with those later evaluated at the target. A model trained on the target's own attack records is excluded when that target is evaluated.

**Updated Phrasly version:**

It is assumed that all peers use the same set of features, in the same order, measuring the same quantities. Each peer will have benign as well as various attacks. Some of these may correspond to attacks present in subsequent target test sets. No model fitted to attacks at the target under consideration is included.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore compatible units, scaling and prior traffic.

**Final integrated version:**

It is assumed that all peers use the same set of features, in the same order, measuring the same quantities in compatible units with common standardization. Each peer has earlier benign traffic as well as examples of attacks. Some of these may correspond to attacks present in subsequent target test sets. No model fitted to attacks at the target under consideration is included.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 013 — Target, peers, and threat model

**Source file:** `sections/problem-formulation.tex`

**Location:** Target, peers, and threat model; paragraph 2 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

The aim is to flag malicious behavior represented in the traffic features. A peer can recognize behavior resembling attacks it has learned. A local model can also flag departures from trusted target behavior, including departures whose cause cannot be identified from the features. Each alert is a record for investigation. The benchmark labels measure detection of malicious records, but not attribution, incident resolution or analyst workload. Trust assumptions concern the integrity of peer models and the benign status of target adaptation records. Compromised peers, deliberate onboarding contamination and adversarial changes to the feature extractor are outside the evaluated setting.

**Updated Phrasly version:**

Naturally, the desired output is an alarm if any of a range of attacks is indicated by the features. Each peer may be expected to detect some of these, based on its training data. In addition, any significant deviation from expected benign behaviour may be alarmed by the locally fitted model, regardless of whether there is a corresponding known attack. All such observations would be passed to an analyst. Hence the ground truth only requires identification of which observations contain attacks. It does not require correct identification of the type of attack, or any further analysis. It is assumed that all peer models are reliable, all data used to adapt to the target is genuinely benign, and that the functions generating the features are fixed. For example, none of these considerations would hold under attack during peer or target onboarding.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Avoid implied analyst routing. Restore record-level endpoint and exact exclusions.

**Final integrated version:**

Naturally, the desired output is an alarm if any of a range of attacks is indicated by the features. Each peer may be expected to detect some of these, based on its training data. In addition, a deviation from expected benign behavior may be flagged by the locally fitted model, regardless of whether there is a corresponding known attack. Each alert is a record for investigation. The benchmark labels measure detection of malicious records, but not attribution, incident resolution or analyst workload. It is assumed that the integrity of peer models is preserved, all data used to adapt to the target is genuinely benign, and that the functions generating the features are fixed. Compromised peers, deliberate onboarding contamination and adversarial changes to the feature extractor are outside the evaluated setting.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 014 — Information available before and after onboarding

**Source file:** `sections/problem-formulation.tex`

**Location:** Information available before and after onboarding; paragraph 1 of that section; sentences 5–6 of 9

**Original Pangram-flagged text:**

Further benign observations are used for reference construction, calibration and shared standardization. Trusted benign observations are those accepted as normal for these onboarding roles.

**Updated Phrasly version:**

Additional benign observations may be required to construct one or more references, to calibrate thresholds, and to compute common means and scales. Any observations so used are assumed to be benign.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** These observations are actually used.

**Final integrated version:**

Additional benign observations are used to construct one or more references, to calibrate thresholds, and to compute common means and scales. Any observations so used are assumed to be benign.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 015 — Information available before and after onboarding

**Source file:** `sections/problem-formulation.tex`

**Location:** Information available before and after onboarding; paragraph 3 of that section; sentences 1–8 of 8

**Original Pangram-flagged text:**

After the dataset-specific feature transformations in \ref{app:data}, each coordinate is centered and scaled using Eq.~\eqref{eq:pooled}. Constant pooled features receive unit scale. Subsequent detector inputs are expressed in these standardized coordinates unless otherwise stated. The experiment computes the pooled statistics centrally. Equation~\eqref{eq:pooled} also gives an equivalent calculation from a count and two featurewise moments per client. As a result, the complete target training role influences the peer coordinates even though local fitting uses just \(T_N\). To add a target while keeping the peer library fixed, a monitor must preserve the library's input standardization. A stricter development study tests training in coordinates estimated without the target.

**Updated Phrasly version:**

Following the transformations described in Appendix \ref{app: data}, all remaining features are scaled and shifted according to Eq.~\eqref{eq:pooled}, with a scale of 1 for any constant features. All detectors would therefore operate on scaled features, unless stated otherwise. In this work, all pooled means and variances are calculated globally. However, from Eq.~\eqref{eq: pooled}, they could equally be calculated from the number of observations and first two moments of each feature at each client. Hence all data playing a target training role affects the scaled coordinates presented to the peer detectors. If new targets are to be added with unchanged peer detector libraries, it will be necessary for each monitor to store the relevant means and variances. Training with estimates excluding the target data was considered in more restrictive conditions during development.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Fix labels and distinguish full training moments from the local prefix.

**Final integrated version:**

Following the transformations described in \ref{app:data}, all remaining features are scaled and shifted according to Eq.~\eqref{eq:pooled}, with a scale of 1 for any constant features. All detectors would therefore operate on scaled features, unless stated otherwise. In this work, all pooled means and variances are calculated globally. However, from Eq.~\eqref{eq:pooled}, they could equally be calculated from the number of observations and first two moments of each feature at each client. Hence the full benign training role of the target affects the scaled coordinates presented to the peer detectors, even though local fitting uses just \(T_N\). If new targets are to be added with unchanged peer detector libraries, it will be necessary for each monitor to preserve the library's standardization. Training with estimates excluding the target data was considered in more restrictive conditions during development.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 016 — Detection at a stated false-positive rate

**Source file:** `sections/problem-formulation.tex`

**Location:** Detection at a stated false-positive rate; paragraph 2 of that section; sentences 1–9 of 9

**Original Pangram-flagged text:**

For each eligible type, the associated detection fractions are averaged irrespective of how many records bear that type. For comparisons, paired estimates are averaged across learning seeds and supported targets receive equal weight (Sect.~\ref{sec:operating-method}). Alternatively, one might pool records to give each attack record the same weight. An attack type is a label within a corpus; in the withholding study, each stratum-specific attack label serves as the family exclusion key. An operating level \(\alpha\) corresponding to a nominal false-positive budget is specified. A rule is fitted at this level without using held-out target labels. A nominal comparison describes the fitted rules, including differences in realized FPR. A comparison at a common measured FPR asks which method detects more attacks at a comparable benign alert burden. This retrospective estimand is restricted to operating points covered by both methods.

**Updated Phrasly version:**

For each eligible attack type, all available fractions for that type would be averaged, regardless of the number of records. As described above, pairs of estimates would be averaged over all learning seeds, so that all targets with available support are equally weighted (Sect.~\ref{sec:operating-method}). It would also be possible to combine all records, so as to weight all attacks equally. Any attack type may be chosen as a family for records in a corpus. In the withholding experiments, the attack types define the families for witholding. A desired operating level \(\alpha\) would be chosen, corresponding to some acceptable nominal FPR. Rules would then be fitted at this level, withholding all targets. Various features, most importantly the achieved FPRs, would be compared for these fitted rules. Alternatively, all methods achieving a given achieved FPR may be compared in terms of number of attacks detected. Obvious limitation: only operating levels achieved by all methods can be considered.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore type macro averaging, family key, held-out labels and pairwise retrospective support.

**Final integrated version:**

Detection fractions are averaged across eligible attack types, regardless of the number of records of each type. Paired estimates are averaged over all learning seeds, so that all targets with available support are equally weighted (Sect.~\ref{sec:operating-method}). It would also be possible to combine all records, so as to weight all attacks equally. An attack type is a label within a corpus. In the withholding experiments, each stratum-specific attack label defines a family. A desired operating level \(\alpha\) would be chosen, corresponding to some acceptable nominal FPR. Rules would then be fitted at this level, without using held-out target labels. Nominal comparisons describe these fitted rules, including differences in realized FPR. Alternatively, detection rates may be compared at a common measured FPR. This retrospective estimand is restricted to operating points covered by both methods.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 017 — Benign-only local scores

**Source file:** `sections/methodology.tex`

**Location:** Benign-only local scores; paragraph 6 of that section; sentences 4–4 of 4

**Original Pangram-flagged text:**

This has no effect on the corresponding rank or either difference under the extrapolation in Eq.~\eqref{eq:evidence}, assuming precise computation.

**Updated Phrasly version:**

None of these would alter the rank of an individual method or the two differences, under exact calculation as in Eq.~\eqref{eq:evidence}.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** The constant shifts scores, not methods.

**Final integrated version:**

This constant shift would alter the rank of an individual score or the two differences used for extrapolation under exact calculation in Eq.~\eqref{eq:evidence}.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 018 — Cross-fitted threshold selection

**Source file:** `sections/methodology.tex`

**Location:** Cross-fitted threshold selection; paragraph 3 of that section; sentences 2–2 of 2

**Original Pangram-flagged text:**

Fit thresholds on \(C\setminus C_\ell\) and measure the union on each omitted fold \(C_\ell\).

**Updated Phrasly version:**

Thresholds would be chosen using \(C\setminus C_\ell\), and all combinations evaluated using each \(C_\ell\) in turn.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Measure the alert union on each omitted fold.

**Final integrated version:**

Thresholds would be chosen using \(C\setminus C_\ell\), and the union of exceedances measured on each \(C_\ell\) in turn.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 019 — Cross-fitted threshold selection

**Source file:** `sections/methodology.tex`

**Location:** Cross-fitted threshold selection; paragraph 4 of that section; sentences 2–2 of 4

**Original Pangram-flagged text:**

Fitting on complements and testing against the left-out folds yields a cross-fitted estimate within \(C\).

**Updated Phrasly version:**

Repeating for each complement gives a cross-fitted value for \(C\).

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** A

**Corrections and rationale:** None. The preceding fold definition supplies the context.

**Final integrated version:**

Repeating for each complement gives a cross-fitted value for \(C\).

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 020 — Cross-fitted threshold selection

**Source file:** `sections/methodology.tex`

**Location:** Cross-fitted threshold selection; paragraph 5 of that section; sentences 1–1 of 4

**Original Pangram-flagged text:**

If \(Q_B(1/64)>B\), no multiplier in the search interval is feasible and the procedure uses \(1/64\).

**Updated Phrasly version:**

If so, all multipliers considered are too large, and \(1/64\) would be used.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore explicit infeasibility test.

**Final integrated version:**

If \(Q_B(1/64)>B\), all multipliers in the search interval are too large, and \(1/64\) would be used.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 021 — Cross-fitted threshold selection

**Source file:** `sections/methodology.tex`

**Location:** Cross-fitted threshold selection; paragraph 5 of that section; sentences 3–3 of 4

**Original Pangram-flagged text:**

Otherwise, 20 log-scale bisection steps test the geometric mean of the feasible lower and infeasible upper endpoints.

**Updated Phrasly version:**

Failing that, 20 bisections on the logarithmic scale would be carried out between the largest feasible value and smallest infeasible value.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Specify geometric midpoint and current endpoints.

**Final integrated version:**

Failing that, 20 bisections on the logarithmic scale would be carried out, each testing the geometric mean of the current feasible lower and infeasible upper endpoints.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 022 — Channel allocations and final decision

**Source file:** `sections/methodology.tex`

**Location:** Channel allocations and final decision; paragraph 3 of that section; sentences 2–3 of 3

**Original Pangram-flagged text:**

Finite calibration resolution, refitting and changes in benign traffic can all separate those rates from their nominal allocations. Cross-fitting provides no distribution-free guarantee for future traffic.

**Updated Phrasly version:**

In addition to the finite number of calibration samples, thresholds will generally change upon refitting and the benign data will differ. Hence achieved rates will generally deviate from the pre-specified values. There is of course no guarantee about unseen data.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Keep possible changes conditional and specify lack of distribution-free control.

**Final integrated version:**

In addition to the finite number of calibration samples, thresholds may change upon refitting and the benign data may differ. Hence achieved rates may deviate from the pre-specified values. Cross-fitting provides no distribution-free guarantee for future traffic.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 023 — Channel allocations and final decision

**Source file:** `sections/methodology.tex`

**Location:** Channel allocations and final decision; paragraph 4 of that section; sentences 1–1 of 6

**Original Pangram-flagged text:**

Consider two illustrative peer evidence vectors.

**Updated Phrasly version:**

Take the following two example vectors of peer evidence.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** A

**Corrections and rationale:** None. Illustrative status retained.

**Final integrated version:**

Take the following two example vectors of peer evidence.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 024 — Experimental methodology

**Source file:** `sections/experimental-methodology.tex`

**Location:** Experimental methodology; paragraph 1 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

The primary comparison changes the local architecture while preserving the peer channel and calibration procedure. A second control changes peer fusion while preserving the local channels. External comparisons assess complete detectors under different information constraints. The remaining analyses examine target heterogeneity, fitting budgets, withheld supervision and calibration stability.

**Updated Phrasly version:**

The first control thus alters only the local method, retaining the peer channel and the calibration method. The second alters only the method of combining peers, retaining all local channels. Various other external comparisons use whole detectors, with varying amounts of available information. Finally, a number of issues are investigated relating to heterogeneity of targets, the size of fitting budgets, the removal of some training data, and robustness of the calibration.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Name withheld supervision and avoid a dangling transition.

**Final integrated version:**

The first control alters only the local method, retaining the peer channel and the calibration method. The second alters only the method of combining peers, retaining all local channels. Various other external comparisons use whole detectors, with varying amounts of available information. Finally, a number of issues are investigated relating to heterogeneity of targets, the size of fitting budgets, the withholding of attack-family supervision, and robustness of the calibration.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 025 — Corpora, evaluation units, and eligibility

**Source file:** `sections/experimental-methodology.tex`

**Location:** Corpora, evaluation units, and eligibility; paragraph 1 of that section; sentences 6–9 of 9

**Original Pangram-flagged text:**

These sources span device-specific traffic, heterogeneous destination hosts, distributed captures, and botnet scenarios. They expose PACE to distinct peer populations and feature representations while keeping features compatible within each stratum. Feature dimensionality varies from 13 to 115. A corpus contributes to a common evaluation protocol, but a trained peer remains within its own feature stratum.

**Updated Phrasly version:**

These datasets comprise single-host and multiple-host traffic to a range of destinations, multiple capture machines and worms. In all cases PACE will be exposed to a variety of other peers and feature sets, although, as described above, all hosts within one stratum use a common set of features. The number of features ranges from 13 to 115. One dataset forms part of the standard test suites described below, although as before the associated peers will be restricted to their own strata.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore corpus types and stratum boundary. Worms and a single test suite were unsupported.

**Final integrated version:**

These datasets comprise device-specific traffic, heterogeneous destination hosts, distributed captures and botnet scenarios. In all cases PACE will be exposed to a variety of other peers and feature sets, although, as described above, all hosts within one stratum use a common set of features. The number of features ranges from 13 to 115. A corpus contributes to a common evaluation protocol, but a trained peer remains within its own feature stratum.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 026 — Corpora, evaluation units, and eligibility

**Source file:** `sections/experimental-methodology.tex`

**Location:** Corpora, evaluation units, and eligibility; paragraph 2 of that section; sentences 5–5 of 5

**Original Pangram-flagged text:**

The resulting populations therefore correspond to benchmarks containing known attacks and sufficient benign history.

**Updated Phrasly version:**

It is clear, then, that all datasets meet the criterion of a substantial number of benign examples as well as a variety of attack types.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Eligibility applies to selected targets and requires known attacks.

**Final integrated version:**

It is clear, then, that the selected targets have sufficient benign history as well as known attacks.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 027 — Local budgets and shared preprocessing

**Source file:** `sections/experimental-methodology.tex`

**Location:** Local budgets and shared preprocessing; paragraph 1 of that section; sentences 1–6 of 6

**Original Pangram-flagged text:**

The full set of benign training roles spans 769--80,000 rows per primary target across 58 targets (median = 11,685). The reference and calibration roles have minima of 384 and 385 rows, respectively, and maxima of 40,000, with medians \(\sim 5{,}843\). The primary budgets of \(N=100\) and \(N=400\) limit local detector fitting. The further reference and calibration roles and the common scaler applied across admitted benign training roles remain fixed for both. The five additional IoT-23 captures are excluded from both the primary scaler and the primary peer pools. Correlations of peer errors due to common pre-processing and overlapping peer pools are relevant to the assessment of uncertainty.

**Updated Phrasly version:**

There are between 769 and 80,000 benign rows available as primary training data for the 58 targets, with median 11,685. The minimum number of rows as reference and calibration data is 384 and 385, maximum 40,000, median approximately 5,843. As described above, the primary budgets \(N=100\) and 400 restrict the amount of data used to fit local detectors. All other roles, namely reference and calibration data, and the common scaler fitted to all admitted benign rows, are unchanged. None of the 5 additional captures from IoT-23 is included to fit the scaler or in the peer pool. It is likely that there would be some correlation between peers' errors as a result of common pre-processing and, to some extent, common peers.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Keep per-target ranges, distinct minima, training-only scaling and primary pool scope.

**Final integrated version:**

There are between 769 and 80,000 benign rows available per primary target for training across the 58 targets, with median 11,685. Reference and calibration data have minima of 384 and 385 rows, respectively, maxima of 40,000 and medians \(\sim 5{,}843\). As described above, the primary budgets \(N=100\) and \(N=400\) restrict the amount of data used to fit local detectors. All other roles, namely reference and calibration data, and the common scaler fitted to all admitted benign training roles, are unchanged. None of the 5 additional captures from IoT-23 is included in fitting the primary scaler or in the primary peer pools. Common pre-processing and overlapping peer pools may correlate errors across targets, affecting uncertainty estimates.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 028 — Local budgets and shared preprocessing

**Source file:** `sections/experimental-methodology.tex`

**Location:** Local budgets and shared preprocessing; paragraph 2 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

The extended analysis compares fitting budgets within fixed cohorts. All 58 targets have at least 750 fitting rows, 47 have at least 2,000 and 15 have at least 20,000. At each \(f\), a target must support both methods at every budget in its panel. This keeps changes in cohort composition from obscuring the effect of the fitting budget.

**Updated Phrasly version:**

Here various budgets are compared, all with the same cohort. As described above, all targets meet the minimum requirement of 750 rows for fitting; 47 targets have 2,000 or more, and 15 have 20,000 or more. For a given value of \(f\), all targets included in a particular panel will therefore be amenable to either method, for all values of the budget. This avoids any confounding effect due to differing targets included for each budget.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Different panels have distinct fixed cohorts and require joint support.

**Final integrated version:**

In the extended analysis, various budgets are compared within each fixed cohort. All 58 targets have at least 750 rows for fitting, 47 targets have 2,000 or more, and 15 have 20,000 or more. For a given value of \(f\), all targets included in a particular panel must support both methods at all budgets shown. This avoids any confounding effect due to differing targets included for each budget.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 029 — Comparator design and information fairness

**Source file:** `sections/experimental-methodology.tex`

**Location:** Comparator design and information fairness; paragraph 1 of that section; sentences 1–2 of 4

**Original Pangram-flagged text:**

PACE's peer models, reference transform, peer channel, common pre-processing, target role and cross-fitting are retained for the mean-local calibration control. The control differs from this only by replacing the local anchor and bank with mean evidence from seven detectors, including the autoencoder, and calibrating that scalar across the whole local allocation.

**Updated Phrasly version:**

All aspects of PACE described so far, that is, peers, reference transformation, peer channel, common pre-processing, targets' roles and cross-fitting, are retained. Only the local anchor and bank are replaced by the mean over all 7 detectors, including the autoencoder, and calibrated against all rows allocated locally.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Name the control and calibrate scalar evidence against the local budget.

**Final integrated version:**

For the mean-local calibration control, peers, reference transformation, peer channel, common pre-processing, targets' roles and cross-fitting are retained. Only the local anchor and bank are replaced by the mean evidence from 7 detectors, including the autoencoder. This scalar is calibrated against the entire local false-positive budget.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 030 — Comparator design and information fairness

**Source file:** `sections/experimental-methodology.tex`

**Location:** Comparator design and information fairness; paragraph 5 of that section; sentences 1–8 of 8

**Original Pangram-flagged text:**

The nearest assessed external method combines a supervised classifier with distance to benign modes and fuses the branch scores after target-relative calibration and branch allocation \citep{yue2026mcde}. The benchmark trains a histogram gradient boosting classifier on concatenated benign and known-attack examples from each peer. Up to 15 target benign modes may be inferred from \(T_N\) with diagonal feature scales. A total of 90\% of the nominal budget is assigned to the supervised branch. The fused statistic is thresholded using the study's cross-fitted procedure. Linked branch cutoffs preserve the original minimum rule. The adaptation uses balanced draws of at most 20,000 peer records per class and the same ordered target roles as PACE. It does not reproduce the original family-disjoint evaluation.

**Updated Phrasly version:**

The closest competitor is a hybrid of a supervised rule and the minimum distance to any of a set of benign modes, combining the two branches' statistics after target-relative recalibration \citep{yue2026mcde}. For this, a histogram gradient boosting tree is fitted to all benign and available attacks from all peers. Between 1 and 15 benign modes are estimated from \(T_N\), allowing separate diagonal variances for each mode. 90\% of the total type I error budget is given to the supervised rule. The combined test statistic is then cut off according to the cross-fitting scheme described above. All cut-offs for the individual branches are chosen so as to satisfy at least the minimum cutoff. As with PACE, up to 20,000 examples per class from the peers are sampled with equal probabilities, and targets are used in the same order. However, it was not possible to implement the evaluation on all family-disjoint targets.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore sampled concatenated training, mode scales, nominal share, linked cutoffs and evaluation scope.

**Final integrated version:**

The closest competitor is a hybrid of a supervised rule and the minimum distance to any of a set of benign modes, combining the two branches' statistics after target-relative calibration and budget allocation \citep{yue2026mcde}. For this, a histogram gradient boosting classifier is fitted to concatenated benign and known-attack examples from the peers. Up to 15 target benign modes are estimated from \(T_N\), with diagonal feature scales. A total of 90\% of the nominal budget is given to the supervised rule. The combined test statistic is then cut off according to the cross-fitting scheme described above. Linked branch cutoffs preserve the original minimum rule. The adaptation uses balanced draws of at most 20,000 peer records per class and the same ordered target roles as PACE. It does not reproduce the original family-disjoint evaluation.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 031 — Operating-point evaluation

**Source file:** `sections/experimental-methodology.tex`

**Location:** Operating-point evaluation; paragraph 2 of that section; sentences 1–6 of 8

**Original Pangram-flagged text:**

Matching at a shared realized FPR \(f\) is retrospective. Held-out benign outcomes locate the brackets, and held-out attack outcomes determine the TPR envelope. The closest grid point is treated as exact, subject to the precision imposed by the record size, i.e. \(1/(2|H|)\). In other cases interpolation is performed between neighboring realized FPRs; there is no corresponding estimate beyond the support of the measurement. This gives an estimated performance frontier. It may not be associated with any specific set of fitted parameters.

**Updated Phrasly version:**

As described above, matching to a common realized value \(f\) of the FPR will always be based on past data. Brackets will be defined using held-out benign data, and the maximum achieved TPRs using held-out attack data. Where appropriate, one of these values will coincide exactly with a grid value, to within \(1/(2|H|)\), where \(|H|\) is the relevant number of records. Otherwise, linear interpolation will be made. No extrapolation is attempted. Hence this defines a curve of best expected performances, not necessarily attainable by any fixed collection of parameters.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Specify retrospective empirical frontier, nearest point tolerance and interpolation support.

**Final integrated version:**

As described above, matching to a common realized value \(f\) of the FPR is retrospective. Brackets will be defined using held-out benign data, and the maximum achieved TPRs using held-out attack data. The nearest grid point is treated as exact within \(1/(2|H|)\), where \(|H|\) is the number of held-out benign records. Otherwise, linear interpolation between neighboring realized FPRs is used. No extrapolation is attempted. Hence this defines a frontier of empirical performance, not necessarily attainable by any fixed collection of parameters.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 032 — Operating-point evaluation

**Source file:** `sections/experimental-methodology.tex`

**Location:** Operating-point evaluation; paragraph 2 of that section; sentences 8–8 of 8

**Original Pangram-flagged text:**

For prospective use, the rule is calibrated on benign traffic at the chosen nominal budget.

**Updated Phrasly version:**

To apply such a procedure in advance, the cutoff would of course be set to achieve the required nominal level.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Prospective calibration uses benign data and promises no achieved FPR.

**Final integrated version:**

To apply such a procedure in advance, the cutoff would be calibrated on benign traffic at the chosen nominal budget.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 033 — Operating-point evaluation

**Source file:** `sections/experimental-methodology.tex`

**Location:** Operating-point evaluation; paragraph 3 of that section; sentences 1–1 of 10

**Original Pangram-flagged text:**

\(f=\alpha\) is taken as the main matched comparator, with \(f=\alpha/2\) and \(2\alpha\) considered for sensitivity analyses.

**Updated Phrasly version:**

We have therefore primarily matched competitors at \(f=\alpha\), although also using \(f=\alpha/2\) and \(f=2\alpha\) as sensitivity investigations.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** B

**Corrections and rationale:** Remove first-person subject.

**Final integrated version:**

The analysis therefore primarily matched competitors at \(f=\alpha\), although also using \(f=\alpha/2\) and \(f=2\alpha\) as sensitivity investigations.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 034 — Operating-point evaluation

**Source file:** `sections/experimental-methodology.tex`

**Location:** Operating-point evaluation; paragraph 3 of that section; sentences 6–10 of 10

**Original Pangram-flagged text:**

The primary interval is taken from percentiles of 10,000 bootstrap replicates of supported targets drawn with replacement within corpus, merging the two UNSW groups for resampling and preserving corpus weights. As a further sensitivity check, bootstrap resampling is performed at both corpus and target levels. Learning seeds and individual rows of traffic are nested within targets. An imputed `no gain' scenario is presented only to probe the impact of reduced support. Finally, the number of targets falling below \(-1\)pp and \(-5\)pp differences is given as descriptive loss measures, without asserting formal noninferiority.

**Updated Phrasly version:**

The main confidence intervals are based on 10,000 bootstrap samples of targets, resampled with replacement within each corpus, with the 2 UNSW corpora combined. We have also bootstrapped corpora as well as targets, with seeds and individual observations conditional on target. We report results under an imputation of no improvement for unsupported targets, purely as a further sensitivity analysis. In addition, we report descriptively the numbers of targets with decreases greater than 1pp and 5pp. We make no claim of a formal test of non-inferiority.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Remove author pronouns. Preserve percentile resampling, weights and nesting.

**Final integrated version:**

The main confidence intervals are based on percentiles of 10,000 bootstrap samples of supported targets, resampled with replacement within each corpus, with the two UNSW groups combined and corpus weights preserved. A sensitivity analysis also bootstraps corpora as well as targets, with seeds and individual observations nested within targets. Results are reported under an imputation of no improvement for unsupported targets, purely as a further sensitivity analysis. In addition, descriptive counts give the numbers of targets with paired differences below \(-1\)~pp and \(-5\)~pp. No claim is made of a formal test of non-inferiority.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 035 — Validation and scope of supplementary comparisons

**Source file:** `sections/experimental-methodology.tex`

**Location:** Validation and scope of supplementary comparisons; paragraph 1 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

The primary test records were excluded from model and threshold fitting, but their outcomes had informed earlier comparisons. After PACE missed a false-alert criterion against the block-maximum mean-local ensemble, the final protocol introduced a same-calibration control and matching at common realized FPRs. The equal reserve and anchor shares were already in use during development. Seeds 31--33 were reserved for the final comparison on the same traffic. Five previously unused IoT-23 captures supplied additional targets. The expanded evaluation refitted the scaler and used 15 peers per target, including the other four additional captures. Each target's own attacks remained excluded from fitting and calibration.

**Updated Phrasly version:**

The primary test records were not used to fit any models or select decision thresholds, although they were used for some comparisons in previous sections. Following failure to satisfy at least one criterion for false alerts relative to the block-maximum mean-local method, an additional control with identical calibration and matching over common achieved FPRs was adopted. As described above, equal proportions of records would be held back as reserves and anchors. Seeds 31, 32 and 33 were held back to provide the definitive comparison over a common set of test traffic. The remaining 5 captures from IoT-23 were all new, and provided further test targets. For these, the rescaler was re-estimated, using all 15 available peers for each target. As before, attacks from the target itself would not be included in model fitting or threshold calibration.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore development history, budget shares, reserved seeds and expanded peer pool.

**Final integrated version:**

The primary test records were not used to fit any models or select decision thresholds, although their outcomes had informed earlier comparisons during development. Following failure to satisfy at least one criterion for false alerts relative to the block-maximum mean-local method, the final protocol adopted an additional control with identical calibration and matching over common achieved FPRs. The equal reserve and anchor shares of the respective budgets were already in use during development. Seeds 31, 32 and 33 were held back to provide the final comparison over a common set of test traffic. The additional 5 captures from IoT-23 were all new, and provided further test targets. For these, the scaler was re-estimated and 15 peers were used for each target, including the other four additional captures. As before, attacks from the target itself would not be included in model fitting or threshold calibration.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 036 — Experimental results

**Source file:** `sections/results.tex`

**Location:** Experimental results; paragraph 1 of that section; sentences 1–3 of 3

**Original Pangram-flagged text:**

This section compares nominal and realized-FPR performance, beginning with the mean-local control and external methods, followed by controlled peer-fusion and local-architecture contrasts. Target, temporal, fitting-budget and withheld-family analyses help interpret the observed differences. Held-out captures and preprocessing sensitivity are also examined.

**Updated Phrasly version:**

We first compare performance under the nominal and achieved FPRs, initially against the mean-local and other external methods. We then compare against other peer-fusion methods under the same controls, and against other local architectures. Further breakdowns by target, time period, amount of data available for fitting and family of withheld attacks are considered. Robustness to held-out test captures and to the choice of preprocessing is investigated.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Remove pronouns and distinguish the internal control from external methods.

**Final integrated version:**

This section first compares performance under the nominal and achieved FPRs, initially against the mean-local control and external methods. It then compares against other peer-fusion methods under the same controls, and against other local architectures. Further breakdowns by target, time period, amount of data available for fitting and family of withheld attacks are considered. Robustness to held-out test captures and to the choice of preprocessing is investigated.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 037 — Detection at matched realized false-positive rates

**Source file:** `sections/results.tex`

**Location:** Detection at matched realized false-positive rates; paragraph 1 of that section; sentences 2–6 of 6

**Original Pangram-flagged text:**

All four paired intervals lie above zero. At 1\% realized FPR and \(N=100\), detection rose from 83.43\% to 86.72\% across 33 supported targets. In table order, the relative reductions in macro-weighted missed detections were 19.9\%, 18.0\%, 23.1\% and 25.7\%, calculated as the TPR gain divided by \(1-\mathrm{TPR}_{\rm control}\) using unrounded proportions. No supported target lost more than 1~pp against this control in these four comparisons. With the same peers and calibration procedure, the contrast measures the value of the local architecture as a whole.

**Updated Phrasly version:**

All 4 95\% CIs exclude 0. For an achieved FPR of 1\% with \(N=100\), TPR increased from 83.43\% to 86.72\%, averaged over all 33 supported targets. Expressed as percentage reduction in the macro-averaged number of attacks missed, in the order shown in the tables, these were 19.9\%, 18.0\%, 23.1\% and 25.7\% (that is, increase in TPR divided by \(1-\mathrm{TPR}_{\rm control}\), using unrounded values). None of the supported targets degraded by more than 1 pp. Allowing the same set of peers and the same calibration, this therefore represents the overall benefit of all aspects of the proposed local method.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Positive paired intervals, rate denominator and control-specific losses.

**Final integrated version:**

All four paired 95\% confidence intervals lie above zero. For an achieved FPR of 1\% with \(N=100\), TPR increased from 83.43\% to 86.72\%, averaged over all 33 supported targets. In table order, the percentage reductions in the macro-weighted miss rate were 19.9\%, 18.0\%, 23.1\% and 25.7\% (that is, increase in TPR divided by \(1-\mathrm{TPR}_{\rm control}\), using unrounded values). None of the supported targets lost more than 1~pp against this control in these four comparisons. With the same set of peers and the same calibration, this therefore measures the benefit of the local method as a whole.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 038 — Detection at matched realized false-positive rates

**Source file:** `sections/results.tex`

**Location:** Detection at matched realized false-positive rates; paragraph 2 of that section; sentences 1–5 of 8

**Original Pangram-flagged text:**

Across the four settings, 92.4--97.9\% of supported method-by-seed estimates required interpolation. At most four target--seed pairs per setting matched both methods within the half-record tolerance. Omitting the running maximum left the reported gains and intervals unchanged at the displayed precision. Restricting each method to observed points at or below the FPR cap yielded gains of 3.25, 3.05, 2.55 and 2.73~pp on the same cohorts (Table~\ref{tab:feasible}). This retrospective check permits different attained FPRs below the cap.

**Updated Phrasly version:**

Between 92.4\% and 97.9\% of all supported estimates (for all methods and seeds) involved interpolation. In no case were there more than 4 targets and seeds for which both methods had records within half a record length. There was no effect on any gain or CI, to 2 d.p., if the running maximum was omitted. Restricting both methods to records with achieved FPR no greater than the required level gave corresponding gains of 3.25, 3.05, 2.55 and 2.73 pp for these groups of targets (Table~\ref{tab: feasible}), of course allowing each to achieve any lower FPR.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Correct matching units, observed points, retrospective scope and table key.

**Final integrated version:**

Between 92.4\% and 97.9\% of supported method-by-seed estimates across the four settings involved interpolation. In no case were there more than 4 target--seed pairs per setting for which both methods matched within the half-record tolerance. There was no effect on any gain or CI, to 2 d.p., if the running maximum was omitted. Restricting both methods to observed operating points with achieved FPR no greater than the required level gave corresponding gains of 3.25, 3.05, 2.55 and 2.73~pp for these groups of targets (Table~\ref{tab:feasible}). This retrospective check allows different achieved FPRs below the cap.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 039 — Effect of peer-wise decision preservation

**Source file:** `sections/results.tex`

**Location:** Effect of peer-wise decision preservation; paragraph 1 of that section; sentences 1–2 of 2

**Original Pangram-flagged text:**

The peer-fusion comparison holds the supervised peers, target-relative evidence, local decisions, nominal allocations and calibration procedure fixed at each budget. Each alternative replaces the individual peer thresholds with a single threshold on the mean or maximum evidence.

**Updated Phrasly version:**

For a given budget, this comparison allows the same set of peers and peer evidence relative to the target, the same local method and allocation of records, and the same method of calibration. It differs only in applying one common threshold to the mean or maximum peer evidence.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Fix the decisions and budget shares, not observations.

**Final integrated version:**

For a given budget, this comparison uses the same set of supervised peers and peer evidence relative to the target, the same local decisions and nominal budget allocations, and the same method of calibration. It differs only in applying one common threshold to the mean or maximum peer evidence.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 040 — Effect of peer-wise decision preservation

**Source file:** `sections/results.tex`

**Location:** Effect of peer-wise decision preservation; paragraph 3 of that section; sentences 7–7 of 7

**Original Pangram-flagged text:**

The nominal comparisons therefore combine a change in detection with a change in benign alert burden.

**Updated Phrasly version:**

Hence all of these results reflect improvements in TPR together with increased numbers of benign records flagged.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Limit interpretation to nominal rates, avoiding pooled counts.

**Final integrated version:**

Hence these nominal results reflect changes in TPR together with changes in the fraction of benign records flagged.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 041 — Effect of peer-wise decision preservation

**Source file:** `sections/results.tex`

**Location:** Effect of peer-wise decision preservation; paragraph 4 of that section; sentences 1–1 of 6

**Original Pangram-flagged text:**

The earlier exploratory comparison drew on 20 eligible targets from IoT-23 and TON\_IoT, which were identified in the initial work based on expected differences in detection and FP characteristics.

**Updated Phrasly version:**

As described previously, 20 targets from IoT-23 and TON\_IoT were selected a priori, on the grounds that they would be likely to show differences in both detection and FP rate.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore exploratory status without implying preregistration.

**Final integrated version:**

For the earlier exploratory comparison, 20 eligible targets from IoT-23 and TON\_IoT were selected on the grounds that they would be likely to show differences in both detection and FP rate.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 042 — Effect of peer-wise decision preservation

**Source file:** `sections/results.tex`

**Location:** Effect of peer-wise decision preservation; paragraph 4 of that section; sentences 6–6 of 6

**Original Pangram-flagged text:**

Together, these evaluations show where the benefit of individual peer decisions is clearest and how its magnitude varies across cohorts.

**Updated Phrasly version:**

These results indicate the circumstances under which there is greatest scope to benefit from peers' decisions, and the extent of this.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore individual decisions and cohort dependence.

**Final integrated version:**

These results indicate the circumstances under which there is greatest scope to benefit from individual peer decisions, and how the benefit varies across cohorts.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 043 — Contribution of complementary local experts

**Source file:** `sections/results.tex`

**Location:** Contribution of complementary local experts; paragraph 1 of that section; sentences 5–6 of 6

**Original Pangram-flagged text:**

The contrast therefore tests the bank together with its allocation rule. At nominal \(\alpha=0.05\) the collapse is inactive, so matched differences can arise only through smaller budgets on the empirical frontier.

**Updated Phrasly version:**

It will be seen that this compares the bank of detectors and the method of allocating the error budget jointly. With nominal \(\alpha=0.05\) there will be no collapsed detectors, so any paired difference must be due to allocation to a lower total budget.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** The collapse rule is inactive at this budget. Matching can use lower grid points.

**Final integrated version:**

It will be seen that this compares the bank of detectors and the method of allocating the error budget jointly. With nominal \(\alpha=0.05\) the collapse is inactive, so any matched difference must arise through smaller budgets on the empirical frontier.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 044 — Target heterogeneity and operating-point coverage

**Source file:** `sections/results.tex`

**Location:** Target heterogeneity and operating-point coverage; paragraph 2 of that section; sentences 7–7 of 7

**Original Pangram-flagged text:**

This sensitivity scenario assigns a hypothetical value to unmeasured differences.

**Updated Phrasly version:**

This would correspond to assuming some non-zero value for the unknown difference.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** The hypothetical value is zero.

**Final integrated version:**

This would correspond to assuming a hypothetical value of zero for the unknown difference.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 045 — Calibration stability and temporal sensitivity

**Source file:** `sections/results.tex`

**Location:** Calibration stability and temporal sensitivity; paragraph 5 of that section; sentences 2–5 of 5

**Original Pangram-flagged text:**

Their contribution to the overall tail overlaps, so adding these rates overstates the total. The two main approaches use the same peer union at the same nominal budget. When the local alternative shares peers, similar absolute false-alert behavior can therefore coexist with a paired detection difference. For an operator, this distinguishes choosing a local architecture from deciding whether earlier benign records still provide a workable threshold for that target. Gains over the main control can therefore be useful at common FPR while a target's absolute operating point remains unacceptable.

**Updated Phrasly version:**

All of these would contribute to overlap in the upper tail, so summing the rates would give an upper bound. As noted, both methods combine all available peers, with the same overall nominal error rate. It is thus possible for a local method to have a comparable FPR under its respective local alternative, but still show a paired difference in detection. This may be of practical interest, as it differentiates selection of a local method from the question of whether past non-attack observations would give an acceptable FPR. It follows that improvement compared with the principal comparator may be seen at a "typical" FPR, even though the absolute FPR achieved would be unacceptably high.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Retain overlap, same peer union, paired alternatives and common measured FPR.

**Final integrated version:**

The channels overlap in the upper tail, so summing the rates overstates the total. As noted, both methods use the same peer union at the same nominal budget. It is thus possible for two local alternatives sharing peers to have comparable FPRs but still show a paired difference in detection. This may be of practical interest, as it differentiates selection of a local method from the question of whether past non-attack observations would give an acceptable FPR. It follows that improvement compared with the principal comparator may be seen at a common measured FPR, even though the absolute FPR achieved would be unacceptably high.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 046 — Calibration stability and temporal sensitivity

**Source file:** `sections/results.tex`

**Location:** Calibration stability and temporal sensitivity; paragraph 6 of that section; sentences 1–8 of 8

**Original Pangram-flagged text:**

A development analysis used \(N=100\), seed 6 and at least 2,000 calibration records per target. For 35 targets, thresholds fitted on the first half of \(C\) were evaluated on the second half. Retaining only the earliest half of the fitting window raised the proportion exceeding twice the 1\% budget from 8.6\% to 22.9\%. Keeping the most recent half left the share at 8.6\%. A forward split instead divided the pretest benign sequence into 50/15/15/20\% for training, reference, calibration and evaluation. Among 36 eligible targets, the corresponding shares were 30.6\%, 33.3\%, and 30.6\%. The sensitivity to temporal splitting highlights the importance of a representative benign calibration window. Reference-range exceedances and alerts by channel are candidate indicators of instability.

**Updated Phrasly version:**

For a preliminary investigation, \(N=100\) and seed 6 were used, with a minimum of 2,000 observations in \(C\). Thresholds were determined using the first 50\% of observations in \(C\) and tested against the remaining 50\%, for 35 targets. If only the first 50\% of this period was used, 22.9\% of targets exceeded double the 1\% nominal level; this reduced to 8.6\% if only the final 50\% was used. Alternatively, all pretest observations were split 50\%, 15\%, 15\%, 20\% to give training, reference range, calibration and test sets. For 36 targets, 30.6\%, 33.3\% and 30.6\% exceeded double their allocated budgets. These results suggest the value of having a suitable length of benign data for determining the reference range, and it would be reasonable to investigate the number of reference range exceedances and the number of alerts in each channel.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore development sample, full-window baseline, two populations, split order and candidate status.

**Final integrated version:**

For a development analysis, \(N=100\) and seed 6 were used, with a minimum of 2,000 calibration observations per target. Thresholds were determined using the first 50\% of observations in \(C\) and tested against the remaining 50\%, for 35 targets. With the full fitting window, 8.6\% of targets exceeded double the 1\% nominal level. Using only the first half of that window raised the share to 22.9\%, while using only the final half left it at 8.6\%. Alternatively, pretest benign observations were split 50\%, 15\%, 15\%, 20\% to give training, reference, calibration and evaluation sets. For 36 targets, 30.6\%, 33.3\% and 30.6\% exceeded double the 1\% budget for the full, earliest-half and latest-half windows, respectively. These results highlight the importance of a representative benign calibration window. Reference-range exceedances and alerts by channel are candidate indicators of instability.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 047 — Sensitivity to local fitting budgets

**Source file:** `sections/results.tex`

**Location:** Sensitivity to local fitting budgets; paragraph 1 of that section; sentences 3–9 of 9

**Original Pangram-flagged text:**

Within the 47-target eligibility cohort, the 28 fixed supported targets at \(f=1\%\) yield gains of 2.42, 2.82, and 0.94 points across 100, 400, and 2,000 fitting rows. The interval at 2,000 rows spans zero. For the 15-target eligibility cohort, this decreases from 4.15pp at \(N=400\) to 0.40pp at \(N=20{,}000\), and one of these supported targets drops by \(>1\)pp at the highest budget. However, there is some recovery for the 15-target eligibility cohort as the number of rows increases from 2,000 to 20,000 when \(f=5\%\). Within the same 47-target eligibility cohort and fixed supported subset, PACE's TPR falls from 88.53\% to 87.23\% between 400 and 2,000 fitting records at 1\% FPR, while the control rises from 85.72\% to 86.29\%. Both changes narrow the gap. Increasing the fitting budget does not consistently increase the relative benefit of PACE.

**Updated Phrasly version:**

For the 28 targets supported at f=1% out of 47 eligible targets, there would be an improvement of 2.42, 2.82 and 0.94 points with 100, 400 and 2,000 rows to fit the scaler, respectively. The confidence interval includes 0 for 2,000 rows. For the 15 eligible targets, the improvement ranges from 4.15pp with N=400 down to 0.40pp with N=20,000 fitting rows, with 1 target decreasing by more than 1pp with 20,000 rows. There is therefore some improvement with 20,000 rows compared to 2,000 rows, for the 15 eligible targets at f=5%. Considering again the 28 supported targets out of 47 eligible targets, PACE TPR decreases from 88.53% to 87.23% going from 400 to 2,000 rows to fit, at 1% FPR. Correspondingly, the control TPR increases from 85.72% to 86.29%, so both serve to reduce the difference between PACE and control. Thus, increasing the number of rows available to fit does not always lead to greater improvement from PACE.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Repair percentages and math, fixed support, local fitting and direction across budgets.

**Final integrated version:**

For the 28 fixed targets supported at \(f=1\%\) out of 47 eligible targets, there were gains of 2.42, 2.82 and 0.94 points with 100, 400 and 2,000 rows to fit the local detectors, respectively. The confidence interval includes 0 for 2,000 rows. Within the 15-target eligibility cohort, the improvement ranges from 4.15~pp with \(N=400\) down to 0.40~pp with \(N=20{,}000\) fitting rows, with one supported target losing more than 1~pp with 20,000 rows. There is, however, some improvement with 20,000 rows compared to 2,000 rows, within the 15-target cohort at \(f=5\%\). Considering again the 28 supported targets out of 47 eligible targets, PACE TPR decreases from 88.53\% to 87.23\% going from 400 to 2,000 rows to fit, at 1\% FPR. Correspondingly, the control TPR increases from 85.72\% to 86.29\%, so both serve to reduce the difference between PACE and control. Thus, increasing the number of rows available to fit does not always lead to greater improvement from PACE.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 048 — Additional held-out validation and preprocessing sensitivity

**Source file:** `sections/results.tex`

**Location:** Additional held-out validation and preprocessing sensitivity; paragraph 2 of that section; sentences 3–6 of 6

**Original Pangram-flagged text:**

Compared with pooled scaling, peer-only scaling lowers matched PACE detection by 1.47 and 0.46 points at 1\% and 5\% FPR on the 31 and 40 targets, respectively, supported under both schemes. These effects are driven by a small subset of targets. This sensitivity suggests that the relative value of the local design can persist in the tested development setting without full target training moments, while absolute detection can remain sensitive to the scaler. This analysis changes the information used to estimate the shared scaler while retaining the other benign onboarding roles.

**Updated Phrasly version:**

Using only peers to scale reduces the mean TPR at 1% and 5% FPR for the 31 and 40 targets supported by both methods, by 1.47 and 0.46 points. A few targets account for most of this decrease. Hence, although there may be some loss in overall TPR, it appears that using a locally-based scaler may continue to offer advantages over the pooled alternative even without any moments where all targets are trained. The choice of scaler will, however, continue to have some effect on overall TPR. All other targets with a benign role in onboarding are unchanged.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Fix percentage escapes and restore peer-only versus pooled scaling, relative gain and onboarding scope.

**Final integrated version:**

Compared with pooled scaling, using only peers to scale reduces the mean matched PACE TPR at 1\% and 5\% FPR for the 31 and 40 targets supported by both scaling schemes, by 1.47 and 0.46 points, respectively. A few targets account for most of this decrease. This sensitivity suggests that the relative value of the local design can persist in the tested development setting without full target training moments. The choice of scaler may, however, have some effect on overall TPR. All other benign onboarding roles are unchanged.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 049 — Discussion

**Source file:** `sections/discussion.tex`

**Location:** Discussion; paragraph 1 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

A monitor that inherits a library of supervised models faces two decisions. It must choose how to combine their alerts with local evidence and determine whether historical thresholds remain usable on later traffic. The controlled comparisons address the first decision. The calibration diagnostics expose the difficulty of the second.

**Updated Phrasly version:**

A monitor given pre-trained supervised models has two problems to solve: how to fuse the outputs of these models with locally computed measures of anomalousness, and whether the threshold settings determined on past data will transfer appropriately. The results of the two comparisons bear on the first question, while those of the calibration experiments indicate that the second question is non-trivial.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** A

**Corrections and rationale:** None. Both monitoring decisions and their evidence remain distinct.

**Final integrated version:**

A monitor given pre-trained supervised models has two problems to solve: how to fuse the outputs of these models with locally computed measures of anomalousness, and whether the threshold settings determined on past data will transfer appropriately. The results of the two comparisons bear on the first question, while those of the calibration experiments indicate that the second question is non-trivial.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 050 — Architectural significance of expert-specific decisions

**Source file:** `sections/discussion.tex`

**Location:** Architectural significance of expert-specific decisions; paragraph 1 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

The primary comparison tests the organization of local evidence with a common peer channel. A response expert can flag an unusual combination of individually subthreshold scores, although its ablation does not establish a large independent gain. The controlled six-corpus analysis holds local decisions fixed at each nominal budget and finds positive average gains over both fusion alternatives in all four configurations. The strongest paired evidence occurs at low realized FPR, particularly against mean fusion. Together, the two controlled comparisons support the complementary architectural principles of preserving expert-specific supervised decisions and integrating distinct local anomaly representations through separately calibrated detection channels. The primary comparison shares peer alerts at each nominal budget. Retrospective matching can use different nominal budgets and thus different applied peer thresholds.

**Updated Phrasly version:**

In the main comparison, the locally computed measures are pooled to form one or more peer channels. As discussed earlier, a response expert may be able to detect some combination of values, none individually large enough to trigger an alarm; however, the improvement due solely to this effect cannot be assumed to be large. With all local alarm decisions fixed, there is therefore an average improvement over each type of fusion, for all 4 variants, in the 6 controlled corpora. Most of the paired improvements occur for small achieved FPRs, and almost all against mean fusion. Overall, these results indicate the value of retaining the output of each supervised model, and pooling a range of other measures of anomalousness, each with its own calibrated threshold. As described, in the main comparison the same peer alarms are shared for all nominal budgets. With retrospective matching, the peer alarms will generally differ, according to the chosen nominal budget.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore common peer channel, held local decisions per nominal budget, strength of paired evidence and retrospective threshold caveat.

**Final integrated version:**

The primary comparison tests the organization of local evidence with a common peer channel. As discussed earlier, a response expert may be able to detect some combination of values, none individually large enough to trigger an alarm; however, the improvement due solely to this effect cannot be assumed to be large. With local alarm decisions fixed at each nominal budget, the controlled six-corpus analysis shows an average improvement over each type of fusion for all 4 configurations. The strongest paired evidence occurs at low realized FPR, particularly against mean fusion. Overall, these results indicate the value of retaining the decision of each supervised model and integrating complementary local anomaly measures through separately calibrated channels. As described, in the main comparison the same peer alarms are shared at each nominal budget. With retrospective matching, nominal budgets and thus the applied peer thresholds may differ.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 051 — Complementarity and detection headroom

**Source file:** `sections/discussion.tex`

**Location:** Complementarity and detection headroom; paragraph 1 of that section; sentences 1–6 of 6

**Original Pangram-flagged text:**

The pronounced TON\_IoT gains and the near-saturated behavior of the additional IoT-23 captures illustrate contrasting levels of detection headroom. Complementary local mechanisms can add substantial detection when existing decisions leave appreciable residual error. In the additional captures, the control already approaches complete detection and leaves little scope for further average gains. The fixed-cohort scaling analysis similarly shows how changes in both methods' detection rates alter the available headroom. Headroom is a retrospective interpretation of these contrasts. Its use to select targets before deployment remains unvalidated.

**Updated Phrasly version:**

The large improvements achieved for TON\_IoT contrast with the very high levels of detection already achieved for most of the additional IoT-23 captures. It is clear that pooling further complementary local measures could yield large benefits if other local decisions were less effective. On the other hand, there is limited opportunity to improve mean performance if nearly all intrusions are already detected. The scaling experiments show corresponding variations in performance, and hence in the headroom offered, as the detection rates of each method vary. Of course, only in retrospect can such differences be attributed to headroom. There is no evidence that headroom would be a useful predictor of which systems to deploy to.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Retain retrospective interpretation, fixed cohorts and lack of predictive validation.

**Final integrated version:**

The large improvements achieved for TON\_IoT contrast with the very high levels of detection already achieved for most of the additional IoT-23 captures. Complementary local measures can yield large benefits where existing decisions leave appreciable residual error. On the other hand, there is limited opportunity to improve mean performance if nearly all intrusions are already detected. The fixed-cohort scaling experiments show corresponding variations in performance, and hence in the headroom offered, as the detection rates of each method vary. Headroom offers a retrospective interpretation of these differences. Its use to select targets before deployment remains unvalidated.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 052 — Complementarity and detection headroom

**Source file:** `sections/discussion.tex`

**Location:** Complementarity and detection headroom; paragraph 2 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

Family exclusion characterizes detection when a particular source of supervised knowledge is unavailable. The decline in TPR after removal quantifies reliance on this information under the nominal protocol. Residual detection may come from features shared across attack families, unusual target behavior, or both. Matching the false-alert burdens after the intervention would help distinguish these effects from changes in calibration.

**Updated Phrasly version:**

Excluding one or more families indicates the extent to which the monitor relies on knowledge specific to those families. The reduction in TPR under the nominal threshold settings gives one indication of this. Some level of detection may be provided by common characteristics of several families, by anomalous properties of the targets, or by a combination. It would be informative to match the overall FPRs with and without excluded families.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** One family at a time, target behavior and calibration.

**Final integrated version:**

Excluding one family at a time indicates the extent to which the monitor relies on knowledge specific to that family. The reduction in TPR under the nominal threshold settings gives one indication of this. Some level of detection may be provided by common characteristics of several families, by unusual target behavior, or by a combination. It would be informative to match the overall FPRs with and without each exclusion to distinguish these effects from changes in calibration.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 053 — Operational interpretation

**Source file:** `sections/discussion.tex`

**Location:** Operational interpretation; paragraph 1 of that section; sentences 1–3 of 3

**Original Pangram-flagged text:**

At comparable measured FPRs, PACE reduced the macro-weighted miss rate by approximately 18--26\% relative to the mean-local control on supported subsets. The calculation gives attack types equal weight within a target and targets equal weight overall. Pooled record counts, incident counts and analyst workload depend on traffic volume, attack prevalence and how alerts are grouped \citep{saito2015precision}.

**Updated Phrasly version:**

For similar values of measured FPR, PACE achieved 18--26\% lower macro-weighted miss rates than the corresponding mean-local baseline, over the supported subsets. All attack types are weighted equally for each target, and all targets equally. As expected, the total number of records, incidents and number of alerts to be triaged would vary with the amount of traffic, rate of attack and the aggregation policy chosen \citep{saito2015precision}.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Macro weighting and operational counts remain separate. Attach the class-imbalance citation to precision and the operational citation to alert volume.

**Final integrated version:**

For similar values of measured FPR, PACE achieved 18--26\% lower macro-weighted miss rates than the corresponding mean-local baseline, over the supported subsets. All attack types are weighted equally for each target, and all targets equally. At fixed TPR and FPR, precision depends on attack prevalence \citep{saito2015precision}. The number of alerts to be triaged also depends on traffic volume \citep{alert2026budget} and how alerts are grouped into incidents.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 054 — Operational interpretation

**Source file:** `sections/discussion.tex`

**Location:** Operational interpretation; paragraph 2 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

The calibration diagnostics distinguish empirical threshold feasibility from temporal false-alert stability. Restrictive nominal allocations and finite calibration resolution can limit feasible multiplier selection. Changes in benign traffic can raise the realized alert burden even when the historical criterion is satisfied. Reference-range exceedances and coincident channel alerts are candidate indicators of calibration-window representativeness. Operators can count reference exceedances without labels, but benign changes, attacks and changes in feature processing can all raise the count. No prospective intervention was validated. Refitting requires a newly vetted benign window.

**Updated Phrasly version:**

These plots also indicate whether the desired threshold values may be attainable, and the stability of FPR over time. It may not be possible to achieve some nominal values, given the range of multipliers available. An increase in background rates would increase the number of alerts generated, regardless of satisfaction of the calibration criteria. The number of times the references were exceeded and the number of other channels simultaneously in alert may be useful summaries. These can readily be computed for unlabeled data; however, they will be increased by background variation, attack, or modification of features. There was no test of any corrective action. Any re-calibration would require a further period of vetted benign data.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore empirical feasibility, finite resolution and unvalidated indicators. Distribution changes need not increase counts.

**Final integrated version:**

The calibration diagnostics distinguish empirical threshold feasibility from temporal false-alert stability. Given finite calibration resolution, some nominal allocations may be infeasible within the available multiplier range. Changes in benign traffic can increase the realized alert burden even when the historical calibration criterion is satisfied. The number of times the references were exceeded and the number of other channels simultaneously in alert are candidate indicators of how representative the calibration window is. These can readily be computed for unlabeled data; however, they may be increased by background variation, attack, or modification of features. No prospective intervention was validated. Any re-calibration would require a further period of vetted benign data.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 055 — Computational requirements\\and deployment considerations

**Source file:** `sections/discussion.tex`

**Location:** Computational requirements\\and deployment considerations; paragraph 1 of that section; sentences 1–3 of 3

**Original Pangram-flagged text:**

This assessment considers the steps for supervised peers, targets and feature-to-alert inference. With a fixed peer library and standardized target observations, PACE completes onboarding in a median of 1.88 seconds. Single-record inference takes about 27 ms, and a batch of 50,000 prepared records achieves about 53,700 records per second on one CPU thread (Table~\ref{tab:compute}).

**Updated Phrasly version:**

The following timings apply to supervised peers, supervised targets and inference from features to alert. Given an existing set of peers and appropriately formatted target data, the onboarding procedure took 1.88 seconds (median). Inference for one record took 27 ms, and 50,000 pre-processed records were scored at a rate of approximately 53,700 records per second, using one core. Details are given in Table~\ref{tab:compute}.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Targets use benign data, observations are standardized and CPU scope is one thread.

**Final integrated version:**

The following timings apply to supervised peers, benign-only target adaptation and inference from features to alert. Given an existing set of peers and standardized target data, the onboarding procedure took 1.88 seconds (median). Inference for one record took about 27~ms, and 50,000 pre-processed records were scored at a rate of approximately 53,700 records per second, using one CPU thread. Details are given in Table~\ref{tab:compute}.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 056 — Computational requirements\\and deployment considerations

**Source file:** `sections/discussion.tex`

**Location:** Computational requirements\\and deployment considerations; paragraph 2 of that section; sentences 1–5 of 5

**Original Pangram-flagged text:**

The workload uses IoT-23 capture 1-1, 36 features, ten peers, seed 31, \(N=400\), 40,000 reference records, 40,000 calibration records, and \(\alpha=0.05\). Measurements use one CPU thread on an AMD Ryzen 5 7600 under Ubuntu 24.04 on WSL2 with 35.24 GiB visible RAM. The environment uses Python 3.12.3, NumPy 2.5.3, SciPy 1.18.1, scikit-learn 1.9.1, and PyTorch 2.11.0 for CPU execution. Onboarding includes local fitting, evidence construction, and channel calibration after scaling. Inference includes shared standardization, scoring, and the alert decision.

**Updated Phrasly version:**

All timings are for a single core, using IoT-23 capture 1-1, 36 features, 10 supervised peers, random seed 31, \(N=400\), 40,000 records for references and 40,000 for calibration, \(\alpha=0.05\). Hardware was an AMD Ryzen 5 7600 processor running Ubuntu 24.04 via WSL2, with 35.24 GiB RAM available to the process. Software versions were Python 3.12.3, NumPy 2.5.3, SciPy 1.18.1, Sklearn 1.9.1 and PyTorch 2.11.0 (CPU). Onboarding comprises fit, generate evidence and calibrate all channels, all after scaling. Inference comprises standardise, score and determine alert.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Preserve CPU thread, visible RAM, software names and timing boundaries.

**Final integrated version:**

All timings are for a single CPU thread, using IoT-23 capture 1-1, 36 features, 10 supervised peers, random seed 31, \(N=400\), 40,000 records for references and 40,000 for calibration, \(\alpha=0.05\). Hardware was an AMD Ryzen 5 7600 processor running Ubuntu 24.04 via WSL2, with 35.24 GiB visible RAM. Software versions were Python 3.12.3, NumPy 2.5.3, SciPy 1.18.1, scikit-learn 1.9.1 and PyTorch 2.11.0 (CPU). Onboarding comprises local fitting, evidence generation and calibration of all channels, all after scaling. Inference comprises shared standardization, scoring and the alert decision.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 057 — Computational requirements\\and deployment considerations

**Source file:** `sections/discussion.tex`

**Location:** Computational requirements\\and deployment considerations; paragraph 4 of that section; sentences 3–6 of 6

**Original Pangram-flagged text:**

This decision-level reuse could complement federated training without another update round at onboarding. The benchmark establishes neither privacy nor communication savings. Host timings exclude data acquisition. Packet processing, network transfer, and resource use on edge devices require separate measurements.

**Updated Phrasly version:**

Such reuse of decisions might be useful in conjunction with a federated approach, avoiding a further round of model updates. Nothing about this example implies that it would be private or reduce the amount of information transmitted. These times do not include obtaining data. Further evaluation would be needed to determine times to process packets and transmit information, and resource consumption at the endpoints.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** A

**Corrections and rationale:** None. Timing exclusions and lack of demonstrated privacy or transfer savings retained.

**Final integrated version:**

Such reuse of decisions might be useful in conjunction with a federated approach, avoiding a further round of model updates. Nothing about this example implies that it would be private or reduce the amount of information transmitted. These times do not include obtaining data. Further evaluation would be needed to determine times to process packets and transmit information, and resource consumption at the endpoints.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 058 — Threats to validity and limitations

**Source file:** `sections/limitations.tex`

**Location:** Threats to validity and limitations; paragraph 1 of that section; sentences 1–1 of 2

**Original Pangram-flagged text:**

The benchmark estimates differences between detectors on retained records with specified information roles.

**Updated Phrasly version:**

Benchmarks compare detector performance on retained targets, according to their information role.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Information roles refer to retained records.

**Final integrated version:**

The benchmark compares detector performance on retained records with specified information roles.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 059 — Threats to validity and limitations

**Source file:** `sections/limitations.tex`

**Location:** Threats to validity and limitations; paragraph 2 of that section; sentences 1–6 of 6

**Original Pangram-flagged text:**

The primary test rows were kept separate from model and threshold fitting. Their outcomes had been assessed before the final comparison was defined. The reserved seeds measure fitting variation on the same test traffic. The six-corpus peer-fusion extension also uses these benchmark populations. The additional IoT-23 captures supply previously unused target traffic from one corpus and share an expanded peer library. Their near-saturated control performance limits the available evidence for additional detection improvements.

**Updated Phrasly version:**

As described above, the main set of test targets was held out during all model selection and threshold choice, so results for these are available prior to choosing the benchmark. The held-out seeds allow an estimate of the variability due to model and threshold fitting, applied to the same test targets. The targets for the six-corpus peer-fusion variant are drawn from the same held-out sets. Targets from the extra IoT-23s provide new target traffic for one corpus and access to a larger number of peers. All have very high TPRs on controls, leaving little room to demonstrate further gains.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore reuse of test outcomes, same test rows and shared expanded peers without implying independent selection.

**Final integrated version:**

As described above, the primary test rows were kept separate from model and threshold fitting. Their outcomes had been assessed before the final comparison was defined. The held-out seeds allow an estimate of the variability due to model and threshold fitting, applied to the same test traffic. The targets for the six-corpus peer-fusion variant are drawn from the same held-out sets. The additional IoT-23 captures provide new target traffic for one corpus and share a larger peer library. Control TPRs are very high, leaving little room to demonstrate further gains.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 060 — Threats to validity and limitations

**Source file:** `sections/limitations.tex`

**Location:** Threats to validity and limitations; paragraph 3 of that section; sentences 1–4 of 8

**Original Pangram-flagged text:**

Targets can share peer models and capture conditions. The within-corpus bootstrap preserves corpus weights. Dependencies arising from shared peers and capture conditions may remain. The two-stage bootstrap gauges sensitivity to corpus composition across just six corpora.

**Updated Phrasly version:**

Several targets may use the same set of peers and the same captures. Resampling within each corpus maintains the relative corpus proportions, but does not remove other dependencies if there are common peers and captures. Moreover, there are only six corpora to resample over.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Preserve shared conditions and two-stage sensitivity.

**Final integrated version:**

Several targets may use some of the same peer models and share capture conditions. Resampling within each corpus maintains the relative corpus proportions, but does not remove other dependencies if there are common peers and capture conditions. Moreover, the two-stage bootstrap assesses sensitivity to corpus composition with only six corpora.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 061 — Threats to validity and limitations

**Source file:** `sections/limitations.tex`

**Location:** Threats to validity and limitations; paragraph 4 of that section; sentences 1–5 of 5

**Original Pangram-flagged text:**

Matching is conditional on common grid support, so it omits many targets with high false-alert floors. Held-out benign outcomes set the FPR brackets, and held-out attack outcomes determine the upper TPR envelope. Raw interpolation and observed feasible points check sensitivity on the corresponding supported cohorts. Threshold stability on future benign traffic remains a separate question, particularly when feature granularity changes or benign score distributions shift \citep{barber2023nonexchangeable,nouman2026granularity,alert2026budget}. Restrictive nominal allocations can also lead to infeasible empirical calibration at finite sample sizes, as characterized in Section~\ref{sec:fpr}.

**Updated Phrasly version:**

As described above, targets are only matched over grids with common support, excluding a substantial number of targets with large minimum FPRs. The ranges of FPRs are determined by held-out benign results, and maximum achievable TPRs by held-out attack results. Interpolated values, together with all points achieving feasible (FPR, TPR) pairs, provide a further check over targets with the relevant grid support. Obvious extensions include robustness of chosen thresholds to new benign data, for example with finer-grained features and different resulting benign statistics \citep{barber2023nonexchangeable,nouman2026granularity,alert2026budget}. Also, overly small assigned FPR levels may be impractical to achieve empirically for small numbers of targets and benign observations, as discussed in Section~\ref{sec:fpr}.

**Status:** Completed

**Note:** Phrasly returned passages 061 and 062 as one merged paragraph; the output was split at the sentence boundary after "Moreover, there are only six corpora to resample over." (text itself unmodified).

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Keep empirical envelope, observed points, future uncertainty and calibration sample size. Remove stray subject–verb comma.

**Final integrated version:**

As described above, methods are only matched over grids with common support, excluding a substantial number of targets with large minimum FPRs. The FPR brackets are determined by held-out benign results, and the observed upper TPR envelope by held-out attack results. Raw interpolation and observed feasible operating points provide a further check over targets with the relevant grid support. Threshold stability on new benign data remains uncertain, for example with changes in feature granularity or benign score distributions \citep{barber2023nonexchangeable,nouman2026granularity,alert2026budget}. Also, overly small assigned FPR levels may be infeasible empirically with limited benign calibration observations, as discussed in Section~\ref{sec:fpr}.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 062 — Threats to validity and limitations

**Source file:** `sections/limitations.tex`

**Location:** Threats to validity and limitations; paragraph 5 of that section; sentences 1–5 of 5

**Original Pangram-flagged text:**

The protocol assumes compatible features, trusted peers, and enough benign history for scaling, local fitting, references, and calibration. The strict-scaling study changes the role of target moments in development and leaves other benign requirements in place. The external adaptations use a shared record representation and differ from their original packet-level or family-disjoint evaluations. The family intervention removes one stratum-specific attack label from supervised training. Its nominal detection results describe performance under that intervention, with related behaviors still available in other families.

**Updated Phrasly version:**

All variants therefore require suitable common features, suitable peers, and a large number of benign observations to estimate scales, fit local models, provide comparison targets and choose thresholds. Only the use of target estimates of moments is altered, under strict scaling. Each of the other modifications is based on a common set of features and statistics computed over all records, compared to packets or disjoint sets of packets by family. Finally, removing some attacks from the supervision set only removes those attack labels for one family, although similar attacks will generally be represented by other families.

**Status:** Completed

**Note:** See note on Passage 061 (merged output split at the sentence boundary).

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore trust, references, strict-scaling scope and one-label intervention. Remove suggestion of using all records.

**Final integrated version:**

The protocol requires suitable common features, trusted peers and enough benign observations to estimate scales, fit local models, construct references and choose thresholds. Under strict scaling in development, only the use of target moments is altered. The external adaptations use a shared record representation and differ from their original packet-level or family-disjoint evaluations. Finally, the family intervention removes one stratum-specific attack label from supervised training. Nominal detection is measured with related behaviors still available in other families.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 063 — Conclusion

**Source file:** `sections/conclusion.tex`

**Location:** Conclusion; paragraph 1 of that section; sentences 1–2 of 2

**Original Pangram-flagged text:**

This study introduced Peer-Wise Calibrated Experts (PACE) for collaborative IoT intrusion detection with benign-only target adaptation. PACE retains expert-specific supervised decisions, models complementary deviations in feature and peer-response space, and calibrates three decision channels against trusted target behavior.

**Updated Phrasly version:**

This paper presents PACE, a method for combining the outputs of multiple experts to detect intrusions on an IoT device, adapting to a new benign-only target. As well as retaining each expert's supervised output, PACE learns the expected variation both in features and in the other peers' responses, and applies calibration to all three quantities.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Targets include more than devices. Restore fixed decisions and three decision channels.

**Final integrated version:**

This paper presents Peer-Wise Calibrated Experts (PACE), a method for combining the outputs of multiple experts for collaborative IoT intrusion detection with benign-only target adaptation. As well as retaining each fixed peer's supervised decision, PACE learns the expected variation both in features and in the peers' responses, and calibrates all three decision channels against trusted benign target behavior.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 064 — Conclusion

**Source file:** `sections/conclusion.tex`

**Location:** Conclusion; paragraph 2 of that section; sentences 1–5 of 5

**Original Pangram-flagged text:**

Across six public corpora and 58 eligible detection tasks, PACE improves average detection over the same-calibration mean-local control by 2.61--3.29 percentage points at realized false-positive rates of 1\% and 5\% on the corresponding supported subsets. These gains correspond to relative reductions of approximately 18--26\% in the control's macro-weighted missed-detection rate. Gains against the evaluated MCDE adaptation range from 6.43 to 7.90 percentage points. The controlled six-corpus analysis also finds gains of 2.19--2.36 percentage points over mean-score fusion at 1\% realized FPR, with both paired intervals above zero. The earlier exploratory two-corpus evaluation identifies conditions in which preserving individual peer decisions yields larger detection gains.

**Updated Phrasly version:**

For all 58 applicable experiments over 6 datasets, PACE outperformed a mean-local baseline, using equivalent calibration data, by 2.61 to 3.29 percentage points of detected intrusions, for 1\% and 5\% realized FPR respectively. This represents an 18 to 26\% reduction in the mean macro-precision of undetected intrusions for these baselines. All variants of MCDE considered were outperformed by 6.43 to 7.90 percentage points. Restricting to 6 common datasets, PACE outperformed simple averaging of the peers' scores by 2.19 to 2.36 percentage points for 1\% realized FPR, with both 95\% CI strictly positive. As described in Section V-A, there is also evidence from 2 datasets that retaining the peers' original supervised outputs can provide substantial further improvement.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore pair-specific supported tasks, miss-rate denominator, one MCDE adaptation and exploratory scope. Remove invalid section pointer.

**Final integrated version:**

Across six public corpora and 58 eligible detection tasks, PACE improves average detection over the same-calibration mean-local control by 2.61--3.29 percentage points at realized false-positive rates of 1\% and 5\% on the corresponding supported subsets. This represents an approximately 18--26\% reduction in the control's macro-weighted miss rate. The evaluated MCDE adaptation was outperformed by 6.43 to 7.90 percentage points. In the controlled six-corpus comparison, PACE outperformed simple averaging of the peers' scores by 2.19 to 2.36 percentage points for 1\% realized FPR, with both paired 95\% confidence intervals strictly positive. The earlier exploratory comparison on two datasets also shows where retaining individual peer decisions yielded larger gains.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 065 — Conclusion

**Source file:** `sections/conclusion.tex`

**Location:** Conclusion; paragraph 3 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

Gains were largest where the control left appreciable detection headroom. Superiority was not established on the additional near-saturated IoT-23 cohort. On one host CPU thread, onboarding from standardized observations with ten fixed peers took 1.88~s and batch inference processed about 53,700 prepared records per second. The principal operational limitation is that historical thresholds can yield high false-alert rates on later benign traffic.

**Updated Phrasly version:**

It is therefore not surprising that greater improvements were achieved where there was more scope for improvement by the baseline. No consistent improvement could be detected for the extra near-saturated datasets, IoT-23. On a single CPU core, calibration took 1.88 s given 10 pre-computed peer observations, and classification required about 1/53,700 s per pre-processed sample. As noted above, a significant drawback of this approach is that thresholds learned on earlier benign samples may result in very high FPR.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore validation outcome and distinguish complete onboarding from calibration and batch throughput from latency.

**Final integrated version:**

Greater improvements were achieved where the baseline left more detection headroom. Superiority was not established on the additional near-saturated IoT-23 cohort. On one host CPU thread, onboarding from standardized observations with ten fixed peers took 1.88~s and batch inference processed about 53,700 prepared records per second. As noted above, a significant drawback of this approach is that thresholds learned on earlier benign samples may result in very high FPR on later benign traffic.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 066 — Conclusion

**Source file:** `sections/conclusion.tex`

**Location:** Conclusion; paragraph 4 of that section; sentences 1–2 of 2

**Original Pangram-flagged text:**

Future evaluations should test previously unexamined corpora and assess when changes in benign traffic warrant recalibration. PACE shows how collaborative intrusion detection can preserve individual supervised decisions while using the same peers' joint responses as a source of target-specific anomaly evidence.

**Updated Phrasly version:**

It would be valuable to extend this study to other datasets, and to determine the extent of benign variation that would require recalibration. Overall, PACE demonstrates the benefit of combining the supervised outputs of a set of peers with information from their combined behaviour when responding to a target.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore separate decisions and joint anomaly representation.

**Final integrated version:**

It would be valuable to extend this study to previously unexamined datasets, and to determine the extent of benign variation that would require recalibration. Overall, PACE demonstrates the benefit of retaining each peer's supervised decision while using their joint responses as target-specific anomaly evidence.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 067 — Dataset inputs and feature construction

**Source file:** `sections/supplement.tex`

**Location:** Dataset inputs and feature construction; paragraph 1 of that section; sentences 1–3 of 3

**Original Pangram-flagged text:**

Table~\ref{tab:dataset-inputs} describes the evaluated feature representations and access sources. Numerical features receive the transformation \(\operatorname{sgn}(v)\log(1+|v|)\) before shared standardization. Filtering and retention precede ordering and partitioning within each client.

**Updated Phrasly version:**

Table~\ref{tab: dataset-inputs} summarizes the various input forms and how they may be accessed. All numeric values are transformed using \(\operatorname{sgn}(v)\log(1+|v|)\), then standardized. As described, filtering and sub-sampling are applied prior to any sorting and splitting into training and test sets.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Fix key and retain shared standardization and within-client scope.

**Final integrated version:**

Table~\ref{tab:dataset-inputs} summarizes the various input forms and how they may be accessed. Numerical features are transformed using \(\operatorname{sgn}(v)\log(1+|v|)\), then standardized using the shared scaler. As described, filtering and sub-sampling are applied prior to sorting and partitioning within each client.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 068 — Dataset inputs and feature construction

**Source file:** `sections/supplement.tex`

**Location:** Dataset inputs and feature construction; paragraph 2 of that section; sentences 1–9 of 9

**Original Pangram-flagged text:**

IoT-23 uses reservoirs of up to 200,000 benign and 60,000 malicious records per detailed label and capture, before merging malicious labels into attack types. In captures above \(1.5\times10^9\) bytes, each label group above 20,000 rows per million-row block is thinned to 2\% without replacement before reservoir sampling. TON\_IoT retains up to 150,000 benign records per selected host and 60,000 per host and attack type. In each two-million-row source block, host and label groups use a 60,000-row intermediate reservoir. Groups above 20,000 rows are thinned to 3\% of their original size, subject to that capacity. CTU-13 retains up to 200,000 benign and 60,000 attack records per scenario. Gotham retains up to 200,000 benign records per capture and 40,000 per attack type after constructing whole-second features. UNSW minute records receive labels from the supplied nonoverlapping annotation intervals and retain source order. All compared methods within a stratum use the same retained features.

**Updated Phrasly version:**

For IoT-23, all available records (up to 200,000 benign, 60,000 attacks) corresponding to each fine-grained attack and network capture are kept. The attacks are then combined into broader categories. If the total size of a network capture exceeds \(1.5\times10^9\) bytes, all groups of more than 20,000 records per \(10^6\) consecutive records are first randomly reduced to 2\% (without replacement) and then sampled. For TON\_IoT, a maximum of 150,000 benign records and 60,000 records for each attack and host combination is retained. That is, all records corresponding to each host and label combination within \(2\times10^6\) consecutive records are sampled into a common pool of 60,000 records, first randomly reduced to 3\% if there are more than 20,000. Up to 200,000 benign records and 60,000 attacks are retained for each scenario of CTU-13. For Gotham, up to 200,000 benign records per capture and 40,000 per attack are retained, after aggregation over complete seconds. The UNSW data are labelled according to the provided non-overlapping time intervals, with records otherwise kept in original order. As far as possible, all methods being compared for a given stratum are given identical inputs.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Preserve label reservoirs and host-specific caps, minute records and identical retained features.

**Final integrated version:**

For IoT-23, reservoirs hold up to 200,000 benign and 60,000 malicious records per detailed label and capture. The attacks are then combined into broader categories. If the total size of a network capture exceeds \(1.5\times10^9\) bytes, all label groups of more than 20,000 records per \(10^6\) consecutive records are first randomly reduced to 2\% (without replacement) and then sampled into reservoirs. For TON\_IoT, a maximum of 150,000 benign records per selected host and 60,000 records for each attack type and host combination is retained. In each two-million-row source block, host and label groups use a 60,000-row intermediate reservoir. Groups above 20,000 rows are thinned to 3\% of their original size, subject to that capacity. Up to 200,000 benign records and 60,000 attack records are retained for each scenario of CTU-13. For Gotham, up to 200,000 benign records per capture and 40,000 per attack type are retained, after aggregation over complete seconds. The UNSW minute records are labelled according to the provided non-overlapping time intervals, with records otherwise kept in original order. All methods being compared within a stratum use the same retained features.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 069 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 1 of that section; sentences 1–4 of 4

**Original Pangram-flagged text:**

Table~\ref{tab:external-nominal} gives the nominal values of the external adaptations. The FPR differences at nominal \(\alpha\) motivate reporting Table~\ref{tab:external} as the primary external contrast. Nominal comparisons include all 58 tasks. At matched rates, each pair contributes only supported tasks.

**Updated Phrasly version:**

Nominal parameters for these external adaptations are given in Table~\ref{tab:external-nominal}. Since the resulting FPRs can differ substantially from the nominal value \(\alpha\), results in Table~\ref{tab: external} are considered the principal results for external data. However, all 58 tasks are included under nominal values. For matched rates, only tasks feasible for a given pair of methods are included.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Fix table key and identify external comparisons and joint support.

**Final integrated version:**

Results at nominal budgets for these external adaptations are given in Table~\ref{tab:external-nominal}. Since the resulting FPRs can differ substantially from the nominal value \(\alpha\), results in Table~\ref{tab:external} are considered the primary external comparison. However, all 58 tasks are included under nominal values. For matched rates, only tasks supported by both methods in a given pair are included.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 070 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 2 of that section; sentences 1–1 of 1

**Original Pangram-flagged text:**

The threshold grid, stated as percent of benign records, is

**Updated Phrasly version:**

The range of thresholds tried was specified as a percentage of the number of benign records:

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** A

**Corrections and rationale:** None. The displayed values specify the discrete grid.

**Final integrated version:**

The range of thresholds tried was specified as a percentage of the number of benign records:

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 071 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 4 of that section; sentences 1–9 of 9

**Original Pangram-flagged text:**

Interpolation without the running maximum preserves all four primary estimates, intervals, and counts at the displayed precision. A separate analysis maximizes observed TPR subject to the strict realized-FPR cap for each method, target, and seed. It starts with the original matched cohorts. For every target and all three learning seeds in each cohort, both methods attain a measured operating point at or below the cap. Thus the counts remain 33, 33, 48, and 47. The half-record tolerance applies to primary cohort membership and raw interpolation. The observed-point cap uses the measured FPR directly. Table~\ref{tab:feasible} gives the resulting positive gains, with no target loss greater than one percentage point. Selecting the point with highest observed TPR uses held-out attack labels, so the comparison describes retrospective trade-offs.

**Updated Phrasly version:**

All main results, confidence intervals and the number of tasks can be reproduced to the precision shown by simple interpolation. We have also determined the maximum achieved TPR subject to a maximum *realized* FPR, for each target and method and each of three seeds. This begins with the cohorts determined for matching. All targets were achievable under this criterion for both methods and all three seeds. Hence, the numbers of tasks are unchanged, namely 33, 33, 48 and 47. Note that the half-record margin was allowed only in deciding cohort membership and interpolating between untried thresholds. There is no such allowance when requiring the achieved FPR to be under the desired maximum. Positive differences only are shown in Table~\ref{tab: feasible}; no target has a reduction of more than 1 percentage point. Obviouly, this involves knowledge of which held-out records are attacks.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Restore raw interpolation, observed cap, tolerance, retrospective label use, pronoun and key.

**Final integrated version:**

All four primary estimates, intervals and task counts can be reproduced to the precision shown by interpolation without the running maximum. A separate analysis determines the highest observed TPR subject to a strict realized-FPR cap, for each target and method and each of three seeds. This begins with the cohorts determined for matching. Both methods attained an observed operating point at or below the cap for every included target and all three seeds. Hence, the numbers of tasks are unchanged, namely 33, 33, 48 and 47. Note that the half-record margin was allowed only in deciding cohort membership and performing raw interpolation. There is no such allowance when requiring the achieved FPR to be at or below the desired maximum. Table~\ref{tab:feasible} shows that all four differences are positive. No target has a reduction of more than 1 percentage point. Selecting the highest observed TPR uses held-out attack labels, so the comparison is retrospective.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 072 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 5 of that section; sentences 1–10 of 10

**Original Pangram-flagged text:**

Evidence is reconstructed using the original fitting and evaluation protocol. Searches are classified by the omitted-fold criterion at \(1/64\) and at the selected multiplier. An infeasible fallback has \(Q_B(1/64)>B\). At the primary settings (Table~\ref{tab:cal-outcomes}), the upper endpoint is selected three times per configuration for the anchor and bank, and three and five times for the peer channel at nominal 1\% and 5\%, respectively. The other feasible outcomes are interior. No feasible lower-endpoint return occurs across the full grid. Its 12 budgets yield 1,096 peer, 694 anchor, and 1,268 bank fallbacks out of 4,176 searches per channel. Both fitting sizes are counted and share the same peer channel. At the lowest budget, 0.05\%, fallback occurs 109--154 times per channel and fitting size. All searches are feasible at 25\%.

**Updated Phrasly version:**

All evidence is recalculated as before. All searches are classified according to omission of 1/64 and the relevant multiple. Otherwise the fallback is infeasible if \(Q_B(1/64)>B\). For the main choices of parameters (Table~\ref{tab: cal-outcomes}) the maximum value was chosen for 3 out of 3 settings, for both the anchor and the bank. For the peer channel it was chosen for 3 and 5 out of 3 settings, at 1\% and 5\% nominal. All other feasible solutions were strictly interior values; none attained the minimum value, for any of the budgets. Over all 12 budgets there were 1,096, 694 and 1,268 fallback solutions for the peer, anchor and bank channels respectively, out of 4,176 searches. As described above, both fit sizes are included, using the same peer channel. For a budget of 0.05\%, there are between 109 and 154 fallback solutions, per channel and fit size. All searches are feasible with a budget of 25\%.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Restore fold criterion, counts per configuration and search denominators. Fix key.

**Final integrated version:**

Evidence is reconstructed using the original fitting and evaluation protocol. Searches are classified by the omitted-fold criterion at \(1/64\) and at the selected multiplier. An infeasible fallback has \(Q_B(1/64)>B\). For the main choices of parameters (Table~\ref{tab:cal-outcomes}) the upper endpoint was chosen three times per configuration for both the anchor and the bank. For the peer channel it was chosen for three and five times per configuration at nominal 1\% and 5\%, respectively. All other feasible solutions were strictly interior values; none attained the minimum value, for any of the budgets. Over all 12 budgets there were 1,096, 694 and 1,268 fallback solutions for the peer, anchor and bank channels respectively, out of 4,176 searches per channel. As described above, both fit sizes are included, using the same peer channel. For a budget of 0.05\%, there are between 109 and 154 fallback solutions, per channel and fit size. All searches are feasible with a budget of 25\%.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 073 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 6 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

The anchor-collapse alternative drops the bank and assigns the full local allowance \(r\alpha\) to the anchor when \mbox{\(250\,a_0r\alpha<1\)}. It retains the cross-fitted calibration procedure. The in-sample block-maximum variant thresholds each expert at the maximum of its contiguous-block quantiles. The resolution-aware variant uses block length \(\max\{250,\lceil2/B\rceil\}\) for channel budget \(B\). The pooled conformal-rank variant selects the \(\lfloor u_j(\lambda)(|C|+1)\rfloor\)th largest score on \(C\), clipping the rank to the interval from 1 to \(|C|\). Its fitted criterion counts ties at the threshold, and evaluation uses strict exceedance. Forward chaining fits each fold's thresholds from preceding observations and evaluates folds with an available prefix.

**Updated Phrasly version:**

As described in Section~\ref{sec: anchor-collapse}, this method allocates all of the local budget, \(r\alpha\), to the anchor if \(250\,a_0r\alpha<1\), with no allocation to the bank. As before, the thresholds are cross-fit. For the in-sample block maximum, the threshold for each expert is the largest of the quantiles computed over adjacent blocks. For the version allowing for the resolution, blocks of length \(\max\{250,\lceil2/B\rceil\}\) are used, where \(B\) is the budget allocated to the relevant channel. For the pooled conformal rank, the threshold is the \(\lfloor u_j(\lambda)(|C|+1)\rfloor\)th largest value in \(C\), truncated to lie between 1 and \(|C|\). For fitting, all values equal to the cutoff on \(C\) are included; for evaluation, only values exceeding the cutoff. For forward chaining, thresholds are fit using all preceding data and applied to all subsequent folds.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Remove nonexistent label, clarify rank clipping and forward chaining.

**Final integrated version:**

The anchor-collapse alternative allocates all of the local budget, \(r\alpha\), to the anchor if \mbox{\(250\,a_0r\alpha<1\)}, dropping the bank. As before, the thresholds are cross-fit. For the in-sample block maximum, the threshold for each expert is the largest of the quantiles computed over adjacent blocks. For the version allowing for the resolution, blocks of length \(\max\{250,\lceil2/B\rceil\}\) are used, where \(B\) is the budget allocated to the relevant channel. For the pooled conformal rank, the threshold is the \(\lfloor u_j(\lambda)(|C|+1)\rfloor\)th largest value in \(C\), with the rank clipped to lie between 1 and \(|C|\). For fitting, all values equal to the cutoff on \(C\) are included; for evaluation, only values exceeding the cutoff. For forward chaining, each fold's thresholds are fit using preceding observations, and only folds with an available prefix are evaluated.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 074 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 7 of that section; sentences 1–7 of 7

**Original Pangram-flagged text:**

Other contrasts preserve the cross-fitted rule. They remove the Gaussian score from the bank, distribute the bank allowance equally across its three expert families and then among their members, or calibrate the second-largest bank score as a single expert. Nominal ablations remove each feature, rarity, or response family, remove the anchor, combine the two local tiers, use margins for the response expert, reduce the local reserve, or fuse peer evidence. The peer-only variant uses the full nominal budget with in-sample calibration. The Bonferroni comparison assigns fixed marginal peer shares and uses a block-maximum mean-local channel. The local-only variant applies a block-maximum threshold to the mean-local ensemble. These comparisons share nominal budgets and can differ in realized FPR.

**Updated Phrasly version:**

Each of the following also uses cross-fitting. The bank may exclude the Gaussian statistic; its budget may be divided equally between the 3 families, and equally between members of each family; or the 2nd largest value in the bank may be treated as a single further expert. Various features, rarity and response statistics may be omitted; the anchor may be omitted; the 2 local tiers may be pooled; margins may be used for the response statistic; the local budget reduced; and all peer statistics pooled. The peer channel may be searched over its entire nominal budget, calibrated in-sample. Fixed proportions of the nominal peer budget may be allocated to each statistic, with the mean-local searched over by block maximum. Finally, the mean-local ensemble may be searched over by block maximum. All of these use the nominal budgets, although the attained FPR may vary.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** D

**Corrections and rationale:** Separate cross-fitted contrasts and nominal removals from peer-only, Bonferroni and local-only alternatives.

**Final integrated version:**

Three other contrasts also use cross-fitting. The bank may exclude the Gaussian statistic; its budget may be divided equally between the 3 families, and equally between members of each family; or the 2nd largest value in the bank may be treated as a single expert for calibration. In nominal ablations, each feature, rarity or response family may be omitted; the anchor may be omitted; the 2 local tiers may be pooled; margins may be used for the response statistic; the local budget reduced; and all peer statistics pooled. The peer-only variant uses the full nominal budget with in-sample calibration. The Bonferroni comparison assigns fixed marginal peer shares and uses a block-maximum mean-local channel. The local-only variant applies a block-maximum threshold to the mean-local ensemble. All of these use the nominal budgets, although the attained FPR may vary.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 075 — Supplementary experimental analyses

**Source file:** `sections/supplement.tex`

**Location:** Supplementary experimental analyses; paragraph 8 of that section; sentences 1–10 of 10

**Original Pangram-flagged text:**

The D\"IoT adaptation limits peers to 1,000 benign rows per round and uses an approximately 5,000-row aggregate peer prefix plus all \(N\) target fitting rows for symbol fitting. The sequence optimization uses Adam at \(10^{-3}\) and batches of 256. The MCDE adaptation floors global coordinate scales at the larger of \(10^{-3}\) and 5\% of the median training standard deviation among coordinates with deviation above \(10^{-6}\). The floor is \(10^{-3}\) if that set is empty. Modes with fewer than 20 fitting records use the global scales. In larger modes, each coordinate scale is floored at 5\% of its global scale. Its mode-specific empirical tail requires at least 500 reference rows in the mode, with a pooled fallback. The supervised fit samples equally from benign and attack classes, with replacement if the smaller class has too few records for the selected size. Local scores with sampling caps use a deterministic draw from the fitting prefix for each local seed. These settings describe the benchmark adaptations.

**Updated Phrasly version:**

For D"IoT, there is a maximum of 1,000 benign rows per peer per round, and in addition to all \(N\) rows to be fitted, about 5,000 rows make up the peer prefix. As described earlier, the learning rate for the sequence parameters is \(10^{-3}\) using Adam, with a batch size of 256. For MCDE, the lower bound for all global scales is max(\(10^{-3}\), 5\% of the median of the training standard deviations over all coordinates with a standard deviation greater than \(10^{-6}\)), or \(10^{-3}\) if there are no such coordinates. Modes with less than 20 rows to fit will all have global scales. Otherwise, the scale of each coordinate is bounded below by 5\% of the corresponding global scale. There should be at least 500 rows available as references to estimate the empirical tail for each mode, failing which it is estimated pooling over all modes. For supervised fitting, an equal number of benign and attack examples are sampled uniformly, sampling with replacement if necessary. Where there is a maximum number of samples to be drawn when computing local scores, one row is drawn deterministically from the peer prefix of fitting data, based on the local random seed. All parameters are as described above for the benchmarks.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Repair accent, symbol fitting, mode fallback, sampling condition and deterministic target prefix.

**Final integrated version:**

For D\"IoT, there is a maximum of 1,000 benign rows per peer per round, and in addition to all \(N\) target rows for symbol fitting, about 5,000 rows make up the aggregate peer prefix for that fit. The learning rate for the sequence parameters is \(10^{-3}\) using Adam, with a batch size of 256. For MCDE, the lower bound for all global scales is max(\(10^{-3}\), 5\% of the median of the training standard deviations over all coordinates with a standard deviation greater than \(10^{-6}\)), or \(10^{-3}\) if there are no such coordinates. Modes with less than 20 rows to fit will all have global scales. Otherwise, the scale of each coordinate is bounded below by 5\% of the corresponding global scale. At least 500 reference rows in a mode are required to estimate its empirical tail, with a pooled fallback. For supervised fitting, equal numbers of benign and attack examples are sampled, with replacement if the smaller class has too few records for the selected size. Where there is a maximum number of samples to be drawn when computing local scores, the sample is drawn deterministically from the target fitting prefix, based on the local random seed. These settings describe the benchmark adaptations.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---

## Passage 076 — Data and code availability

**Source file:** `main.tex`

**Location:** Data and code availability; paragraph 1 of that section; sentences 2–2 of 2

**Original Pangram-flagged text:**

The datasets used in this study are publicly accessible through the original sources listed in \ref{app:data}, subject to their respective access and redistribution conditions.

**Updated Phrasly version:**

All data can be obtained from the sources given in \ref{app: data}, according to the applicable terms of use.

**Status:** Completed

**Integration status:** Integrated

**Acceptance category:** C

**Corrections and rationale:** Correct appendix key and restrict availability to public datasets under their own terms.

**Final integrated version:**

The public datasets can be obtained from the sources given in \ref{app:data}, according to the applicable access and redistribution conditions.

**Verification status:** Verified against the source span, technical meaning, citation and reference commands, compiled PDF and rendered layout.

---
