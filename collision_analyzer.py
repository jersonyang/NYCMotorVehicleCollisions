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
        Return collision frequencies ranked by hour.

        Invalid or missing collision times are excluded.
        """
        hours = Counter({hour: 0 for hour in range(24)})

        for collision in self.collisions:
            try:
                time = pd.to_datetime(
                    collision.crash_time,
                    format="%H:%M",
                    errors="coerce"
                )

                if pd.notna(time):
                    hours[time.hour] += 1

            except (ValueError, TypeError):
                continue

        return pd.DataFrame(
            hours.most_common(),
            columns=["hour", "collisions"]
        )
    
    @staticmethod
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
            lambda c: str(c.borough).strip().casefold() 
            == borough.strip().casefold(),
            self.collisions
        ))

    def get_collision_hotspots(self, precision=3):
        """
        Group collisions by rounded latitude and longitude to identify hotspots.

        Parameters:
        precision (int): The number of decimal places to round the latitude and longitude.

        Returns:
        pd.DataFrame: Collision statistics by location.
        """
        hotspots = {}

        for collision in self.collisions:
            lat = collision.latitude
            lon = collision.longitude

            #exlude records with missing or invalid coordinates
            if pd.isna(lat) or pd.isna(lon):
                continue

            #exclude locations outside of NYC bounding box
            if not(40.4 <= lat <= 41.0 and -74.3 <= lon <= -73.6):
                continue

            location = (
                collision.borough,
                round(lat, precision),
                round(lon, precision)
            )

            if location not in hotspots:
                hotspots[location] = {
                    "borough": collision.borough,
                    "latitude": location[1],
                    "longitude": location[2],
                    "collisions": 0,
                    "injuries": 0,
                    "fatalities": 0
                }

            hotspots[location]["collisions"] += 1
            hotspots[location]["injuries"] += collision.injured
            hotspots[location]["fatalities"] += collision.killed

        columns = ["borough", "latitude", "longitude", "collisions", "injuries", "fatalities"]

        df = pd.DataFrame(
            hotspots.values(),
            columns=columns
        )

        return df.sort_values(
            by=["collisions"],
            ascending=False
        ).reset_index(drop=True)

    def get_high_risk_intersections(self, collision_threshold=20, 
                                    fatality_threshold=2,
                                    precision=3):
        """
        Identify geographic hotspots that meet high-risk criteria
        """
        hotspots = self.get_collision_hotspots(precision=precision)

        hotspots["high_risk"] = [
            self.is_high_risk(row, 
                              collision_threshold, 
                              fatality_threshold)
            for _, row in hotspots.iterrows()
        ]

        high_risk = hotspots[hotspots["high_risk"]]

        return high_risk.sort_values(
            by=["collisions", "fatalities","injuries"],
            ascending=False
        ).reset_index(drop=True)
    