# =================================================
# BLOCK 1: BIG PICTURE - PYTHON TRONG SCM
# =================================================

# 1. Variable = hộp lưu trữ dữ liệu
order_id = "ORD001"        # str (chuỗi chữ)
weight_kg = 245.5        # float (số thập phân)
delay_days = 5             # int (số nguyên)
is_late = True             # bool (True/False)

print("Order ID:", order_id)
print("Weight (kg):", weight_kg, "kg")
print("Delay (days):", delay_days)
print("Có trễ không?", is_late)

print("\n=== DATA TYPES QUAN TRỌNG TRONG SCM ===")
print("Kiểu của order_id:", type(order_id))
print("Kiểu của weight_kg:", type(weight_kg))
print("Kiểu của delay_days:", type(delay_days))
print("Kiểu của is_late:", type(is_late))

print("\n=== HIỂU is_late ===")
delay_days = 5
is_late = delay_days > 3   # Đây là logic quan trọng

print("delay_days =", delay_days)
print("is_late =", is_late)

# Thử thay đổi
delay_days = 2
is_late = delay_days > 3
print("Nếu delay_days = 2 thì is_late =", is_late)

print("\n=== RÈN DATA TYPES - SCM CONTEXT ===")
cost = 1250        # int -> dùng để tính tổng tiền
weight = 245.5     # float -> cân nặng chính xác
route = "HAN-SGN"  # str -> mã tuyến đường
is_critical = True # bool -> quyết định alert (có vải tuyến hàng quan trọng không?)

print("cost (int):", cost, "-> kiểu:", type(cost))
print("weight (float):", weight, "-> kiểu:", type(weight_kg))
print("route (str):", route, "-> kiểu:", type(route))
print("is_critical (bool):", is_critical, "-> kiểu:", type(is_critical))

# Thử lỗi phổ biến trong SCM (bạn sẽ gặp rất nhiều sau này)
print("\n--- Thử lỗi phổ biến ---")
# cost_str = "1250"    # giả sử data từ CSV đọc ra là string
# total_cost = cost_str + 500  # Bỏ comment này sẽ là lỗi

print("\n=== TÓM TẮT BLOCK 1 - SCM APPLICATIONS ===")
print("Variable + Data Types là nền tảng để:")
print("1. Tính lead time (delivery_date - order_date)")
print("2. Tạo alert inventory (stock < 10)")
print("3. Tính tổng chi phí vận chuyển")

# Ví dụ thực tế nhỏ
stock = 8     # int
unit_cost = 85.5  # float
total_value = stock * unit_cost  # Tính tổng giá trị hàng tồn kho

print(f"Stock = {stock} units x ${unit_cost} = ${total_value}")




print("\n" + "="*60)
print("BLOCK 2: LIST & DICT - SHIPMENT DATA THỰC TẾ")
print("="*60)

# 1. List đơn giản
shipments_list = ["ORD001", "ORD002", "ORD003"]
print("Số shipment:", len(shipments_list))
print("Shipment đầu:", shipments_list[0])

# 2. Dict = 1 shipment chi tiết
shipment1 = {
    'order_id': "ORD001",  # str
    'origin': "HAN",       # str
    'dest': "SGN",         # str
    'delay_days': 5,       # int
    'cost_usd': 1250.75,   # float
    'is_late': True        # bool
}
print("\nMột shipment mẫu:", shipment1)
print("Cost của shipment này:", shipment1['cost_usd'])


print("\n" + "="*60)
print("TẠO NHIỀU SHIPMENT NGẪU NHIÊN - GIỐNG DATA THỰC TẾ")
print("="*60)

import random
from datetime import datetime, timedelta

def generate_random_shipments(n=20):
    """Tạo danh sách shipment ngẫu nhiên - giống data từ TMS/ERP """
    origins = ['HAN', 'SGN', 'HP', 'DN']
    destinations = ['SGN', 'HAN', 'HP', 'CT']
    statuses = ['on_time', 'delayed']
    
    shipments = []        # List chứa nhiều Dict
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
        shipments.append(shipment)       # Thêm Dict vào List
    return shipments

# Sử dụng
shipments = generate_random_shipments(30)

print(f"Đã tạo {len(shipments)} shipment")
print("Shipment đầu tiên:", shipments[0]) 
print("Shipment thứ 15:", shipments[14])  



print("\n" + "="*60)
print("BLOCK 3: CONTROL FLOW + FUNCTION SCM")
print("="*60)

# 1. Control Flow - Alert logic (if-elif-else)
def generate_inventory_alert(inventory, threshold=10):
    """Tạo alert inventory - giống daily report kho"""
    critical = []
    total_value_risk = 0.0
    
    for item in inventory:                  # loop qua từng item
        if item['stock'] < 5:               # critical
            critical.append(item['item_id'])
            total_value_risk += item['stock'] * item['unit_cost']
        elif item['stock'] < threshold:     # warning    
            total_value_risk += item['stock'] * item['unit_cost']  
    return {
        'critical_items': critical,
        'total_value_risk': round(total_value_risk, 2),
        'alert_percentage': round((len(critical) / len(inventory)) * 100, 1)
    }

# Tạo inventory mẫu (dùng List[Dict] từ Block 2)
import random
inventory = [
    {'item_id': f'P{i:03}', 'stock': random.randint(0, 30), 'unit_cost': round(random.uniform(20, 200), 2)} for i in range(50)
]
    
alert = generate_inventory_alert(inventory, threshold=10)


print(f"CRITICAL items: {len(alert['critical_items'])}")
print(f"Total value at risk: ${alert['total_value_risk']:,}")
print(f"Alert percentage: {alert['alert_percentage']}%")

print('\n' + "="*60)
print("BLOCK 3: XÂY FUNCTION INVENTORY ALERT")
print("="*60)

def generate_inventory_alert(inventory, threshold=10):
    """Tạo daily inventory alert report - giống báo cáo kho thực tế"""
    # Khởi tạo biến để lưu kết quả
    critical = []               # list rỗng để chứa các item critical
    total_value_risk = 0.0      # tổng giá trị rủi ro (float)

    # Loop qua từng item trong kho
    for item in inventory:
        if item['stock'] < 5:                    # CRITICAL
            critical.append(item['item_id'])
            total_value_risk += item['stock'] * item['unit_cost']
        elif item['stock'] < threshold:          # WARNING
            total_value_risk += item['stock'] * item['unit_cost']