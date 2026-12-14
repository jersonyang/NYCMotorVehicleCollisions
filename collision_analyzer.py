from collections import Counter
import pandas as pd


class CollisionAnalyzer:
    """
    Analyzes NYC motor vehicle collision data to identify high-risk intersections, peak collision times, and borough comparisons.
    """
    def __init__(self, collisions):
        self.collisions = list(collisions)

    def identify_peak_collision_times(self):
        """
        Return collion frequncies ranked by hour
        """
        hours = Counter(
            int(c.crash_time.split(":")[0])
            for c in self.collisions
            if isinstance(c.crash_time, str)
        )

        return pd.DataFrame(
            hours.most_common(),
            columns=["hour", "collisions"]
        )

    def is_high_risk(intersection_data, collision_threshold = 20, fatality_threshold = 2):
        """
        Determines if an intersection is high risk based on collision and fatality thresholds.
        """
        collisions = intersection_data['collisions']
        fatalities = intersection_data['fatalities']
        return collisions >= collision_threshold or fatalities >= fatality_threshold

    def compare_boroughs(self):
        """
        Compares collision data across different boroughs and returns a summary.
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

        df= pd.DataFrame(
            records,
            columns=["borough", "collisions", "injuries", "fatalities"]
            )

        return df.groupby("borough").sum()

    def filter_by_borough(self, borough):
        """
        Filters the collision data to include only records from the specified borough.
        """
        return list(filter(
            lambda c: c.borough == borough,
            self.collisions
        ))



    """
    Methods left to be implemented:

    def get_high_risk_intersections():

    def filter_by_borough():

    def get_collision_hotspots():
    
    """

    