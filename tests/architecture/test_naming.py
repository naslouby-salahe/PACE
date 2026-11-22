import ast
import re

import pytest

from tests.architecture.source_index import REPOSITORY_ROOT, SOURCE_ROOT

HISTORY_WORDS = frozenset(
    {
        "legacy",
        "historical",
        "historically",
        "obsolete",
        "deprecated",
        "workaround",
        "hack",
        "kludge",
        "shim",
        "wip",
        "todo",
        "fixme",
        "xxx",
        "scratch",
        "prototype",
        "interim",
        "stopgap",
        "formerly",
        "previously",
    }
)
PROJECT_STEP_TOKEN = re.compile(r"^[mjru]\d+$")
VERSION_TOKEN = re.compile(r"^v\d+$")


def _tokens(name: str) -> list[str]:
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    return [token.lower() for token in re.split(r"[_\W]+", spaced) if token]


def _declared_names(tree: ast.Module) -> list[tuple[str, int]]:
    names: list[tuple[str, int]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            names.append((node.name, node.lineno))
        elif isinstance(node, ast.Name):
            names.append((node.id, node.lineno))
        elif isinstance(node, ast.Attribute):
            names.append((node.attr, node.lineno))
        elif isinstance(node, ast.arg | ast.keyword) and node.arg is not None:
            names.append((node.arg, node.lineno))
    return names


def weird_name_findings(label: str, text: str) -> list[str]:
    findings: list[str] = []
    for name, line in _declared_names(ast.parse(text)):
        for token in _tokens(name):
            if token in HISTORY_WORDS:
                findings.append(f"{label}:{line} {name}: history or scratch word {token!r}")
            elif PROJECT_STEP_TOKEN.match(token) or VERSION_TOKEN.match(token):
                findings.append(f"{label}:{line} {name}: internal step or version tag {token!r}")
    return findings


def _repository_findings() -> list[str]:
    findings: list[str] = []
    for root in (SOURCE_ROOT, REPOSITORY_ROOT / "tests"):
        for path in sorted(root.rglob("*.py")):
            findings.extend(
                weird_name_findings(
                    str(path.relative_to(REPOSITORY_ROOT)), path.read_text(encoding="utf-8")
                )
            )
    return findings


def test_no_history_or_internal_step_names_in_source_or_tests() -> None:
    assert not _repository_findings()


@pytest.mark.parametrize(
    "source",
    [
        "def legacy_loader(): ...\n",
        "class HistoricalPolicy: ...\n",
        "x = obj.deprecated_value\n",
        "def run_m5(): ...\n",
        "def f(u3): ...\n",
        "class Schema:\n    TON_IOT_ZEEK_ENGINEERED_V1 = 1\n",
        "workaround_count = 3\n",
        "def todo_later(): ...\n",
        "call(previously_used=1)\n",
    ],
)
def test_naming_rule_rejects_internal_history_and_step_names(source: str) -> None:
    assert weird_name_findings("src/pace/example.py", source)


@pytest.mark.parametrize(
    "source",
    [
        "def load_scenario(): ...\n",
        "class UnswDevice:\n    UNSW_IOT_ATTACK_FLOWS_G1 = 1\n",
        "state = ZeekConnectionState.S0\n",
        "def previous_margins(): ...\n",
        "x0 = 1\n",
    ],
)
def test_naming_rule_accepts_domain_vocabulary(source: str) -> None:
    assert not weird_name_findings("src/pace/example.py", source)
