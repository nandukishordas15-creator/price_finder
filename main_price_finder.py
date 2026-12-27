import streamlit as st
from dotenv import load_dotenv
from google import genai
from PIL import Image
import requests
import os
import json

def ai_filter(query, items):
    titles="\n".join(f"{n}. {i.get('title','')}"for n,i in enumerate(items))
    prompt = f"""A shopper searched for: {query}
Return the numbers of the titles that are selling that exact item.
Leave out accessories, related items and different models.
{titles}"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json", "response_schema": list[int]},
    )
    numbers=json.loads(response.text)
    return [items[n] for n in numbers if 0 <= n < len(items)]


def search(x):

    with st.spinner("Searching for products..."):
        params = {
                        "engine": "google_shopping",
                        "q": x,
                        "gl": "in",    
                        "api_key": os.getenv("SERPAPI_KEY"),
                        }
        data=requests.get("https://serpapi.com/search.json", params=params).json()
    
    if "error" in data:
        st.warning(data["error"])
        st.stop()
        
    results=data.get("shopping_results",[])

    if results==[]:
        st.write("no result")

    else:
        items=[]

        for i in results:
            
            if ("extracted_price" in i) :        
                    items.append(i)
        filtered=[]
        if items:
              #st.write(items)
              filtered=ai_filter(x,items)

        if filtered:

                cheap=min(filtered,key=lambda r:r["extracted_price"])
                st.write("cheapest price is",cheap["source"], cheap["price"])
                st.title(cheap["title"])
                filtered=sorted(filtered, key=lambda r:r["extracted_price"])
                rows=[]
                for i in filtered:
                    rows.append({
                                "site":i.get("source"),
                                "price":i.get("price"),
                                "title":i.get("title"),
                                "link":i.get("product_link"),
                            })
                st.dataframe(rows)

        else:
                st.warning("no items found")



load_dotenv()
client=genai.Client()
photo=st.file_uploader("Upload a picture",type=['jpg','jpeg','png'])
camera=None
if st.checkbox("Use camera"):
     camera=st.camera_input("Take a photo of the product")
st.subheader("OR")
manual_name=st.text_input("Type the product name.").strip()
photo=camera or photo

if photo:
    st.image(photo)
try:   
    if st.button("Search"):

        if manual_name:
            search(manual_name)   

        elif photo:
            processed_photo = Image.open(photo)
            response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=[processed_photo, "Whats the product brand and model? Reply with the name only."],
        )
            st.write(response.text)
            product_name = response.text.strip()

            search(product_name)

        else:
            st.warning("Upload a photo or enter a product name first.")

except requests.exceptions.RequestException:
    st.write("Search failed. Check your internet connection")