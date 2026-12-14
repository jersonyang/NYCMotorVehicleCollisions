"""
collision_data.py
Author: Group 20 (Kayla Holmes, Robert Galletta, Jerson Yang)
Course: CPE 551 - Engineering Programming: Python
Purpose: Define CollisionData and CollisionDataLoader to ingest and clean
         NYC motor vehicle collision CSV files.
"""

import pandas as pd
from pathlib import Path


class CollisionData:
    """
    This class represents an individual NYC motor vehicle collision record

    Stores collision details, location, injuries, fatalities,
    contributing factors, and vehicle information
    """

    def __init__(
        self,
        collision_id,
        borough,
        crash_date,
        crash_time,
        on_street,
        cross_street,
        off_street,
        injured,
        killed,
        latitude=None,
        longitude=None,
        zip_code=None,
        location=None,
        pedestrians_injured=0,
        pedestrians_killed=0,
        cyclists_injured=0,
        cyclists_killed=0,
        motorists_injured=0,
        motorists_killed=0,
        contributing_factors=None,
        vehicle_types=None
    ):

        self.collision_id = collision_id
        self.borough = borough
        self.crash_date = crash_date
        self.crash_time = crash_time

        self.on_street = on_street
        self.cross_street = cross_street
        self.off_street = off_street

        self.injured = injured
        self.killed = killed

        self.latitude = latitude
        self.longitude = longitude
        self.zip_code = zip_code
        self.location = location

        self.pedestrians_injured = pedestrians_injured
        self.pedestrians_killed = pedestrians_killed

        self.cyclists_injured = cyclists_injured
        self.cyclists_killed = cyclists_killed

        self.motorists_injured = motorists_injured
        self.motorists_killed = motorists_killed

        self.contributing_factors = contributing_factors or []
        self.vehicle_types = vehicle_types or []

    def __str__(self):
        """
        Return a readable summary of the collision
        """

        return (
            f"Collision ID: {self.collision_id} | "
            f"Borough: {self.borough} | "
            f"Date: {self.crash_date} | "
            f"Time: {self.crash_time} | "
            f"Intersection: {self.on_street} & "
            f"{self.cross_street} | "
            f"Injured: {self.injured} | "
            f"Killed: {self.killed}"
        )

    def __eq__(self, other):
        """
        Compare collision objects using their unique IDs
        """

        if not isinstance(other, CollisionData):
            return NotImplemented

        return self.collision_id == other.collision_id


class CollisionDataLoader:
    """
    Loads and preprocesses NYC collision data from five borough CSVs

    Uses Pandas to clean, organize, and combine collision records
    """

    BOROUGH_FILES = {
    "Manhattan": "Manhattan_Crashes.csv",
    "Brooklyn": "Brooklyn_Crashes.csv",
    "Queens": "Queens_Crashes.csv",
    "Bronx": "Bronx_Crashes.csv",
    "Staten Island": "Staten_Crashes.csv"
    }

    REQUIRED_COLUMNS = [
        "CRASH DATE",
        "CRASH TIME",
        "BOROUGH",
        "ON STREET NAME",
        "CROSS STREET NAME",
        "NUMBER OF PERSONS INJURED",
        "NUMBER OF PERSONS KILLED",
        "COLLISION_ID"
    ]

    NUMERIC_COLUMNS = [
        "ZIP CODE",
        "LATITUDE",
        "LONGITUDE",
        "NUMBER OF PERSONS INJURED",
        "NUMBER OF PERSONS KILLED",
        "NUMBER OF PEDESTRIANS INJURED",
        "NUMBER OF PEDESTRIANS KILLED",
        "NUMBER OF CYCLIST INJURED",
        "NUMBER OF CYCLIST KILLED",
        "NUMBER OF MOTORIST INJURED",
        "NUMBER OF MOTORIST KILLED"
    ]

    def __init__(self, data_directory="data"):
        self.data_directory = Path(data_directory)
        self.data = pd.DataFrame()

    def load_csv(self, file_path, borough):
        """
        Load and clean one borough's CSV file

        Args:
            file_path: Location of the CSV file
            borough: Borough associated with the file

        Returns:
            Cleaned Pandas DataFrame
        """

        try:
            df = pd.read_csv(
                file_path,
                low_memory=False,
                dtype={"ZIP CODE": "string"}
            )

        except FileNotFoundError:
            print(f"Missing file: {file_path}")
            return pd.DataFrame()

        except pd.errors.EmptyDataError:
            print(f"Empty CSV file: {file_path}")
            return pd.DataFrame()

        except pd.errors.ParserError as error:
            print(f"CSV parsing error in {file_path}: {error}")
            return pd.DataFrame()

        df.columns = df.columns.str.strip()

        missing_columns = [
            col for col in self.REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing_columns:
            print(
                f"Skipping {file_path}. "
                f"Missing columns: {missing_columns}"
            )
            return pd.DataFrame()

        df["BOROUGH"] = df["BOROUGH"].fillna(borough)

        for col in self.NUMERIC_COLUMNS:
            if col in df.columns:
                df[col] = pd.to_numeric(
                    df[col], errors="coerce"
                )

        count_columns = [
            "NUMBER OF PERSONS INJURED",
            "NUMBER OF PERSONS KILLED",
            "NUMBER OF PEDESTRIANS INJURED",
            "NUMBER OF PEDESTRIANS KILLED",
            "NUMBER OF CYCLIST INJURED",
            "NUMBER OF CYCLIST KILLED",
            "NUMBER OF MOTORIST INJURED",
            "NUMBER OF MOTORIST KILLED"
        ]

        for col in count_columns:
            if col in df.columns:
                df[col] = df[col].fillna(0)

        street_columns = [
            "ON STREET NAME",
            "CROSS STREET NAME",
            "OFF STREET NAME"
        ]

        for col in street_columns:
            if col in df.columns:
                df[col] = (
                    df[col]
                    .astype("string")
                    .str.strip()
                    .str.upper()
                    .replace("", pd.NA)
                )

        df["BOROUGH"] = (
            df["BOROUGH"]
            .astype("string")
            .str.strip()
            .str.title()
        )

        df["CRASH DATE"] = pd.to_datetime(
            df["CRASH DATE"],
            errors="coerce"
        )

        df["CRASH TIME"] = pd.to_datetime(
            df["CRASH TIME"].astype("string"),
            format="%H:%M",
            errors="coerce"
        ).dt.strftime("%H:%M")

        df = df.dropna(
            subset=["COLLISION_ID", "CRASH DATE"]
        )

        valid_counts = pd.Series(True, index=df.index)

        for col in count_columns:
            if col in df.columns:
                valid_counts &= df[col] >= 0

        df = df[valid_counts]

        df["CRASH DATETIME"] = pd.to_datetime(
            df["CRASH DATE"].dt.strftime("%Y-%m-%d")
            + " "
            + df["CRASH TIME"].fillna("00:00"),
            errors="coerce"
        )

        df["CRASH HOUR"] = df["CRASH DATETIME"].dt.hour

        return df

    def load_all_boroughs(self):
        """
        Load all five borough CSV files and combine them

        Returns:
            Combined Pandas DataFrame
        """

        borough_data = []

        for borough, filename in self.BOROUGH_FILES.items():

            file_path = self.data_directory / filename

            df = self.load_csv(file_path, borough)

            if not df.empty:
                borough_data.append(df)

        if not borough_data:
            raise ValueError(
                "No valid collision datasets were loaded."
            )

        self.data = pd.concat(
            borough_data,
            ignore_index=True
        )

        self.data = self.data.drop_duplicates(
            subset=["COLLISION_ID"]
        )

        self.data.reset_index(drop=True, inplace=True)

        return self.data

    def get_collision_objects(self):
        """
        Convert DataFrame records into CollisionData objects

        Returns:
            List of CollisionData objects
        """

        if self.data.empty:
            raise ValueError("Load collision data first.")

        collisions = []

        for _, row in self.data.iterrows():

            contributing_factors = [
                row[col]
                for col in [
                    "CONTRIBUTING FACTOR VEHICLE 1",
                    "CONTRIBUTING FACTOR VEHICLE 2",
                    "CONTRIBUTING FACTOR VEHICLE 3",
                    "CONTRIBUTING FACTOR VEHICLE 4",
                    "CONTRIBUTING FACTOR VEHICLE 5"
                ]
                if col in self.data.columns
                and pd.notna(row[col])
                and str(row[col]).strip()
            ]

            vehicle_types = [
                row[col]
                for col in [
                    "VEHICLE TYPE CODE 1",
                    "VEHICLE TYPE CODE 2",
                    "VEHICLE TYPE CODE 3",
                    "VEHICLE TYPE CODE 4",
                    "VEHICLE TYPE CODE 5"
                ]
                if col in self.data.columns
                and pd.notna(row[col])
                and str(row[col]).strip()
            ]

            collision = CollisionData(
                collision_id=row["COLLISION_ID"],
                borough=row["BOROUGH"],
                crash_date=row["CRASH DATE"],
                crash_time=row["CRASH TIME"],
                on_street=row["ON STREET NAME"],
                cross_street=row["CROSS STREET NAME"],
                off_street=row.get("OFF STREET NAME"),
                injured=row["NUMBER OF PERSONS INJURED"],
                killed=row["NUMBER OF PERSONS KILLED"],
                latitude=row.get("LATITUDE"),
                longitude=row.get("LONGITUDE"),
                zip_code=row.get("ZIP CODE"),
                location=row.get("LOCATION"),
                pedestrians_injured=row.get(
                    "NUMBER OF PEDESTRIANS INJURED", 0
                ),
                pedestrians_killed=row.get(
                    "NUMBER OF PEDESTRIANS KILLED", 0
                ),
                cyclists_injured=row.get(
                    "NUMBER OF CYCLIST INJURED", 0
                ),
                cyclists_killed=row.get(
                    "NUMBER OF CYCLIST KILLED", 0
                ),
                motorists_injured=row.get(
                    "NUMBER OF MOTORIST INJURED", 0
                ),
                motorists_killed=row.get(
                    "NUMBER OF MOTORIST KILLED", 0
                ),
                contributing_factors=contributing_factors,
                vehicle_types=vehicle_types
            )

            collisions.append(collision)

        return collisions


if __name__ == "__main__":

    loader = CollisionDataLoader("data")

    try:
        df = loader.load_all_boroughs()

        print("Data ingestion successful!")
        print(f"Total records: {len(df)}")

        print("\nRecords per borough:")
        print(df["BOROUGH"].value_counts())

        collisions = loader.get_collision_objects()

        print(f"\nCollision objects created: {len(collisions)}")

        if collisions:
            print("\nExample collision:")
            print(collisions[0])

    except ValueError as error:
        print(f"Data loading failed: {error}")
