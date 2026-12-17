"""
collision_analyzer.py
Author: Group 20 (Kayla Holmes, Robert Galletta, Jerson Yang)
Course: CPE 551 - Engineering Programming: Python
Purpose: Analyze NYC motor vehicle collision objects to identify peak crash hours, high-risk intersections, and borough-level casualty trends.
"""

from collections import Counter
import pandas as pd


def is_high_risk(intersection_data, collision_threshold=20, fatality_threshold=2):
    """
    Parameters:
    intersection_data (dict): Dictionary containing 'collisions' and 'fatalities' counts.
    collision_threshold (int): Minimum crash count to flag an intersection as high risk.
    fatality_threshold (int): Minimum fatality count to flag an intersection as high risk.

    Functionality:
    Evaluate whether an intersection exceeds the collision or fatality safety threshold.

    Output:
    bool: True if the intersection is high risk, False otherwise.
    """
    collisions = intersection_data.get("collisions", 0)
    fatalities = intersection_data.get("fatalities", 0)
    return collisions >= collision_threshold or fatalities >= fatality_threshold


def identify_peak_collision_times(collisions, top_n=5):
    """
    Parameters:
    collisions (iterable): Collection of CollisionData objects.
    top_n (int): Number of top crash hours to return.

    Functionality:
    Extract valid crash hours from CollisionData records and rank them by frequency.

    Output:
    list[tuple[int, int]]: Ranked list of (hour, collision_count) tuples.
    """
    hours = Counter(
        int(c.crash_time.split(":")[0])
        for c in collisions
        if isinstance(c.crash_time, str) and ":" in c.crash_time
    )
    return hours.most_common(top_n)


class CollisionAnalyzer:
    """
    Parameters:
    collisions (iterable): Collection of CollisionData objects to analyze.

    Functionality:
    Analyzes NYC motor vehicle collision data to identify high-risk intersections, peak collision times, and borough comparisons.

    Output:
    CollisionAnalyzer: Instance storing CollisionData objects for analysis.
    """

    def __init__(self, collisions):
        """
        Parameters:
        collisions (iterable): Collection of CollisionData objects.

        Functionality:
        Store a list copy of CollisionData instances on the analyzer object.

        Output:
        None. Initializes self.collisions.
        """
        self.collisions = list(collisions)

    def identify_peak_collision_times(self):
        """
        Parameters:
        None.

        Functionality:
        Rank all 24 hours of the day by collision frequency using self.collisions.

        Output:
        pd.DataFrame: DataFrame with 'hour' and 'collisions' columns sorted descending.
        """
        ranked = identify_peak_collision_times(self.collisions, top_n=24)
        return pd.DataFrame(ranked, columns=["hour", "collisions"])

    def compare_boroughs(self):
        """
        Parameters:
        None.

        Functionality:
        Aggregate total collisions, injuries, and fatalities for each NYC borough.

        Output:
        pd.DataFrame: Grouped DataFrame indexed by borough with casualty totals.
        """
        records = [
            {
                "borough": c.borough,
                "collisions": 1,
                "injuries": c.injured,
                "fatalities": c.killed
            }
            for c in self.collisions
        ]

        df = pd.DataFrame(
            records,
            columns=["borough", "collisions", "injuries", "fatalities"]
        )

        return df.groupby("borough").sum()

    def filter_by_borough(self, borough):
        """
        Parameters:
        borough (str): Name of the NYC borough to filter by.

        Functionality:
        Filter self.collisions using filter() and a lambda expression for the target borough.

        Output:
        list[CollisionData]: List of CollisionData objects matching the specified borough.
        """
        return list(
            filter(
                lambda c: c.borough == borough,
                self.collisions
            )
        )

    def get_high_risk_intersections(self, collision_threshold=20, fatality_threshold=2):
        """
        Parameters:
        collision_threshold (int): Minimum crash count to classify a location as high risk.
        fatality_threshold (int): Minimum fatality count to classify a location as high risk.

        Functionality:
        Group collisions by normalized intersection or street corridor and filter to high-risk locations.

        Output:
        pd.DataFrame: Sorted DataFrame of high-risk locations and casualty counts.
        """
        intersection_stats = {}

        for c in self.collisions:
            s1 = str(c.on_street).strip().upper() if pd.notna(c.on_street) else ""
            s2 = str(c.cross_street).strip().upper() if pd.notna(c.cross_street) else ""

            if s1 and s2:
                street_a, street_b = sorted([s1, s2])
            elif s1:
                street_a, street_b = s1, "CORRIDOR / MID-BLOCK"
            elif s2:
                street_a, street_b = s2, "CROSS-STREET SEGMENT"
            else:
                continue

            key = (street_a, street_b, str(c.borough))
            if key not in intersection_stats:
                intersection_stats[key] = {
                    "on_street": street_a,
                    "cross_street": street_b,
                    "borough": key[2],
                    "collisions": 0,
                    "injuries": 0,
                    "fatalities": 0
                }
            intersection_stats[key]["collisions"] += 1
            intersection_stats[key]["injuries"] += c.injured
            intersection_stats[key]["fatalities"] += c.killed

        high_risk_rows = [
            stats
            for stats in intersection_stats.values()
            if is_high_risk(stats, collision_threshold, fatality_threshold)
        ]

        if not high_risk_rows:
            return pd.DataFrame(
                columns=["on_street", "cross_street", "borough", "collisions", "injuries", "fatalities"]
            )

        df = pd.DataFrame(high_risk_rows)
        return df.sort_values(
            by=["collisions", "fatalities"],
            ascending=[False, False]
        ).reset_index(drop=True)

    def get_fatal_and_frequent_intersections(self, min_collisions=15):
        """
        Parameters:
        min_collisions (int): Minimum crash count required for the frequent location set.

        Functionality:
        Compute the set intersection of high-frequency street locations and fatal street locations.

        Output:
        set[tuple[str, str, str]]: Set of (on_street, cross_street, borough) tuples appearing in both sets.
        """
        summary = self.get_high_risk_intersections(
            collision_threshold=1,
            fatality_threshold=0
        )

        frequent_set = {
            (row["on_street"], row["cross_street"], row["borough"])
            for _, row in summary.iterrows()
            if row["collisions"] >= min_collisions
        }

        fatal_set = {
            (row["on_street"], row["cross_street"], row["borough"])
            for _, row in summary.iterrows()
            if row["fatalities"] >= 1
        }

        return frequent_set & fatal_set

    def get_collision_hotspots(self, precision=3, top_n=10):
        """
        Parameters:
        precision (int): Decimal places used to cluster latitude and longitude coordinates.
        top_n (int): Number of top geographic crash clusters to return.

        Functionality:
        Cluster collisions with valid GPS coordinates into rounded geographic grid zones to identify crash hotspots.

        Output:
        pd.DataFrame: Ranked DataFrame of hotspot coordinates, borough, collisions, and casualties.
        """
        clusters = {}

        for c in self.collisions:
            if pd.notna(c.latitude) and pd.notna(c.longitude):
                lat = float(c.latitude)
                lon = float(c.longitude)
                if lat != 0.0 and lon != 0.0:
                    zone = (round(lat, precision), round(lon, precision), str(c.borough))
                    if zone not in clusters:
                        clusters[zone] = {
                            "latitude": zone[0],
                            "longitude": zone[1],
                            "borough": zone[2],
                            "collisions": 0,
                            "injuries": 0,
                            "fatalities": 0
                        }
                    clusters[zone]["collisions"] += 1
                    clusters[zone]["injuries"] += c.injured
                    clusters[zone]["fatalities"] += c.killed

        if not clusters:
            return pd.DataFrame(
                columns=["latitude", "longitude", "borough", "collisions", "injuries", "fatalities"]
            )

        df = pd.DataFrame(list(clusters.values()))
        return df.sort_values(
            by=["collisions", "fatalities"],
            ascending=[False, False]
        ).head(top_n).reset_index(drop=True)


if __name__ == "__main__":
    sample = {"collisions": 25, "fatalities": 1}
    print("Sample intersection high risk:", is_high_risk(sample))