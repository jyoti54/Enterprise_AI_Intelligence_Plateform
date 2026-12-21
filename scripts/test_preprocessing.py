
from telecom_ai.data.preprocessing import load_and_clean_data


def main() -> None:
    df = load_and_clean_data()

    print("\n========== CLEANED DATASET ==========")
    print(f"Shape: {df.shape}")
    print(f"TotalCharges dtype: {df['TotalCharges'].dtype}")
    print(f"Missing TotalCharges: {df['TotalCharges'].isna().sum()}")
    print(f"Zero-tenure customers: {(df['tenure'] == 0).sum()}")
    print(f"Zero-tenure TotalCharges: {df.loc[df['tenure'] == 0, 'TotalCharges'].tolist()}")

    print("\n========== DATA VALIDATION ==========")
    print(f"Total records preserved: {len(df) == 7043}")
    print(f"TotalCharges is numeric: {df['TotalCharges'].dtype.kind in 'fi'}")


if __name__ == "__main__":
    main()
