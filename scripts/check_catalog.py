"""Check the archive catalog and verify its public declarations with Lean."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
IDENT = r"[A-Za-z][A-Za-z0-9_']*"


def matches(pattern, value):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def read_catalog(root):
    data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("problems"), list):
        raise ValueError("catalog.json must contain a problems array")
    if not (root / "ProofArchive.lean").is_file():
        raise ValueError("missing library root ProofArchive.lean")

    files = sorted((root / "ProofArchive").rglob("*.lean"))
    modules = set()
    for file in files:
        parts = file.relative_to(root).with_suffix("").parts
        if not all(matches(IDENT, part) for part in parts):
            raise ValueError(f"use a Lean module identifier in {file.relative_to(root)}")
        modules.add(".".join(parts))

    ids = set()
    statements = set()
    fields = {"id", "namespace", "status", "statement", "theorem", "source"}
    for index, row in enumerate(data["problems"]):
        if not isinstance(row, dict) or not fields.issubset(row):
            raise ValueError(f"problems[{index}] requires {', '.join(sorted(fields))}")
        slug, ns = row["id"], row["namespace"]
        if not matches(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in ids:
            raise ValueError(f"invalid or repeated id at problems[{index}]")
        ids.add(slug)
        if not matches(rf"ProofArchive(?:\.{IDENT})+", ns):
            raise ValueError(f"{slug}: invalid problem namespace")
        statement = f"{ns}.Statement"
        if row["statement"] != statement or statement in statements or statement not in modules:
            raise ValueError(f"{slug}: expected a unique catalog entry and module for {statement}")
        statements.add(statement)

        source = urlsplit(row["source"]) if isinstance(row["source"], str) else None
        if not source or source.scheme not in ("https", "http") or not source.hostname:
            raise ValueError(f"{slug}: expected an original problem source URL")
        if row["status"] == "statement":
            if row["theorem"] is not None:
                raise ValueError(f"{slug}: a statement-only entry must set theorem to null")
        elif row["status"] == "proved":
            if not matches(rf"{re.escape(ns)}\.{IDENT}", row["theorem"]) or f"{ns}.Proof" not in modules:
                raise ValueError(f"{slug}: proved entries need a theorem name and {ns}.Proof")
        else:
            raise ValueError(f"{slug}: expected status 'statement' or 'proved'")

    unlisted = sorted(m for m in modules if m.endswith(".Statement") and m not in statements)
    if unlisted:
        raise ValueError(f"unregistered Statement modules: {', '.join(unlisted)}")
    return data["problems"], sorted(modules)


# Check the elaborated constants. Comparing their stored types directly also
# rejects extra implicit arguments and a proof of a weaker, related proposition.
AUDIT = """import Lean
import ProofArchive

open Lean Elab Command

private def auditDecl (decl modName : Name) (goal : Option Name) : CommandElabM Unit := do
  let env ← getEnv
  let some info := env.find? decl | throwError "missing declaration {decl}"
  unless env.getModuleIdxFor? decl == env.getModuleIdx? modName do
    throwError "{decl} must be declared in {modName}"
  match goal with
  | none =>
    let .defnInfo d := info | throwError "{decl} must be a definition"
    unless d.type == mkSort .zero && d.levelParams.isEmpty do
      throwError "{decl} must have type Prop with no parameters"
  | some target =>
    let .thmInfo t := info | throwError "{decl} must be a theorem"
    unless t.type == mkConst target && t.levelParams.isEmpty do
      throwError "{decl} must have exactly the declared type {target}"
  let axioms ← collectAxioms decl
  logInfo m!"{decl} uses axioms {axioms.toList}"
  for ax in axioms do
    unless [`propext, `Classical.choice, `Quot.sound].contains ax do
      throwError "{decl} depends on disallowed axiom {ax}"
"""


def audit_source(problems, modules):
    commands = [AUDIT]
    for module in modules:
        commands.append(
            f"run_cmd do\n  unless (← getEnv).allImportedModuleNames.contains `{module} do\n"
            f'    throwError "ProofArchive does not import {module}"'
        )
    for row in problems:
        statement = row["statement"]
        commands.append(f"run_cmd auditDecl `{statement} `{statement} none")
        if row["status"] == "proved":
            commands.append(
                f"run_cmd auditDecl `{row['theorem']} `{row['namespace']}.Proof (some `{statement})"
            )
    return "\n\n".join(commands) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-only", action="store_true", help="check the catalog and files without running Lean")
    args = parser.parse_args()
    try:
        problems, modules = read_catalog(ROOT)
        if args.structure_only:
            print(f"Structure OK: {len(problems)} catalog entries, {len(modules)} library modules. Lean was not run.")
            return 0
        subprocess.run(["lake", "build", "ProofArchive"], cwd=ROOT, check=True)
        subprocess.run(
            ["lake", "env", "lean", "--stdin"], cwd=ROOT, check=True,
            input=audit_source(problems, modules).encode("utf-8"),
        )
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Catalog check failed: {error}", file=sys.stderr)
        return 1
    proved = sum(row["status"] == "proved" for row in problems)
    print(f"Verified {len(problems)} statement interfaces and {proved} registered proofs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
