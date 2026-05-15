"""SCM Utilities - Module chứa các hàm dùng chung cho Supply Chain"""

import random
from datetime import datetime, timedelta

def generate_random_shipments(n=50):
    """Tạo danh sách shipment ngẫu nhiên cho practice"""
    origins = ['HAN', 'SGN', 'HP', 'DN']
    destinations = ['SGN', 'HAN', 'HP', 'CT']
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

def classify_delay(delay_days):
    """Phân loại mức độ delay theo business rule"""
    if delay_days <= 0:
        return 'Early'
    elif delay_days <= 3:
        return 'Minor'
    elif delay_days <= 7:
        return 'Serious'
    else:
        return 'Critical'


def calculate_lead_time(order_date: str, delivery_date:str) -> int:
    """Tính lead time (số ngày) từ order đến delivery"""
    try: 
        o = datetime.strptime(order_date, '%Y-%m-%d')
        d = datetime.strptime(delivery_date, '%Y-%m-%d')
        return (d - o).days
    except ValueError:
        # Trường hợp date format sai hoặc missing
        return -999     # error code rõ ràng
    except Exception as e:
        print(f"Error tính lead time: {e}")
        return -999
    











