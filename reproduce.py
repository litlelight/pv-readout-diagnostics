"""Recompute the cross-site PV comparisons and draw the article figures."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def run(script, *args):
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(script), *map(str, args)],
                   cwd=script.parent, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path, help="New directory for all results")
    group.add_argument("--verify-only", action="store_true", help="Check inputs without analysis")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O so that statistical checks are enabled.")
    if args.out and args.out.exists():
        parser.error("Choose a new output directory to preserve previous results.")

    meta = json.loads((ROOT / "PACKAGE.json").read_text(encoding="utf-8"))
    entry = meta["additional_analysis"]
    archive = ROOT / entry["file"]
    if hashlib.sha256(archive.read_bytes()).hexdigest() != entry["sha256"]:
        raise ValueError("Additional analysis archive differs from PACKAGE.json")
    run(ROOT / "restore_materials.py", "--verify-only")

    with ZipFile(archive) as z:
        names = z.namelist()
        if len(set(names)) != len(names) or z.testzip() is not None:
            raise ValueError("Duplicate or unreadable archive member")
        for name in names:
            if name.startswith("/") or ".." in name.split("/") or ":" in name or chr(92) in name:
                raise ValueError(f"Unexpected archive path: {name}")
        lines = z.read("INPUTS.sha256").decode("utf-8").splitlines()
        files = {path: code for code, path in (row.split("  ", 1) for row in lines)}
        if set(files) != set(names) - {"INPUTS.sha256"}:
            raise ValueError("Additional analysis inventory mismatch")
        for name, digest in files.items():
            if hashlib.sha256(z.read(name)).hexdigest() != digest:
                raise ValueError(f"Checksum mismatch for {name}")
        print(f"Verified {len(files)} additional files.", flush=True)
        if args.verify_only:
            return
        target = args.out.resolve()
        target.mkdir(parents=True, exist_ok=False)
        extra = target / "additional"
        z.extractall(extra)

    original = target / "original"
    figures = target / "figures"
    run(ROOT / "run_review.py", "--out", original)
    run(extra / "run_all.py")
    run(extra / "render_readout.py", "--materials", original / "materials", "--out", figures)
    initial = json.loads((original / "REVIEW_VERIFICATION.json").read_text(encoding="utf-8"))
    pdfs = sorted(p.name for p in figures.rglob("*.pdf"))
    if initial["state"] != "passed" or len(pdfs) != 6:
        raise RuntimeError("Incomplete statistics or plots")
    report = {"state": "passed", "verified_additional_files": len(files),
              "analysis_archive_sha256": entry["sha256"], "article_figures": pdfs,
              "model_training": False, "hardware_benchmark_repeated": False}
    (target / "verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified both analyses. Article figures are in {figures}.")


if __name__ == "__main__":
    main()
