
import time,threading
from flask import Flask,jsonify,send_from_directory

from backend.db import init_db, save_deal, get_deals
from backend.scraper_dba import scrape_dba
from backend.signal_engine import calculate_profit, profit_score

app=Flask(__name__,static_folder="../frontend")

init_db()

@app.route("/")
def home():
    return send_from_directory("../frontend","index.html")

@app.route("/api/deals")
def api():
    return jsonify(get_deals())

def scanner():
    while True:

        deals=scrape_dba()

        for d in deals:

            d=calculate_profit(d)
            if not d:
                continue

            if d["profit"]<50:
                continue

            d["score"]=profit_score(d)
            save_deal(d)

        time.sleep(60)

threading.Thread(target=scanner,daemon=True).start()
