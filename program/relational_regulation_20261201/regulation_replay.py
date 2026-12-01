"""Replay collective accessibility and closed-system record regulation."""

import json
from pathlib import Path
import platform
import sys

import numpy as np
import scipy

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "relational_establishment_20261201"))

from causal_controls import causal_controls
from resource_controls import resource_controls


def main():
    data = {
        "software": {"python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__},
        "causal_controls": causal_controls(),
        "resource_controls": resource_controls(),
    }
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
