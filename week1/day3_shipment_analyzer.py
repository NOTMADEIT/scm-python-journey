"""Day 3 - Shipment Analyzer sử dụng Module"""

from scm_utils import generate_random_shipments, classify_delay, calculate_lead_time
print("=== DAY 3: IMPORT MODULE scm_uitils === ")

# Gọi hàm từ module
shipments = generate_random_shipments(40)

print(f"Đã tạo {len(shipments)} shipment từ module scm_utils")

# Test classify_delay
sample = shipments[0]
print(f"Shipment {sample['order_id']}: Delay {sample['delay_days']} ngày -> Level: {classify_delay(sample['delay_days'])}")

# Test nhanh 5 shipment
print("\n5 shipment mẫu:")
for s in shipments[:5]:
    print(f"{s['order_id']:8} | Delay: {s['delay_days']:2} ngày -> Level: {classify_delay(s['delay_days'])}")

print("\n" + "="*50)
print("BLOCK 3: ERROR HANDLING + NEW FUNCTION")
print("="*50)

# Test calculate_lead_time
sample = shipments[0]
lead = calculate_lead_time(sample['order_date'], sample['delivery_date'])
print(f"Shipment {sample['order_id']}: Lead time = {lead} ngày")

# Test case lỗi (date sai format)
print("Test lỗi format:", calculate_lead_time("2026-05-01", "invalid-date"))
      




