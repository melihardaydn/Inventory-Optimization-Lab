import math

def eoq(demand, order_cost, holding_cost):
    if min(demand, order_cost, holding_cost) <= 0:
        raise ValueError("Inputs must be positive")
    return math.sqrt(2*demand*order_cost/holding_cost)

def reorder_point(daily_demand, lead_time, safety_stock=0):
    if min(daily_demand, lead_time, safety_stock) < 0:
        raise ValueError("Inputs must be nonnegative")
    return daily_demand*lead_time+safety_stock

if __name__ == '__main__':
    print({'EOQ': eoq(10000, 50, 2), 'ROP': reorder_point(30,5,20)})
