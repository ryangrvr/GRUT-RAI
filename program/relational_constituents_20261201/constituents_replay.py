"""Replay spin constituent, recovery, contact and fixed-rate protection tests."""

import json
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "relational_establishment_20261201"))

from fixed_protection import fixed_protection
from historical_recovery import historical_recovery
from spin_algebra import partition_observability
from virtual_contacts import virtual_contacts


def main():
    parent = json.loads((ROOT / "relational_renewal_20261201" / "RESULTS.json").read_text())
    data = {"software": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
            "constituent_partitions": partition_observability(), "historical_recovery": historical_recovery(parent),
            "virtual_contacts": virtual_contacts(), "fixed_rate_protection": fixed_protection()}
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
