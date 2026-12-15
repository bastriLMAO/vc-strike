#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GUI-only VC-Strike launcher for packaging as a windowed executable without a console."""
import sys

from vcstrike.gui import run_gui

if __name__ == "__main__":
    sys.exit(run_gui())
