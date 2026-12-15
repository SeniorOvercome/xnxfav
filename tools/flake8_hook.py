#!/usr/bin/env python3
# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import sys

from flake8.main import git

if __name__ == "__main__":
    sys.exit(
        git.hook(
            strict=True,
            lazy=git.config_for("lazy"),
        )
    )
