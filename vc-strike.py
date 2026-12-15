#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VC-Strike launcher equivalent to python -m vcstrike; starts the GUI when invoked without arguments.

Use only for authorized penetration testing, vulnerability validation, and defensive research.
"""
import os
import sys

try:
    from vcstrike.cli import main
except ImportError:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from vcstrike.cli import main

if __name__ == "__main__":
    sys.exit(main())
