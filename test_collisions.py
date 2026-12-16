"""
Module: test_collisions.py
Authors: Group 20 (Kayla Holmes, Robert Galletta, Jerson Yang)
Course: CPE 551 - Engineering Programming: Python

Functionality:
Provide Pytest unit tests validating risk classification, peak hour
ranking, and CollisionData object equality.
"""

import pytest
from collision_data import CollisionData, CollisionDataLoader
from collision_analyzer import is_high_risk, identify_peak_collision_times


def test_is_high_risk():
    """
    Parameters:
    None.

    Functionality:
    Test is_high_risk() with high-collision, fatal, and low-risk intersection dictionaries.

    Output:
    None. Asserts expected boolean return values.
    """
    high_crash = {"collisions": 30, "fatalities": 0}
    fatal_crash = {"collisions": 2, "fatalities": 2}
    low_risk = {"collisions": 5, "fatalities": 0}

    assert is_high_risk(high_crash) is True
    assert is_high_risk(fatal_crash) is True
    assert is_high_risk(low_risk) is False


def test_identify_peak_collision_times():
    """
    Parameters:
    None.

    Functionality:
    Verify identify_peak_collision_times() ranks hours accurately from sample CollisionData records.

    Output:
    None. Asserts expected top crash hours and counts.
    """
    sample_records = [
        CollisionData(1, "Manhattan", "2026-05-01", "17:15", "BROADWAY", "W 34 ST", None, 1, 0),
        CollisionData(2, "Manhattan", "2026-05-01", "17:45", "5 AVE", "W 42 ST", None, 0, 0),
        CollisionData(3, "Brooklyn", "2026-05-02", "17:05", "FLATBUSH AVE", "ATLANTIC AVE", None, 2, 0),
        CollisionData(4, "Queens", "2026-05-02", "08:30", "QUEENS BLVD", "ROOSEVELT AVE", None, 1, 0),
        CollisionData(5, "Bronx", "2026-05-03", "08:45", "GRAND CONCOURSE", "E 161 ST", None, 0, 0),
        CollisionData(6, "Staten Island", "2026-05-03", "02:10", "HYLAN BLVD", "NEW DORP LN", None, 0, 0),
    ]

    peaks = identify_peak_collision_times(sample_records, top_n=2)

    assert peaks[0] == (17, 3)
    assert peaks[1] == (8, 2)


def test_collision_data_equality():
    """
    Parameters:
    None.

    Functionality:
    Verify that CollisionData __eq__ compares records based on collision_id.

    Output:
    None. Asserts equality for matching IDs and inequality for different IDs.
    """
    c1 = CollisionData(1001, "Queens", "2026-06-01", "14:00", "MAIN ST", "ROOSEVELT AVE", None, 0, 0)
    c2 = CollisionData(1001, "Queens", "2026-06-01", "14:00", "MAIN ST", "ROOSEVELT AVE", None, 0, 0)
    c3 = CollisionData(1002, "Queens", "2026-06-01", "15:00", "MAIN ST", "ROOSEVELT AVE", None, 1, 0)

    assert c1 == c2
    assert c1 != c3


def test_get_collision_objects_unloaded():
    """
    Parameters:
    None.

    Functionality:
    Verify get_collision_objects() raises ValueError when called before loading data.

    Output:
    None. Asserts ValueError is raised.
    """
    loader = CollisionDataLoader("data")
    with pytest.raises(ValueError):
        loader.get_collision_objects()


def test_load_all_boroughs_missing_dir():
    """
    Parameters:
    None.

    Functionality:
    Verify load_all_boroughs() raises ValueError when no valid CSV files are found.

    Output:
    None. Asserts ValueError is raised.
    """
    loader = CollisionDataLoader("nonexistent_folder")
    with pytest.raises(ValueError):
        loader.load_all_boroughs()