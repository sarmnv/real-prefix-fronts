"""Paths and external-tool configuration for the paper post-route flow."""
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
PAPER_ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("POSTROUTE_OUT", PAPER_ROOT / "postroute" / "out"))
DB = Path(os.environ.get("PREFIX_FRONTS_DB", REPO_ROOT / "db"))


def external_roots() -> tuple[Path, Path]:
    """Return the external prefixgen and OpenROAD-flow-scripts roots."""
    prefixgen = os.environ.get("PREFIXGEN_ROOT")
    openroad = os.environ.get("OPENROAD_ROOT")
    missing = []
    if not prefixgen:
        missing.append("PREFIXGEN_ROOT")
    if not openroad:
        missing.append("OPENROAD_ROOT")
    if missing:
        raise RuntimeError(
            "Post-route evaluation requires external tools. Set "
            + " and ".join(missing)
            + " to the corresponding repository paths; see "
              "experiments/paper/README.md."
        )
    return Path(prefixgen), Path(openroad)
