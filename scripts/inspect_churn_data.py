import pandas as pd

DATASET_PATH = "data/raw/ibm/telco_customer_churn.csv"


def main() -> None:
    df = pd.read_csv(DATASET_PATH)

    print("\n========== DATASET OVERVIEW ==========")
    print(f"Shape: {df.shape}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n========== FIRST 5 RECORDS ==========")
    print(df.head())

    print("\n========== COLUMN DATA TYPES ==========")
    print(df.dtypes)

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== DUPLICATE RECORDS ==========")
    print(df.duplicated().sum())

    print("\n========== CHURN DISTRIBUTION ==========")
    if "Churn" in df.columns:
        print(df["Churn"].value_counts(dropna=False))
        print("\nChurn Percentage:")
        print(df["Churn"].value_counts(normalize=True) * 100)




    print("\n========== TOTAL CHARGES INVESTIGATION ==========")

    blank_total_charges = df["TotalCharges"].str.strip().eq("").sum()

    print(f"Blank TotalCharges: {blank_total_charges}")

    print("\nCustomers with zero tenure:")
    print((df["tenure"] == 0).sum())

    print("\nRecords with blank TotalCharges:")
    print(
        df.loc[
            df["TotalCharges"].str.strip().eq(""),
            ["customerID", "tenure", "MonthlyCharges", "TotalCharges", "Churn"],
        ]
    )

if __name__ == "__main__":
    main()