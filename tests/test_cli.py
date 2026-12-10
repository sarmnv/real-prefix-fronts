"""End-to-end tests for the command-line interface."""
import json

import pytest

from prefix_fronts.cli import main
from prefix_fronts.store import read_front


PROFILE = "0,0,1/2,2"


def test_classify_writes_zone_record(tmp_path):
    output = tmp_path / "zones.json"
    assert main(["classify", "--arrivals", PROFILE,
                 "--output", str(output)]) == 0
    data = json.loads(output.read_text())
    assert data["complete"]
    assert sum(data["counts"].values()) == len(data["delays"])


def test_exact_cli_and_plot_roundtrip(tmp_path):
    output = tmp_path / "exact.json"
    assert main(["exact", "--arrivals", PROFILE, "--output", str(output),
                 "--witnesses", "--timeout-s", "60"]) == 0
    front = read_front(output)
    assert front.complete
    assert all(point.mode == "exact" for point in front.points)
    assert all(point.witness is not None for point in front.points)
    pytest.importorskip("matplotlib")
    image = tmp_path / "exact.png"
    assert main(["plot", str(output), "--output", str(image)]) == 0
    assert image.stat().st_size > 0


def test_budget_cli_records_lin_premise(tmp_path):
    output = tmp_path / "budget.json"
    assert main(["budget", "--arrivals", PROFILE, "--output", str(output),
                 "--assume-lin-dp"]) == 0
    front = read_front(output)
    assert front.assumptions["lin_dp_nonuniform_exactness"]


def test_cli_rejects_conflicting_modes(tmp_path):
    with pytest.raises(SystemExit):
        main(["budget", "--arrivals", PROFILE,
              "--output", str(tmp_path / "bad.json"),
              "--assume-lin-dp", "--uncertified"])
