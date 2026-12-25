from telecom_ai.data.network_preprocessing import (
    load_network_data,
)


def main() -> None:
    df = load_network_data()

    print("\n========== NETWORK DATA ==========")
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    print("\n========== REGIONS ==========")
    print(df["region"].unique())

    print("\n========== TOWERS ==========")
    print(f"Unique towers: {df['tower_id'].nunique()}")

    print("\n========== DATA TYPES ==========")
    print(df.dtypes)

    print("\n========== SAMPLE RECORDS ==========")
    print(df.head())


if __name__ == "__main__":
    main()