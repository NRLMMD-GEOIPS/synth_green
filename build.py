#!/bin/env python

# # # This source code is subject to the license referenced at
# # # https://github.com/NRLMMD-GEOIPS.

"""Build dependencies."""

from subprocess import run
from os.path import dirname
from pathlib import Path


def run_untar(setup_kwargs):
    """Build dependencies."""
    retval = run(["tar", "-xzvf", Path(dirname(__file__), "dat.tgz")])
    if retval.returncode != 0:
        exit(retval.returncode)
    return setup_kwargs


def run_make(setup_kwargs):
    """Build dependencies."""
    retval = run(["make", "-C", dirname(__file__)])
    if retval.returncode != 0:
        exit(retval.returncode)
    return setup_kwargs


if __name__ == "__main__":
    run_make({})
    run_untar({})
