"""EU upgrade for ground-station-eu (fork of ArduPilot/MissionPlanner, GPL-3.0).

Pre-flight checks on a mission file: leg lengths, total time at cruise speed,
and a warning when a waypoint sits outside the planned survey box.

GPL-3.0: this fork stays open. Run: python3 verify.py
"""
import math
import unittest

EARTH_NM = 3440.065


def leg_nm(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_NM * math.asin(math.sqrt(a))


def mission_nm(points):
    """points is a list of (lat, lon). Returns total track length in NM."""
    return sum(leg_nm(*points[i], *points[i + 1]) for i in range(len(points) - 1))


def mission_min(points, cruise_kt):
    if cruise_kt <= 0:
        raise ValueError("cruise speed must be positive")
    return mission_nm(points) / cruise_kt * 60.0


def outside_box(points, lat_min, lat_max, lon_min, lon_max):
    return [
        i for i, (lat, lon) in enumerate(points)
        if not (lat_min <= lat <= lat_max and lon_min <= lon <= lon_max)
    ]


class TestVerify(unittest.TestCase):
    def test_leg_one_minute_lat(self):
        self.assertAlmostEqual(leg_nm(25.0, 55.0, 25.0 + 1 / 60, 55.0), 1.0, places=2)

    def test_mission_total(self):
        pts = [(25.0, 55.0), (25.1, 55.0), (25.1, 55.1)]
        total = mission_nm(pts)
        self.assertAlmostEqual(total, 11.44, delta=0.1)
        self.assertAlmostEqual(mission_min(pts, 60), total, delta=0.1)

    def test_mission_min_guards_speed(self):
        with self.assertRaises(ValueError):
            mission_min([(25.0, 55.0), (25.1, 55.0)], 0)

    def test_outside_box(self):
        pts = [(25.0, 55.0), (26.0, 55.0), (25.05, 55.05)]
        self.assertEqual(outside_box(pts, 24.9, 25.2, 54.9, 55.2), [1])


if __name__ == "__main__":
    demo = [(25.0, 55.0), (25.05, 55.0), (25.05, 55.05)]
    print("track:", round(mission_nm(demo), 2), "NM; at 60 kt:",
          round(mission_min(demo, 60), 1), "min")
    unittest.main(verbosity=2)
