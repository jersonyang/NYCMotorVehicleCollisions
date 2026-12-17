
# main.py

from collision_data import CollisionDataLoader
# from collision_analyzer import CollisionAnalyzer


def main():
    """
    Execute the NYC Motor Vehicle Collision analysis.

    Loads five borough datasets and performs core analysis.
    """

    print("NYC MOTOR VEHICLE COLLISION ANALYSIS")
    print("=" * 50)

    # Step 1: Load and preprocess datasets.
    loader = CollisionDataLoader(data_directory="data")

    try:
        collision_df = loader.load_all_boroughs()

    except (ValueError, OSError) as error:
        print(f"Data loading failed: {error}")
        return

    print("\nDATA INGESTION COMPLETE")
    print(f"Total collision records: {len(collision_df)}")

    print("\nRecords per borough:")
    print(collision_df["BOROUGH"].value_counts())

    # Step 2: Create CollisionData objects.
    collision_objects = loader.get_collision_objects()

    print(
        f"\nCreated {len(collision_objects)} "
        "CollisionData objects."
    )


if __name__ == "__main__":
    main()
