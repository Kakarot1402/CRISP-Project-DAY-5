import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


st.set_page_config(page_title="AI Weather App", page_icon="🌦️")

st.title("🌦️ AI Weather App")
st.write("Check the current weather of any city.")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):
    if city:


        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        
        st.write(response.status_code)
        st.write(response.text)

        if response.status_code == 200:
            data = response.json()

            st.success(f"📍 {data['name']}, {data['sys']['country']}")
            st.write(f"🌡 Temperature: {data['main']['temp']} °C")
            st.write(f"🤒 Feels Like: {data['main']['feels_like']} °C")
            st.write(f"💧 Humidity: {data['main']['humidity']} %")
            st.write(f"🌬 Wind Speed: {data['wind']['speed']} m/s")
            st.write(f"☁ Weather: {data['weather'][0]['description'].title()}")

        else:
            st.error("City not found!")