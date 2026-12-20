# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import pandas as pd
from pathlib import Path

BASE = Path(__file__).parent

def main():
    data = [
        [1001, "2026-01-02", "North", "Electronics", "Mouse", 2, 500],
        [1002, "2026-01-03", "South", "Furniture", "Chair", 1, 2500],
        [1003, "2026-01-04", "East", "Electronics", "Keyboard", 3, 1200],
        [1004, "2026-01-05", "West", "Stationery", "Notebook", 10, 80],
        [1005, "2026-01-06", "North", "Furniture", "Desk", 1, 7000],
        [1006, "2026-01-07", "South", "Electronics", "Monitor", 2, 9000],
        [1007, "2026-01-08", "East", "Stationery", "Pen", 20, 20],
        [1008, "2026-01-09", "West", "Electronics", "Mouse", None, 500],
        [1009, "2026-01-10", "North", "Stationery", "Folder", 5, None],
        [1010, "2026-01-11", "South", "Furniture", "Shelf", 2, 3500],
        [1011, "2026-01-12", "East", "Electronics", "Webcam", 4, 1800],
        [1012, "2026-01-13", "West", "Stationery", "Marker", 6, 60],
        [1013, "2026-01-14", "North", "Electronics", "USB Drive", 8, 450],
        [1014, "2026-01-15", "South", "Furniture", "Table", 1, 5500],
        [1015, "2026-01-16", "East", "Stationery", "File", 7, 100],
        [1016, "2026-01-17", "West", "Electronics", "Headset", 2, 1600],
        [1016, "2026-01-17", "West", "Electronics", "Headset", 2, 1600],  # duplicate row
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    df.to_csv(BASE / "sales_input.csv", index=False)
    print("Original rows:", len(df))
    df = df.drop_duplicates()
    # Fill numeric missing values with median and categorical missing values with mode.
    for col in ["Units_Sold", "Unit_Price"]:
        df[col] = df[col].fillna(df[col].median())
    for col in ["Region", "Category", "Product"]:
        df[col] = df[col].fillna(df[col].mode()[0])
    # Series arithmetic and index alignment.
    units = df["Units_Sold"]
    price = df["Unit_Price"]
    df["Total_Sales"] = units.mul(price, fill_value=0)
    print("\\nCleaned data (loc):")
    print(df.loc[:, ["Order_ID", "Region", "Product", "Total_Sales"]].to_string(index=False))
    print("\\nFirst five records (iloc):")
    print(df.iloc[:5].to_string(index=False))
    print("\\nGrouped by Region:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\\nGrouped by Category:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\\nDescriptive statistics:")
    print(df.describe(include="all").to_string())
    df.to_csv(BASE / "sales_cleaned.csv", index=False)
    print("\\nSaved sales_input.csv and sales_cleaned.csv")

if __name__ == "__main__":
    main()
