#!/bin/sh
set -eu
(cd ../three_way && python3 extend.py "$1")
python3 build.py "$1"
python3 edit.py "$1"
