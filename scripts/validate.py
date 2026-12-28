"""Optional structural checks for completed Tailor-spec drafts and capabilities."""
import argparse
import re
from collections import Counter
from pathlib import Path


def section(doc, name):
    parts = re.split(r"^#{2,3} " + re.escape(name) + r"\n", doc, maxsplit=1, flags=re.M)
    return re.split(r"^## ", parts[-1], maxsplit=1, flags=re.M)[0] if len(parts) > 1 else ""


def ids(text):
    return set(re.findall(r"(?<![\w.])[RS]\d+\b", text))


def validate(folder):
    errors = []
    capability = folder.parent.name == "capabilities" or any(
        (folder / name).exists() for name in ("capability.md", "verification.md")
    )
    single = "capability.md" if capability else "compact-spec.md"
    split = ["requirements.md", "design.md"]
    split += ["verification.md"] if capability else ["test-plan.md", "tasks.md"]
    if (folder / single).exists():
        if any((folder / name).exists() for name in split):
            return ["mixed single and split layouts"]
        files = [single]
    else:
        files = split

    docs = []
    for name in files:
        path = folder / name
        if not path.is_file():
            return [f"missing {name}"]
        doc = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
        docs.append(doc + "\n")

    req, design, checks = [docs[0]] * 3 if len(files) == 1 else docs[:3]
    if len(files) == 1 or capability:
        design = section(design, "Design")
        checks = section(checks, "Verification")
    else:
        checks = section(checks, "Verification Matrix")
    criteria = section(req, "Requirements" if capability else "Acceptance Criteria")
    entries = re.findall(r"^- \*\*(R\d+):\*\*(.*)$", criteria, re.M)
    if not entries:
        errors.append("missing requirement definitions")
    for key, count in Counter(k for k, _ in entries).items():
        if count > 1:
            errors.append(f"duplicate {key}")
    active = {k for k, line in entries if "(withdrawn)" not in line}
    rows = {}
    for line in checks.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        key = cells[0]
        if not re.fullmatch(r"[RS]\d+", key):
            continue
        if key in rows:
            errors.append(f"duplicate row {key}")
        rows[key] = cells
        levels = {"Integration"} if key.startswith("S") else {"Acceptance", "Integration"}
        if (len(cells) != (5 if capability else 6) or cells[1] not in levels
                or cells[2] not in {"Manual", "Automated"} or not all(cells[3:5])):
            errors.append(f"invalid verification {key}")

    plan = ""
    if not capability:
        states = []
        for name, doc in zip(files, docs):
            status = re.findall(r"^Status: (.+)$", doc, re.M)
            if len(status) != 1 or status[0] not in ("Draft", "Approved", "Implemented", "Verified"):
                errors.append(f"invalid status in {name}")
                return errors
            states.append(status[0])
        if len(states) > 1:
            if any(s not in ("Draft", "Approved") for s in states[:-1]):
                errors.append("progress outside task owner")
            if any(s != "Approved" for s in states[:-1]) and states[-1] != "Draft":
                errors.append("unapproved upstream phase")
            if states[1] != states[2]:
                errors.append("design and test plan must be reviewed together")
            if states[0] == "Draft" and "Approved" in states[1:3]:
                errors.append("design before requirements approval")
        plan = section(docs[-1], "Plan" if len(files) == 1 else "Implementation Plan")
        tasks = re.findall(r"^- \[[ xX]\] (.*)$", plan, re.M)
        if not tasks or any(not any(k.startswith("R") for k in ids(task)) for task in tasks):
            errors.append("missing or unlinked task")
        for key in sorted(active - ids("\n".join(tasks))):
            errors.append(f"no task for {key}")
        if states[-1] in ("Implemented", "Verified") and re.search(r"^\s*- \[ \]", plan, re.M):
            errors.append("unfinished task")
        if states[-1] == "Verified":
            if any(not row[-1].lower().startswith("[x]") for row in rows.values()):
                errors.append("open verification")
            if section(docs[0 if len(files) == 1 else 2], "Gaps & Deferrals").strip():
                errors.append("unresolved gaps")

    seams = {key for key in ids(design) if key.startswith("S")}
    expected = active | seams
    for key in sorted(expected - rows.keys()):
        errors.append(f"missing row {key}")
    for key in sorted((ids(design + "\n" + plan) | rows.keys()) - expected):
        errors.append(f"unknown reference {key}")
    for key in sorted(active - ids(design)):
        errors.append(f"no design for {key}")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", type=Path)
    failed = False
    for folder in parser.parse_args().folders:
        for error in validate(folder):
            print(f"{folder}: {error}")
            failed = True
    raise SystemExit(int(failed))
