import os
import requests
from dotenv import load_dotenv


load_dotenv()

params = {
    "engine": "google_shopping",
    "q": "IQOO Z11 lite",
    "gl": "in",    # search in India
    "api_key": os.getenv("SERPAPI_KEY"),
}

data = requests.get("https://serpapi.com/search.json", params=params).json()

if "error" in data:
    print(data["error"])
    raise SystemExit

for item in data.get("shopping_results", [])[:5]:
    print(item.get("source"), item.get("price"), item.get("product_link"))
#data.get("shopping_results", []) takes the list of results, or an empty list if there are none.
#[:5] keeps only the first five.
#The loop prints each one's shop, price and link.



results=data.get("shopping_results", [])

if results==[]:
    print("no result")
else:
    items=[]
    for i in results:
        if "extracted_price" in i:
            items.append(i)
    if items:
        cheap=min(items, key=lambda r: r["extracted_price"])
        print(cheap["source"], cheap["extracted_price"],"rs")
    else:
        print("no result")