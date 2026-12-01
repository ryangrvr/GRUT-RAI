"""Replay finite renewal and the U1 operational-autonomy controls."""

import json
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "relational_establishment_20261201"))

from interaction_algebra import algebra_controls, protection_ledger
from internal_travel import internal_travel
from two_packet import renewal


def main():
    parent = json.loads((ROOT / "relational_regulation_20261201" / "RESULTS.json").read_text())
    data = {"software": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
            "protection": protection_ledger(parent), "renewal": renewal(), "autonomy": internal_travel(),
            "algebra": algebra_controls()}
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
