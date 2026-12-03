"""Regression check for Socratic's domain routing.

SKILL.md step 1 is the single routing rule: always 00 + 07, every matched
signal adds all of its domains, then one pass of dependencies. The presets
table at the end of SKILL.md claims to be *derived* from that rule. This
script recomputes every preset from the tables and fails if any row
disagrees, so an edit to the routing cannot silently change behavior.

It also checks that PROMPT.md (the self-contained prompt) mirrors SKILL.md's
signal table, dependencies, and presets exactly, since that copy has drifted
before.

Usage: python scripts/check_routing.py    (no dependencies, exits 1 on failure)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALWAYS = {"00", "07"}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def table_rows(text, header_prefix):
    """Data rows of the first markdown table whose header starts with header_prefix."""
    lines = text.split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith(header_prefix))
    rows = []
    for line in lines[start + 2:]:  # skip header and |---| separator
        if not line.startswith("|"):
            break
        rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def domains(cell):
    return set(re.findall(r"\b\d\d\b", cell))


def parse_skill(text):
    signals = table_rows(text, "| Signal in the request or project |")
    deps = {r[0].split()[0]: domains(r[1]) for r in table_rows(text, "| Selected | Also add |")}
    presets = table_rows(text, "| Building | Signals that fire |")
    return signals, deps, presets


def parse_prompt_deps(text):
    # PROMPT.md writes dependencies as bullets: "- 04 API → 05 (why)".
    pairs = re.findall(r"^- (\d\d) [^→\n]+→ ([\d, ]+)", text, re.M)
    return {src: domains(targets) for src, targets in pairs}


def signal_domains(signals, label):
    """Domains for the one signal row whose comma/colon-separated terms include label."""
    hits = [r for r in signals
            if label.lower() in [t.strip().lower() for t in re.split(r"[,:]", r[0])]]
    if len(hits) != 1:
        raise ValueError(f"preset label {label!r} matches {len(hits)} signal rows, expected 1")
    return domains(hits[0][1])


def route(signals, deps, labels):
    selected = set(ALWAYS)
    for label in labels:
        selected |= signal_domains(signals, label)
    for d in list(selected):  # one pass is enough: dependency targets have no deps (checked below)
        selected |= deps.get(d, set())
    return selected


def main():
    failures = []
    skill, prompt = read("SKILL.md"), read("PROMPT.md")
    signals, deps, presets = parse_skill(skill)

    for src, targets in deps.items():
        chained = targets & deps.keys()
        if chained:
            failures.append(f"dependency {src} -> {sorted(chained)} chains; one pass would be incomplete")

    for name, fired, expected in presets:
        # "(+ 04 → 05)" annotations explain the dependency step; they are not signals.
        labels = [l.strip() for l in re.sub(r"\(.*?\)", "", fired).split(",")]
        labels = [l for l in labels if l and l != "none"]
        got, want = route(signals, deps, labels), domains(expected)
        status = "ok  " if got == want else "FAIL"
        print(f"{status} {name}")
        if got != want:
            failures.append(f"preset {name!r}: rule gives {sorted(got)}, table says {sorted(want)}")

    p_signals = table_rows(prompt, "| Signal | Domains |")
    p_presets = table_rows(prompt, "| Building | Signals that fire |")
    if p_signals != signals:
        failures.append("PROMPT.md signal table differs from SKILL.md")
    if p_presets != presets:
        failures.append("PROMPT.md presets table differs from SKILL.md")
    if parse_prompt_deps(prompt) != deps:
        failures.append("PROMPT.md dependency list differs from SKILL.md")

    for f in failures:
        print("FAIL", f)
    print(f"{len(presets)} presets checked, {len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
