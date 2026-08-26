import csv
import math
import re
import subprocess
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_required_files_exist():
    required = [
        "README.md",
        "DATA_NOTICE.md",
        "CITATION.cff",
        "LICENSE",
        "requirements.txt",
        "paper15_submission_source/main.tex",
        "paper15_submission_source/refs.bib",
        "scripts/reproduce.py",
        "scripts/build_arxiv_source.py",
        "scripts/tc_flavor_v1_1_reference.py",
        "scripts/tc_flavor_neighbor_ablation.py",
        "data/derived/tc_flavor_v1_1/prediction_table.csv",
        "data/derived/tc_flavor_v1_1/neighbor_ablation.csv",
        "docs/input_package/TC-FLAVOR-v1.1-technical-note.md",
    ]
    for rel in required:
        assert (ROOT / rel).exists(), rel


def test_reference_script_outputs_locked_values():
    out = subprocess.check_output(
        [sys.executable, "scripts/tc_flavor_v1_1_reference.py"],
        cwd=ROOT,
        text=True,
    )
    match = re.search(r"Mass-splitting ratio: ([0-9.eE+-]+)", out)
    assert match is not None
    assert math.isclose(float(match.group(1)), 0.030709223580835526, rel_tol=1e-13)
    assert "'sin2_theta13': 0.022662945958049827" in out
    assert "'Koide_Q': 0.6666666666666665" in out


def test_prediction_table_contains_frozen_markers():
    rows = list(csv.DictReader((ROOT / "data/derived/tc_flavor_v1_1/prediction_table.csv").open()))
    by_quantity = {row["quantity"]: row for row in rows}
    assert by_quantity["neutrino_generator"]["prediction"] == "-3S+8A"
    assert by_quantity["dm21_dm31_ratio"]["prediction"] == "0.030709"
    assert by_quantity["minimal_mass_spectrum_meV"]["prediction"] == "m1=0;m2=8.8;m3=50"
    assert by_quantity["minimal_mass_spectrum_meV"]["status"] == "calibrated_minimal"
    assert by_quantity["propagation_epsilon_minus1"]["status"] == "toy_candidate"


def test_neighbor_ablation_contains_stress_test_rows():
    path = ROOT / "data/derived/tc_flavor_v1_1/neighbor_ablation.csv"
    if not path.exists():
        subprocess.check_call([sys.executable, "scripts/tc_flavor_neighbor_ablation.py"], cwd=ROOT)
    rows = list(csv.DictReader(path.open()))
    by_branch = {row["branch"]: row for row in rows}
    assert by_branch["3:8"]["verdict"] == "survives"
    assert by_branch["3:7"]["verdict"] == "fails dm2+theta13"
    assert by_branch["3:9"]["verdict"] == "fails dm2+theta13"
    assert by_branch["6:16"]["verdict"] == "screen-compatible but nonminimal"


def test_claim_boundaries_are_explicit():
    text = (ROOT / "README.md").read_text() + "\n" + (ROOT / "paper15_submission_source/main.tex").read_text()
    forbidden = [
        "we prove Tau Core",
        "Tau Core is validated",
        "Standard Model is replaced",
        "we claim empirical confirmation",
        "empirically confirmed",
    ]
    for phrase in forbidden:
        assert phrase not in text
    required = [
        "does not claim empirical validation",
        "does not replace the Standard Model",
        "toy-level",
    ]
    for phrase in required:
        assert phrase in text


def test_manuscript_includes_explanatory_figures():
    text = (ROOT / "paper15_submission_source/main.tex").read_text()
    required_captions = [
        "Paper 15 derivation architecture",
        "The \\(3:8\\) neutrino lock as a closure-density balance",
        "PMNS readout-misalignment structure",
        "Falsification and severity map",
        "Visual compatibility screen for the three mixing-angle observables",
        "Placement of TC-FLAVOR inside the broader Tau Core architecture",
    ]
    for caption in required_captions:
        assert caption in text
    assert "\\usepackage{tikz}" in text
    assert text.count("\\begin{tikzpicture}") >= 6


def test_arxiv_zip_excludes_pdf_after_build():
    zip_path = ROOT / "arxiv_submission_source.zip"
    if not zip_path.exists():
        subprocess.check_call([sys.executable, "scripts/build_arxiv_source.py"], cwd=ROOT)
    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        main_tex = zf.read("main.tex").decode()
    assert "main.tex" in names
    assert "refs.bib" in names
    assert "main.pdf" not in names
    assert "\\begin{tikzpicture}" in main_tex
