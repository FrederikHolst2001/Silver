
import requests,re,time
from bs4 import BeautifulSoup

BASE="https://www.dba.dk"

HEADERS={"User-Agent":"Mozilla/5.0"}

WORDS=["sølv","925","sterling","830","835"]

def extract_weight(text):
    m=re.search(r'(\d+(?:[.,]\d+)?)\s?g',text.lower())
    if m:
        return float(m.group(1).replace(",","."))
    return None

def scrape_dba():

    deals=[]

    try:
        r=requests.get("https://www.dba.dk/soeg/?soeg=925 sølv",
                       headers=HEADERS,timeout=15)

        soup=BeautifulSoup(r.text,"lxml")

        for a in soup.find_all("a",href=True):

            title=a.get_text(" ").lower()

            if not any(w in title for w in WORDS):
                continue

            if "/annonce/" not in a["href"]:
                continue

            price=re.search(r'(\d+)\s?kr',title)
            if not price:
                continue

            url=BASE+a["href"]

            ad=requests.get(url,headers=HEADERS,timeout=15)
            ad_soup=BeautifulSoup(ad.text,"lxml")

            text=ad_soup.get_text(" ").lower()
            weight=extract_weight(text)

            if not weight:
                continue

            deals.append({
                "title":title,
                "price":float(price.group(1)),
                "weight":weight,
                "link":url
            })

            time.sleep(1)

            if len(deals)>=10:
                break

    except Exception as e:
        print("DBA error:",e)

    print("DBA deals:",len(deals))
    return deals
