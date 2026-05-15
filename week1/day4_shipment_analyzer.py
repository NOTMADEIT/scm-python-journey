"""Day 4 - Shipment Analyzer - Mini Project""" 
# import từ Module đã tạo ở Day 3
from scm_utils import generate_random_shipments, classify_delay, calculate_lead_time

# Tạo dataset thực hành (100 shipment)
shipments = generate_random_shipments(100)

print(f"Đã load {len(shipments)} shipment cho Day 4")
print(f"Sample shipment đầu tiên: {shipments[0]['order_id']} | Delay {shipments[0]['delay_days']} ngày")

print("\n" + "="*60)
print("BLOCK 2: LIST COMPREHENSION DRILL")
print("="*60)

# Drill 1: Delayed shipments
delayed = [s for s in shipments if s['is_late']]
 
# Drill 2: High cost shipments
high_cost = [s for s in shipments if s['cost_usd'] > 2000]

# Drill 3: Specific route HAN -> SGN
han_sgn = [s for s in shipments if s['origin'] == 'HAN' and s['dest'] == 'SGN']

# Drill 4: Crititcal delay (delay > 7 ngày)
critical_delay = [s for s in shipments if s['delay_days'] > 7]

print(f"Delayed shipments         : {len(delayed)}")
print(f"High cost (> 2000 USD)    : {len(high_cost)}")
print(f"HAN -> SGN routes         : {len(han_sgn)}")
print(f"Critical delay (> 7 ngày) : {len(critical_delay)}")

print("\n" + "="*60)
print("BLOCK 3: DICT COMPREHENSION + AGGRERATE")
print("="*60)

# 1. Cost by route (Dict Comprehension)
cost_by_route = {}
for s in shipments:
    route = f"{s['origin']} -> {s['dest']}"
    if route not in cost_by_route:
        cost_by_route[route] = 0.0
    cost_by_route[route] += s['cost_usd']

# 2. Dict Comprehension version (ngắn hơn)
cost_by_route_comp = {
    f"{s['origin']} -> {s['dest']}": s['cost_usd']
    for s in shipments
}

# 3. Aggrerate delay level + cost
from collections import defaultdict
stats_by_level = defaultdict(lambda: {'count':0, 'total_cost': 0.0})

for s in shipments:
    level = classify_delay(s['delay_days'])
    stats_by_level[level]['count'] += 1
    stats_by_level[level]['total_cost'] += s['cost_usd']

print("Cost by route (top 5):")
for route, cost in sorted(cost_by_route.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"  {route:12} : ${cost:,.2f}")
    
print("\nStats by Delay Level:")
for level in ['Critial', 'Serious', 'Minor', 'Early']:
    if level in stats_by_level:
        data = stats_by_level[level]
        print(f"  {level:8} : {data['count']:3} shipments | ${data['total_cost']:,.2f}")
        
print("\n" + "="*60)
print("BLOCK 4 XÂY HÀM ANALYZE_SHIPMENTS")
print("="*60)

def analyze_shipments(shipments):
    """Hàm phân tích shipment hoàn chỉnh - Production style"""
    if not shipments:
        return {"error":"No shipment provided"}
    
    total_shipments = len(shipments)
    total_cost = sum(s['cost_usd'] for s in shipments)

    # Filter
    delayed = [s for s in shipments if s['is_late']]
    late_rate = len(delayed) / total_shipments * 100
    
    # Aggrerate by delay level
    from collections import defaultdict
    stats_by_level = defaultdict(lambda: {'count':0, 'total_cost':0.0})
    for s in shipments:
        level = classify_delay(s['delay_days'])
        stats_by_level[level]['count'] += 1
        stats_by_level[level]['total_cost'] += s['cost_usd']
        
    # Top 5 expensive routes
    cost_by_route = {}
    for s in shipments:
        route = f"{s['origin']} -> {s['dest']}"
        cost_by_route[route] = cost_by_route.get(route, 0) + s['cost_usd']
    
    top_5_routes = sorted(cost_by_route.items(), key=lambda x: x[1], reverse=True)[:5]
    
    return {
    'total_shipments': total_shipments,
    'total_cost_usd': round(total_cost, 2),       
    'late_rate_percent': round(late_rate, 1),      
    'stats_by_level': dict(stats_by_level),
    'top_5_expensive_routes': top_5_routes,
    'summary': f"{total_shipments} shipments | ${total_cost:,.2f} | {late_rate:.1f}% late"
}

# Gọi hàm
report = analyze_shipments(shipments)

print(f"Tổng shipment            :{report['total_shipments']}")
print(f"Tổng cost                :${report['total_cost_usd']:,.2f}")
print(f"Tỷ lệ late               :{report['late_rate_percent']}%")
print(f"Top 5 expensive routes) :{report['top_5_expensive_routes']}")

print("\n" + "="*60)
print("BLOCK 5: EXPORT REPORT (JSON + TXT)")
print("="*60)

import json
from datetime import datetime

def export_shipment_report(report: dict, filename: str = "shipment_report"):
    """Export báo cáo ra 2 định dạng: JSON + TXT"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    
    # 1. Export JSON (dùng cho machine/system khác)
    json_path = f"{filename}_{timestamp}.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    
    # 2. Export TXT (dễ đọc cho con người)
    txt_path = f"{filename}_{timestamp}.txt"
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write("=== SHIPMENT ANALYSIS REPORT ===\n\n")
        f.write(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        f.write(f"Tổng shipment     : {report['total_shipments']}\n")
        f.write(f"Tổng chi phí      : ${report['total_cost_usd']:,.2f}\n")
        f.write(f"Tỷ lệ late        : {report['late_rate_percent']}%\n\n")
        
        f.write("--- Top 5 Expensive Routes ---\n")
        for route, cost in report['top_5_expensive_routes']:
            f.write(f"  {route:15} : ${cost:,.2f}\n")
    
    print(f"✅ Đã export báo cáo:")
    print(f"   • {json_path}")
    print(f"   • {txt_path}")


# Gọi hàm export
report = analyze_shipments(shipments)
export_shipment_report(report)


print("\n" + "="*60)
print("=== SHIPMENT ANALYZER - MINI PROJECT")
print("="*60)

"""Day 4 - Shipment Analyzer - Mini Project"""

from scm_utils import generate_random_shipments, classify_delay, calculate_lead_time
from collections import defaultdict
import json
from datetime import datetime

def analyze_shipments(shipments: list) -> dict:
    """Phân tích shipment hoàn chỉnh và trả về báo cáo."""
    if not shipments:
        return {"error": "No shipments provided", "total_shipments": 0}
    
    total_shipments = len(shipments)
    total_cost = sum(s['cost_usd'] for s in shipments)
    delayed = [s for s in shipments if s['is_late']]
    late_rate = len(delayed) / total_shipments * 100 if total_shipments > 0 else 0
    
    # Stats by delay level
    stats_by_level = defaultdict(lambda: {'count': 0, 'total_cost': 0.0})
    for s in shipments:
        level = classify_delay(s['delay_days'])
        stats_by_level[level]['count'] += 1
        stats_by_level[level]['total_cost'] += s['cost_usd']
        
    # Top 5 expensive routes
    cost_by_route = {}
    for s in shipments:
        route = f"{s['origin']} -> {s['dest']}"
        cost_by_route[route] = cost_by_route.get(route, 0) + s['cost_usd']
        
    top_5_routes = sorted(cost_by_route.items(), key=lambda x: x[1], reverse=True)[:5]
    
    return {
        'total_shipments': total_shipments,
        'total_cost_usd': round(total_cost, 2),
        'late_rate_percent': round(late_rate, 1),
        'stats_by_level': dict(stats_by_level),
        'top_5_expensive_routes': top_5_routes,
        'summary': f"{total_shipments} shipments | ${total_cost:,.2f} | {late_rate:,.1f}% late"
    }

def export_shipment_report(report: dict, filename: str = "shipment_report"):
    """Export báo cáo ra JSON + TXT"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    
    # JSON 
    json_path = f"{filename}_{timestamp}.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
        
    # TXT
    txt_path = f"{filename}_{timestamp}.txt"
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write("=== SHIPMENT ANALYSIS REPORT ===\n\n")
        f.write(f"Generated at: {datetime.now().strftime('%y-%m-%d %H-%M')}\n\n")
        f.write(f"Tổng shipment     : {report['total_shipments']}\n")
        f.write(f"Tổng chi phí      : ${report['total_cost_usd']:,.2f}\n")
        f.write(f"Tỷ lệ rate        : {report['late_rate_percent']}%\n\n")
        f.write("--- Top 5 Expensive Routes ---\n")
        for route, cost in report ['top_5_expensive_routes']:
            f.write(f"  {route:15} : $${cost:,.2f}\n")
            
    print(f"✅ Export thành công:")
    print(f"   • {json_path}")
    print(f"   • {txt_path}")
    
    # ==================== MAIN ====================
    
if __name__ == "__main__":
    shipments = generate_random_shipments(100)
    report = analyze_shipments(shipments)
    export_shipment_report(report)
        
