# ground-station-eu

EU rebrand of [ArduPilot/MissionPlanner](https://github.com/ArduPilot/MissionPlanner),
forked 2026-12-23.

## Licence

Mission Planner is GNU GPL v3.0. This fork stays open and public. `COPYING.txt`
is kept unchanged and the copyright of the Mission Planner contributors stays
with them. The EU additions below are released under the same GPL-3.0.

## What this fork adds

`eu/verify.py` holds checks on a mission file before upload: leg length in
nautical miles, total track and time at cruise speed, and a list of waypoints
that fall outside the planned survey box.

```bash
python3 eu/verify.py
```

Result on 2026-12-23: 4 tests, all pass.

## Upstream

All credit for the ground station goes to the Mission Planner contributors.
