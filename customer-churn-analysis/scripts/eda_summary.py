"""
Stage 2: Exploratory Data Analysis Script
Customer Churn Analysis Project
"""

import pandas as pd
import numpy as np

def run_eda(filepath):
    df = pd.read_excel(filepath)
    print("=" * 60)
    print("   EXPLORATORY DATA ANALYSIS REPORT")
    print("=" * 60)

    churn_rate = df['ChurnFlag'].mean() * 100
    print(f"\n📊 DATASET OVERVIEW")
    print(f"   Total Customers : {len(df):,}")
    print(f"   Churned          : {df['ChurnFlag'].sum():,}  ({churn_rate:.1f}%)")
    print(f"   Retained         : {(df['ChurnFlag']==0).sum():,}  ({100-churn_rate:.1f}%)")

    print(f"\n📈 NUMERICAL SUMMARY")
    for col in ['Tenure_Months', 'MonthlyCharges', 'TotalCharges']:
        d = df[col]
        print(f"   {col:<20} mean={d.mean():.2f}  median={d.median():.2f}  std={d.std():.2f}")

    print(f"\n🔍 CHURN BY CONTRACT TYPE")
    ct = df.groupby('Contract')['ChurnFlag'].agg(['count','sum'])
    ct['rate'] = ct['sum']/ct['count']
    for idx, r in ct.iterrows():
        print(f"   {idx:<22} {r['sum']:>4}/{r['count']:>4}  ({r['rate']*100:.1f}%)")

    print(f"\n🔍 CHURN BY INTERNET SERVICE")
    it = df.groupby('InternetService')['ChurnFlag'].agg(['count','sum'])
    it['rate'] = it['sum']/it['count']
    for idx, r in it.iterrows():
        print(f"   {idx:<22} {r['sum']:>4}/{r['count']:>4}  ({r['rate']*100:.1f}%)")

    print(f"\n⚠️  KEY RISK INDICATORS")
    avg_rate = df['ChurnFlag'].mean()
    checks = [
        ('Month-to-month contract', df[df['Contract']=='Month-to-month']['ChurnFlag'].mean()),
        ('Tenure < 12 months',      df[df['Tenure_Months']<12]['ChurnFlag'].mean()),
        ('Fiber optic internet',    df[df['InternetService']=='Fiber optic']['ChurnFlag'].mean()),
        ('Monthly charges > $70',   df[df['MonthlyCharges']>70]['ChurnFlag'].mean()),
        ('No tech support',         df[df['TechSupport']=='No']['ChurnFlag'].mean()),
    ]
    for label, rate in sorted(checks, key=lambda x: -x[1]):
        diff = rate - avg_rate
        flag = "🔴" if diff > 0.2 else ("🟠" if diff > 0.1 else "🟡")
        print(f"   {flag} {label:<32} {rate*100:.1f}%  (+{diff*100:.1f}% vs avg)")

    print("\n" + "="*60)

if __name__ == "__main__":
    run_eda("../data/cleaned/customer_churn_cleaned.xlsx")
