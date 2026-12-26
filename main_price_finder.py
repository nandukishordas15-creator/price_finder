import streamlit as st
from dotenv import load_dotenv
from google import genai
from PIL import Image
import requests
import os
load_dotenv()
client=genai.Client()
photo=st.file_uploader("Upload a picture",type=['jpg','jpeg','png'])


if photo:
    st.image(photo)
    
    if st.button("identify"):
        processed_photo=Image.open(photo)
        response=client.models.generate_content(
            model="gemini-3.1-flash-lite",
            contents=[processed_photo, "Whats the product brand and model? Reply with the name only."],
        )
        st.write(response.text)
        product_name=response.text.strip()
        params = {
        "engine": "google_shopping",
        "q": product_name,
        "gl": "in",    
        "api_key": os.getenv("SERPAPI_KEY"),
        }

        data=requests.get("https://serpapi.com/search.json", params=params).json()

        if "error" in data:
            st.warning(data["error"])
            st.stop()
        #for item in data.get("shopping_result",[])[:5]:
         #    print(item.get("source"), item.get("price"), item.get("product_link"))
        results=data.get("shopping_results",[])
        if results==[]:
            st.write("no result")
        else:
            items=[]
            for i in results:
                title=i.get("title","").lower()
                if "extracted_price" in i and "cover" not in title:
                    items.append(i)
            if items:
                cheap=min(items,key=lambda r:r["extracted_price"])
                st.write("cheapest price is",cheap["source"], cheap["price"])
                st.title(cheap["title"])
                rows=[]
                for i in items:
                    rows.append({
                        "site":i.get("source"),
                        "price":i.get("price"),
                        "title":i.get("title"),
                        "link":i.get("product_link"),
                    })
                st.dataframe(rows)
            else:
                st.warning("no items found")

