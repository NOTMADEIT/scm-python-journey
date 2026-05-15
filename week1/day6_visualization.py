"""Day 6 - Visualization & Stochastic Thinking for SCM"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scm_utils import generate_random_shipments

print("✅ Matplotlib & Seaborn imported successfully")

# Tạo data
shipments = generate_random_shipments(500)
df = pd.DataFrame(shipments)
df['lead_time'] = (pd.to_datetime(df['delivery_date']) - pd.to_datetime(df['order_date'])).dt.days

print(f"Data ready: {df.shape[0]} shipments")
print(f"P99.9 Lead Time: {df['lead_time'].quantile(0.999):.2f} days")

print("\n" + "="*70)
print("BLOCK 2: VISUALIZATION - LEAD TIME DISTRIBUTION (Aerospace Lens)")
print("="*70)

plt.figure(figsize=(12, 7))

# Histogram + KDE
sns.histplot(data=df, x='lead_time', bins=25, kde=True, color='skyblue', alpha=0.7)

# Vẽ P99.9 line
p999 = df['lead_time'].quantile(0.999)
plt.axvline(p999, color='red', linestyle='--', linewidth=2.5, label=f'P99.9 Lead Time = {p999:.2f} days')

# Vẽ P95 line (tham khảo)
p95 = df['lead_time'].quantile(0.95)
plt.axvline(p95, color='orange', linestyle='--', linewidth=2, label=f'P95 = {p95:.2f} days')

plt.title('Lead Time Distribution with P99.9 Threshold\n(Zero-Defect & Antifragility View)', fontsize=14, pad=20)
plt.xlabel('Lead Time (days)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)

# Save
plt.savefig('lead_time_p999_distribution.png', dpi=300, bbox_inches='tight')
print("✅ Đã lưu biểu đồ: lead_time_p999_distribution.png")

plt.show()

print("\n" + "="*70)
print("BLOCK 3: ADVANCED VISUALIZATION")
print("="*70)

# 1. Boxplot - Lead Time theo Route
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x='origin', y='lead_time', hue='dest')
plt.title('Lead Time Distribution by Origin & Destination (Boxplot)')
plt.ylabel('Lead Time (days)')
plt.grid(True, alpha=0.3)
plt.savefig('boxplot_lead_time_by_route.png', dpi=200, bbox_inches='tight')
plt.show()

# 2. Heatmap - Correlation
plt.figure(figsize=(8, 6))
corr = df[['cost_usd', 'lead_time', 'weight_kg', 'delay_days']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')
plt.savefig('correlation_heatmap.png', dpi=200, bbox_inches='tight')
plt.show()

# 3. Scatter Plot - Cost vs Lead Time (P99.9 highlight)
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='lead_time', y='cost_usd', alpha=0.7)
plt.axvline(df['lead_time'].quantile(0.999), color='red', linestyle='--', label='P99.9 Lead Time')
plt.title('Cost vs Lead Time (with P99.9 Threshold)')
plt.xlabel('Lead Time (days)')
plt.ylabel('Cost (USD)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('scatter_cost_vs_leadtime.png', dpi=200, bbox_inches='tight')
plt.show()


print("\n" + "="*70)
print("BLOCK 4: DASHBOARD-STYLE VISUALIZATION + AEROSPACE INTERPRETATION")
print("="*70)

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Shipment Analysis Dashboard - Aerospace Lens (P99.9 & Antifragility)', fontsize=16)

# 1. Histogram + P99.9
sns.histplot(data=df, x='lead_time', bins=25, kde=True, ax=axes[0,0], color='skyblue')
p999 = df['lead_time'].quantile(0.999)
axes[0,0].axvline(p999, color='red', linestyle='--', linewidth=2)
axes[0,0].set_title('Lead Time Distribution (P99.9 Highlight)')

# 2. Boxplot
sns.boxplot(data=df, x='origin', y='lead_time', ax=axes[0,1])
axes[0,1].set_title('Lead Time by Origin')

# 3. Scatter Cost vs Lead Time
sns.scatterplot(data=df, x='lead_time', y='cost_usd', ax=axes[1,0], alpha=0.7)
axes[1,0].axvline(p999, color='red', linestyle='--')
axes[1,0].set_title('Cost vs Lead Time')

# 4. Correlation Heatmap
corr = df[['cost_usd', 'lead_time', 'weight_kg', 'delay_days']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0, ax=axes[1,1])
axes[1,1].set_title('Correlation Heatmap')

plt.tight_layout()
plt.savefig('shipment_dashboard_aerospace.png', dpi=300, bbox_inches='tight')
print("✅ Đã lưu Dashboard: shipment_dashboard_aerospace.png")

plt.show()