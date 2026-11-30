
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
    print(collision_df["borough"].value_counts())

    # Step 2: Create CollisionData objects.
    collision_objects = loader.get_collision_objects()

    print(
        f"\nCreated {len(collision_objects)} "
        "CollisionData objects."
    )

    # # Step 3: Initialize analyzer.
    # analyzer = CollisionAnalyzer(collision_df)

    # # Step 4: Analyze high-risk intersections.
    # print("\nTOP HIGH-RISK INTERSECTIONS")
    # print("=" * 50)

    # high_risk = analyzer.get_high_risk_intersections()

    # print(high_risk.head(10).to_string(index=False))

    # # Step 5: Identify peak collision times.
    # print("\nPEAK COLLISION HOURS")
    # print("=" * 50)

    # peak_times = analyzer.identify_peak_collision_times()

    # print(peak_times.to_string(index=False))

    # # Step 6: Compare boroughs.
    # print("\nBOROUGH COMPARISON")
    # print("=" * 50)

    # borough_summary = analyzer.compare_boroughs()

    # print(borough_summary.to_string(index=False))

    # # Step 7: Save results.
    # high_risk.to_csv(
    #     "high_risk_intersections.csv",
    #     index=False
    # )

    # peak_times.to_csv(
    #     "peak_collision_times.csv",
    #     index=False
    # )

    # borough_summary.to_csv(
    #     "borough_comparison.csv",
    #     index=False
    # )

    # print("\nAnalysis complete. Results exported to CSV files.")


if __name__ == "__main__":
    main()
