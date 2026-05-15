print("\n" + "="*60)
print("DAY 2: CONTROL FLOW MASTERY + LIST COMPREHENSION")
print("="*60)

# Dùng lại shipments từ Block 2 (copy hàm generate_random_shipments vào đây hoặc import sau)
import random
from datetime import datetime, timedelta

def generate_random_shipments(n=20):
    """Tạo danh sách shipment ngẫu nhiên - giống data từ TMS/ERP"""
    origins = ['HAN', 'SGN', 'HP', 'DN']
    destinations = ['SGN', 'HAN', 'HP', "CT"]
    statuses = ['on_time', 'delayed']
    
    shipments = []
    for i in range(n):
        order_date = datetime(2026, 5, random.randint(1, 25))
        delay = random.randint(-3, 12)
        delivery_date = order_date + timedelta(days=3 + delay)
        
        shipment = {
            'order_id': f'ORD{i+1:03d}',
            'origin': random.choice(origins),
            'dest': random.choice(destinations),
            'order_date': order_date.strftime('%Y-%m-%d'),
            'delivery_date': delivery_date.strftime('%Y-%m-%d'),
            'weight_kg': round(random.uniform(50, 1200), 1),
            'cost_usd': round(random.uniform(300, 3500), 2),    
            'status': random.choice(statuses),
            'delay_days': delay,
            'is_late': delay > 3
            }
        shipments.append(shipment)
    return shipments

shipments = generate_random_shipments(50)
    
print("\n=== FILTER DELAYED SHIPEMNT ====")

# List comprehension filter delayed
delayed_shipments = [shipment for shipment in shipments if shipment ['is_late']]

print(f"Tổng shipment: {len(shipments)}")
print(f"Delayed shipment: {len(delayed_shipments)}")
print(f"Tỷ lệ delayed: {len(delayed_shipments)/len(shipments)*100:.1f}%")

print("\n" + "="*60)
print("BLOCK 3: ADVANCED CONTROL FLOW + COMPREHENSION")
print("="*60)

# Phân loại delay level
def classify_delay(delay_days):
    if delay_days <= 0:
        return "Early"
    elif delay_days <= 3:
        return "Minor"
    elif delay_days <= 7:
        return "Serious"
    else:
        return "Critical"

# List comprehension + classify
classified = [
    {
        'order_id': s['order_id'],
        'delay_days': s['delay_days'],
        'level': classify_delay(s['delay_days']),
        'cost': s['cost_usd']
    }
    for s in shipments
]

# Aggrerate nhanh
from collections import Counter
level_count = Counter(item['level'] for item in classified)

print("Phân loại delay:")
for level, count in level_count.items():
    print(f"{level}: {count} shipments")
    
print("\n" + "="*40)
print("AGGREGATE COST THEO DELAY LEVEL")
print("="*40)

# Aggregate cost theo level
cost_by_level = {}
for item in classified:
    level = item['level']
    cost = item['cost']
    
    if level not in cost_by_level:
        cost_by_level[level] = 0.0
    cost_by_level[level] += cost

# In báo cáo
for level, total_cost in sorted(cost_by_level.items(), key=lambda x: x[1], reverse=True):
    print(f"{level:8}: ${total_cost:,.2f}")








