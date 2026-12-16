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
    Parameters:
    collision_id, borough, crash_date, crash_time, on_street, cross_street, off_street, injured, killed, and optional GPS/casualty/factor fields.

    Functionality:
    Store details for a single NYC motor vehicle collision record.

    Output:
    CollisionData: Initialized collision object.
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
        """
        Create a collision record from already-cleaned values.

        Normally called by CollisionDataLoader.get_collision_objects()
        rather than directly, so the values come from one cleaned
        DataFrame row.

        Args:
            collision_id: Unique identifier of the collision (COLLISION_ID).
            borough (str): Borough where the crash happened.
            crash_date (pd.Timestamp): Date of the crash.
            crash_time (str): Time of the crash as "HH:MM", or NaN if unknown.
            on_street (str): Street the crash occurred on (uppercase), or NA.
            cross_street (str): Nearest cross street (uppercase), or NA.
            off_street (str): Off-street address, if any (uppercase), or NA.
            injured (float): Total number of persons injured.
            killed (float): Total number of persons killed.
            latitude (float, optional): Latitude of the crash. Defaults to None.
            longitude (float, optional): Longitude of the crash. Defaults to None.
            zip_code (optional): ZIP code of the crash. Defaults to None.
            location (str, optional): Raw "(lat, lon)" location string.
                Defaults to None.
            pedestrians_injured (float, optional): Pedestrians injured.
                Defaults to 0.
            pedestrians_killed (float, optional): Pedestrians killed.
                Defaults to 0.
            cyclists_injured (float, optional): Cyclists injured. Defaults to 0.
            cyclists_killed (float, optional): Cyclists killed. Defaults to 0.
            motorists_injured (float, optional): Motorists injured.
                Defaults to 0.
            motorists_killed (float, optional): Motorists killed. Defaults to 0.
            contributing_factors (list[str], optional): Contributing factors
                for each involved vehicle. Defaults to an empty list.
            vehicle_types (list[str], optional): Vehicle type codes for each
                involved vehicle. Defaults to an empty list.

        Returns:
            None
        """

        # Identification and timing
        self.collision_id = collision_id
        self.borough = borough
        self.crash_date = crash_date
        self.crash_time = crash_time

        # Street-level location
        self.on_street = on_street
        self.cross_street = cross_street
        self.off_street = off_street

        # Overall casualty totals
        self.injured = injured
        self.killed = killed

        # Geographic location
        self.latitude = latitude
        self.longitude = longitude
        self.zip_code = zip_code
        self.location = location

        # Casualty breakdown by type of road user
        self.pedestrians_injured = pedestrians_injured
        self.pedestrians_killed = pedestrians_killed

        self.cyclists_injured = cyclists_injured
        self.cyclists_killed = cyclists_killed

        self.motorists_injured = motorists_injured
        self.motorists_killed = motorists_killed

        # Use a fresh empty list when None is passed, so instances never
        # share one mutable default list
        self.contributing_factors = contributing_factors or []
        self.vehicle_types = vehicle_types or []

    def __str__(self):
        """
        Return a readable one-line summary of the collision

        Used when the object is printed or passed to str()

        Args:
            None

        Returns:
            str: Summary with the collision ID, borough, date, time,
            intersection, and injured/killed totals
        """
        date_str = (
            self.crash_date.strftime("%Y-%m-%d")
            if hasattr(self.crash_date, "strftime")
            else str(self.crash_date)[:10]
        )

        cross = (
            "CORRIDOR / MID-BLOCK"
            if pd.isna(self.cross_street) or str(self.cross_street).strip() in ("", "<NA>", "None")
            else self.cross_street
        )

        return (
            f"Collision ID: {self.collision_id} | "
            f"Borough: {self.borough} | "
            f"Date: {date_str} | "
            f"Time: {self.crash_time} | "
            f"Intersection: {self.on_street} & {cross} | "
            f"Injured: {self.injured} | "
            f"Killed: {self.killed}"
        )

    def __eq__(self, other):
        """
        Compare two collision objects using their unique IDs

        Two CollisionData objects are equal when they share the same
        collision_id, regardless of their other attributes

        Args:
            other: The object to compare against

        Returns:
            bool: True if other is a CollisionData with the same
            collision_id, otherwise False
            NotImplemented: If other is not a CollisionData, so Python
            can fall back to other comparison logic
        """
        
        if not isinstance(other, CollisionData):
            return NotImplemented

        return self.collision_id == other.collision_id


class CollisionDataLoader:
    """
    Parameters:
    data_directory (str | Path): Folder containing the five borough CSV files.

    Functionality:
    Load, clean, and combine NYC collision CSVs into a DataFrame or CollisionData list.

    Output:
    CollisionDataLoader: Initialized data loader instance.
    """

    # Maps each borough name to its CSV file name inside data_directory
    BOROUGH_FILES = {
        "Manhattan": "Manhattan_Crashes.csv",
        "Brooklyn": "Brooklyn_Crashes.csv",
        "Queens": "Queens_Crashes.csv",
        "Bronx": "Bronx_Crashes.csv",
        "Staten Island": "Staten_Crashes.csv"
    }

    # Columns a CSV must contain; files missing any of these are skipped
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

    # Columns converted to numbers; unparseable values become NaN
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
        """
        Set up a loader pointed at the folder that holds the borough CSVs

        No files are read here; call load_all_boroughs() to load data

        Args:
            data_directory (str or Path, optional): Folder containing the
                files listed in BOROUGH_FILES. Defaults to "data"

        Returns:
            None
        """

        self.data_directory = Path(data_directory)

        # Starts empty; filled by load_all_boroughs()
        self.data = pd.DataFrame()

    def load_csv(self, file_path, borough):
        """
        Parameters:
        file_path (Path | str): Path to the borough CSV file.
        borough (str): Borough name used to fill missing borough entries.

        Called by load_all_boroughs() for each file, but can also be used
        on its own to inspect a single borough. Cleaning steps:
            1. Read the CSV (ZIP CODE kept as text on read)
            2. Strip whitespace from column names and check required columns
            3. Fill missing BOROUGH values with the given borough name
            4. Convert numeric columns; fill missing casualty counts with 0
            5. Strip and uppercase street names; blank names become NA
            6. Parse CRASH DATE to datetime and CRASH TIME to "HH:MM"
            7. Drop rows with no COLLISION_ID or CRASH DATE, and rows with
               negative casualty counts
            8. Add CRASH DATETIME and CRASH HOUR columns

        Args:
            file_path (str or Path): Location of the CSV file
            borough (str): Borough name used to fill missing BOROUGH values

        Returns:
            pd.DataFrame: The cleaned data. An empty DataFrame is returned
            (and a message printed) if the file is missing, empty,
            unparseable, or lacks any of REQUIRED_COLUMNS
        """

        # Read the file, returning an empty DataFrame on any read error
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

        # Remove stray spaces around header names so lookups match
        df.columns = df.columns.str.strip()

        # Make sure every required column is present before cleaning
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

        # Many rows have a blank BOROUGH; the file itself tells us which one
        df["BOROUGH"] = df["BOROUGH"].fillna(borough)

        # Convert numeric columns; invalid entries become NaN
        for col in self.NUMERIC_COLUMNS:
            if col in df.columns:
                df[col] = pd.to_numeric(
                    df[col], errors="coerce"
                )

        # Casualty count columns: a missing count is treated as 0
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

        # Normalize street names: trim, uppercase, empty strings -> NA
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

        # Normalize borough names to title case (e.g. "STATEN ISLAND" ->
        # "Staten Island") so they group consistently across files
        df["BOROUGH"] = (
            df["BOROUGH"]
            .astype("string")
            .str.strip()
            .str.title()
        )

        # Parse dates; invalid dates become NaT
        df["CRASH DATE"] = pd.to_datetime(
            df["CRASH DATE"],
            errors="coerce"
        )

        # Parse times and store them back as "HH:MM" strings;
        # invalid times become NaN
        df["CRASH TIME"] = pd.to_datetime(
            df["CRASH TIME"].astype("string"),
            format="%H:%M",
            errors="coerce"
        ).dt.strftime("%H:%M")

        # A record is unusable without an ID or a date
        df = df.dropna(
            subset=["COLLISION_ID", "CRASH DATE"]
        )

        # Build a mask that keeps only rows where every count is >= 0
        valid_counts = pd.Series(True, index=df.index)

        for col in count_columns:
            if col in df.columns:
                valid_counts &= df[col] >= 0

        df = df[valid_counts]

        # Combine date and time into one timestamp; a missing time
        # defaults to midnight
        df["CRASH DATETIME"] = pd.to_datetime(
            df["CRASH DATE"].dt.strftime("%Y-%m-%d")
            + " "
            + df["CRASH TIME"].fillna("00:00"),
            errors="coerce"
        )

        # Hour of day (0-23), useful for time-of-day analysis
        df["CRASH HOUR"] = df["CRASH DATETIME"].dt.hour

        return df

    def load_all_boroughs(self):
        """
        Load all five borough CSV files and combine them into one dataset.

        This is the main entry point. Call it before
        get_collision_objects(). Each file in BOROUGH_FILES is cleaned
        with load_csv(); files that fail to load are skipped. The results
        are concatenated, duplicate COLLISION_IDs are removed (first
        occurrence kept), and the index is reset. The result is also
        stored in self.data

        Args:
            None

        Returns:
            pd.DataFrame: Combined, de-duplicated collision data for all
            boroughs that loaded successfully

        Raises:
            ValueError: If none of the borough files could be loaded
        """

        borough_data = []

        # Load each borough file, keeping only non-empty results
        for borough, filename in self.BOROUGH_FILES.items():

            file_path = self.data_directory / filename

            df = self.load_csv(file_path, borough)

            if not df.empty:
                borough_data.append(df)

        if not borough_data:
            raise ValueError(
                "No valid collision datasets were loaded."
            )

        # Stack all boroughs into one DataFrame with a fresh index
        self.data = pd.concat(
            borough_data,
            ignore_index=True
        )

        # The same collision can appear in more than one file; keep one copy
        self.data = self.data.drop_duplicates(
            subset=["COLLISION_ID"]
        )

        self.data.reset_index(drop=True, inplace=True)

        return self.data

    def get_collision_objects(self):
        """
        Convert the loaded DataFrame rows into CollisionData objects

        Call after load_all_boroughs(). For each row, the non-empty
        contributing factors and vehicle type codes (vehicles 1-5) are
        gathered into lists, and optional columns fall back to defaults
        when absent

        Args:
            None

        Returns:
            list[CollisionData]: One object per row in self.data, in the
            same order

        Raises:
            ValueError: If no data has been loaded yet
        """

        if self.data.empty:
            raise ValueError("Load collision data first.")

        collisions = []

        for _, row in self.data.iterrows():

            # Gather the non-blank contributing factors for vehicles 1-5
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

            # Gather the non-blank vehicle type codes for vehicles 1-5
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

            # Required fields use row[...]; optional fields use row.get(...)
            # so a missing column falls back to a default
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
    # Quick check when run as a script: load everything, print summary
    # counts, and show one example collision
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