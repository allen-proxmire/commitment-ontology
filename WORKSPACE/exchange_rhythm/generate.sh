#!/bin/sh
set -eu
for f in ../supply_information/extend.py ../refill_clock/instrument.py ../refill_action/build.py ../refill_action/ring.py ../first_offer/route.py ../first_offer/group.py ../first_offer/network.py ../opening_window/extend.py ../opening_window/combine.py build.py
do python3 "$f" "$1"; done
