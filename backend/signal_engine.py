
from backend.silver_price import get_silver_price
from backend.weight_ai import guess_weight

def calculate_profit(deal):

    weight,conf=guess_weight(deal["title"])

    if not weight:
        return None

    melt=weight*get_silver_price()
    profit=melt-deal["price"]

    if profit<=0:
        return None

    deal["profit"]=round(profit,2)
    deal["confidence"]=conf
    return deal

def profit_score(deal):

    score=min(deal["profit"]/5,70)
    score+=deal.get("confidence",0)*30

    return int(min(score,100))
