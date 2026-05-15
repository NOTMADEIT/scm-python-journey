"""Pandas Foundations for SCM"""
"""Day 5 - Pandas Foundations for SCM"""

import pandas as pd
from scm_utils import generate_random_shipments, classify_delay, calculate_lead_time   # ← thêm classify_delay vào đây



print("Pandas version:", pd.__version__)

# Tạo dataset
shipments = generate_random_shipments(200)

# Chuyển thành dataframe
df = pd.DataFrame(shipments)

print(f"DataFrame shape: {df.shape} -> (số dòng, số cột)")
print(f"Các cột: {df.columns.tolist()}")
print("\n5 shipments đầu tiên:")
print(df.head())

print("\nThống kê cơ bản:")
print(df.describe())

print("\n" + "="*60)
print("BLOCK 2: DATA EXPLORATION")
print("="*60)

print("Thông tin DataFrame:")
print(df.info())

print("\nSố lượng shipment theo status:")
print(df['status'].value_counts())

print("\nTỷ lệ late shipment (%):")
print(df['is_late'].value_counts(normalize=True) * 100)

print("\nTrung bình cost theo route (top 5):")
route_cost = df.groupby(['origin', 'dest'])['cost_usd'].mean().sort_values(ascending=False).head(5)
print(route_cost)

print("\n" + "="*60)
print("BLOCK 3: DATA CLEANING")
print("="*60)

# Tạo bản copy để làm sạch
df_clean = df.copy()

# 1. Kiểm tra missing value
print("Missing values:")
print(df_clean.isnull().sum())

# 2. Convert date string sang datetime (rất quan trọng)
df_clean['order_date'] = pd.to_datetime(df_clean['order_date'])
df_clean['delivery_date'] = pd.to_datetime(df_clean['delivery_date'])

# 3. Tính lead time thực tế
df_clean['lead_time'] = (df_clean['delivery_date'] - df_clean['order_date']).dt.days

# 4. Xử lý duplicate (nếu có)
df_clean = df_clean.drop_duplicates(subset=['order_id'])

print(f"Sau cleaning: {df_clean.shape}")
print("\nLead time statistics:")
print(df_clean['lead_time'].describe())

print("\nSample sau cleaning:")
print(df_clean[['order_id', 'origin', 'dest', 'lead_time', 'cost_usd']].head())

print("\n" + "="*60)
print("BLOCK 4: ADVANCED MANIPULATION")
print("="*60)

# Tính lead_time trước khi groupby
df['lead_time'] = (pd.to_datetime(df['delivery_date']) - pd.to_datetime(df['order_date'])).dt.days

# 1. GroupBy - Cost & Lead Time theo Route
route_analysis = df.groupby(['origin', 'dest']).agg({
    'cost_usd': ['mean', 'sum', 'count'],
    'lead_time': ['mean', 'max', 'min'],
    'is_late': 'mean'
}).round(2)

print("Cost & Lead Time theo Route (top 10):")
print(route_analysis.head(10))

# 2. Pivot Table - Số shipment theo Delay Level & Origin
pivot_delay = pd.pivot_table(df, 
                             values='order_id', 
                             index='origin', 
                             columns=df['delay_days'].apply(classify_delay), 
                             aggfunc='count',
                             fill_value=0)

print("\nPivot Table - Số shipment theo Delay Level & Origin:")
print(pivot_delay)

# 3. Merge example
carrier_info = pd.DataFrame({
    'origin': ['HAN', 'SGN', 'HP', 'DN'],
    'carrier_rate': [0.045, 0.052, 0.048, 0.055]
})

df_merged = df.merge(carrier_info, on='origin', how='left')
print("\nMerge với carrier rate - Sample:")
print(df_merged[['order_id', 'origin', 'carrier_rate', 'cost_usd']].head())

print("\n" + "="*70)
print("BLOCK 5: MINI PROJECT - SHIPMENT ANALYSIS REPORT")
print("="*70)

# Tạo DataFrame sạch
df = pd.DataFrame(shipments)
df['order_date'] = pd.to_datetime(df['order_date'])
df['delivery_date'] = pd.to_datetime(df['delivery_date'])
df['lead_time'] = (df['delivery_date'] - df['order_date']).dt.days

# Báo cáo tổng hợp
report = {
    'total_shipments': len(df),
    'total_cost_usd': df['cost_usd'].sum().round(2),
    'avg_lead_time': df['lead_time'].mean().round(2),
    'late_rate': (df['is_late'].mean() * 100).round(1),
    'p99_lead_time': df['lead_time'].quantile(0.99).round(2),   # Aerospace Lens
    'critical_delay_rate': (df['delay_days'] > 7).mean() * 100
}

print("=== SHIPMENT ANALYSIS SUMMARY ===")
for key, value in report.items():
    print(f"{key.replace('_', ' ').title():25}: {value}")

# Top 5 vấn đề
print("\nTop 5 Most Expensive Routes:")
print(df.groupby(['origin', 'dest'])['cost_usd'].sum().sort_values(ascending=False).head(5))

print("\nDelay Level Distribution:")
print(df['delay_days'].apply(classify_delay).value_counts())

# Export report
report_df = pd.DataFrame({
    'Metric': list(report.keys()),
    'Value': list(report.values())
})
report_df.to_csv('shipment_analysis_summary.csv', index=False)
print("\n✅ Đã export shipment_analysis_summary.csv")


