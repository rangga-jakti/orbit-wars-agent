"""Unit tests for the pure math helpers in agent.py.

agent.py imports Planet and Fleet from kaggle_environments at module
level, so CI installs that package before running these.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agent import fleet_speed, hits_sun, safe_angle, ttime


def test_fleet_speed_endpoints():
    assert fleet_speed(0) == 1.0
    assert fleet_speed(1) == 1.0
    assert fleet_speed(1000) == 6.0


def test_fleet_speed_grows_with_fleet_size():
    speeds = [fleet_speed(n) for n in (1, 10, 100, 500, 1000)]
    assert speeds == sorted(speeds)
    assert all(1.0 <= s <= 6.0 for s in speeds)


def test_ttime_is_at_least_one_turn():
    assert ttime(0, 0, 0, 0, 10) == 1
    assert ttime(0, 0, 30, 40, 1) == 50


def test_ttime_shrinks_for_bigger_fleets():
    assert ttime(0, 0, 60, 0, 1000) < ttime(0, 0, 60, 0, 1)


def test_hits_sun_detects_path_through_the_sun():
    # Sun sits at (50, 50) with radius 10.
    assert hits_sun(10, 50, 90, 50) is True
    assert hits_sun(10, 10, 90, 10) is False
    assert hits_sun(10, 50, 30, 50) is False


def test_safe_angle_avoids_the_sun():
    angle = safe_angle(10, 50, 90, 50)
    assert angle is not None
    assert not hits_sun(10, 50, 10 + math.cos(angle) * 200, 50 + math.sin(angle) * 200)


def test_safe_angle_keeps_clear_paths_direct():
    assert safe_angle(10, 10, 90, 10) == math.atan2(0, 80)
