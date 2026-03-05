"""
Stage 1: Data Cleaning Script
Customer Churn Analysis Project
"""

import pandas as pd
import numpy as np

def clean_data(input_path, output_path):
    print("=" * 55)
    print("  CUSTOMER CHURN DATA CLEANING REPORT")
    print("=" * 55)

    df = pd.read_excel(input_path)
    print(f"\n📥 Loaded: {df.shape[0]} rows × {df.shape[1]} columns")

    issues = []

    # 1. Duplicates
    dup_count = df.duplicated(subset='CustomerID').sum()
    df = df.drop_duplicates(subset='CustomerID', keep='first')
    issues.append(('Duplicate Customer IDs removed', dup_count))
    print(f"  ✔ Duplicates removed: {dup_count}")

    # 2. Missing MonthlyCharges
    df['MonthlyCharges'] = pd.to_numeric(df['MonthlyCharges'], errors='coerce')
    missing = df['MonthlyCharges'].isna().sum()
    median_charge = df['MonthlyCharges'].median()
    df['MonthlyCharges'] = df['MonthlyCharges'].fillna(median_charge)
    issues.append((f'MonthlyCharges nulls filled (median={median_charge:.2f})', missing))
    print(f"  ✔ Missing MonthlyCharges filled: {missing}")

    # 3. Gender capitalisation
    inconsistent_gender = (df['Gender'] != df['Gender'].str.capitalize()).sum()
    df['Gender'] = df['Gender'].str.capitalize()
    issues.append(('Gender values standardised', inconsistent_gender))
    print(f"  ✔ Gender case fixed: {inconsistent_gender}")

    # 4. Negative tenure
    neg_tenure = (df['Tenure_Months'] < 0).sum()
    df['Tenure_Months'] = df['Tenure_Months'].abs()
    issues.append(('Negative tenure values corrected', neg_tenure))
    print(f"  ✔ Negative tenure fixed: {neg_tenure}")

    # 5. Derived columns
    df['ChurnFlag'] = (df['Churn'] == 'Yes').astype(int)
    df['TenureGroup'] = pd.cut(df['Tenure_Months'],
        bins=[0,12,24,48,72], labels=['0-12 mo','13-24 mo','25-48 mo','49-72 mo'])
    df['ChargeGroup'] = pd.cut(df['MonthlyCharges'],
        bins=[0,40,70,100,200], labels=['Low(<$40)','Mid($40-70)','High($70-100)','Premium(>$100)'])
    print("  ✔ Derived columns added: ChurnFlag, TenureGroup, ChargeGroup")

    # Save
    df.to_excel(output_path, index=False)
    print(f"\n📤 Cleaned data saved: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"   → {output_path}")

    print("\n📋 CLEANING SUMMARY:")
    print(f"{'Issue':<45} {'Fixed':>6}")
    print("-" * 53)
    for issue, count in issues:
        print(f"  {issue:<43} {count:>6}")
    print(f"\n  Total issues resolved: {sum(c for _,c in issues)}")
    print("=" * 55)
    return df

if __name__ == "__main__":
    df_clean = clean_data(
        "../data/raw/customer_churn_raw.xlsx",
        "../data/cleaned/customer_churn_cleaned.xlsx"
    )
