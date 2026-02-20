
import re

CATEGORY_WEIGHTS={
"ring":(5,12),
"kæde":(20,60),
"bestik":(40,120),
"armbånd":(15,40),
"vedhæng":(5,20)
}

def guess_weight(text):
    text=text.lower()
    real=re.search(r'(\d+(?:[.,]\d+)?)\s?g',text)
    if real:
        return float(real.group(1).replace(",",".")),1.0
    for cat,(lo,hi) in CATEGORY_WEIGHTS.items():
        if cat in text:
            return (lo+hi)/2,0.65
    return None,0.0
