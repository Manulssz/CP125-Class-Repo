# Lab 01 Exercise 1: Road Trip Budgeter
def is_budget_sufficient(one_way_km, budget):
    fuel=(one_way_km*2)/10
    total_cost=fuel*2
    if total_cost<=budget:
        return True
    else:
        return False
