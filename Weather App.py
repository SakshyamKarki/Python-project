import requests
import streamlit as st

# Page setup
st.set_page_config(page_title="Weather App", page_icon="🌦️", layout="centered")

st.markdown(
    """
    <style>
        .stApp {
            background-size: cover;
            background-position: center;
            color: white;
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🌤️ Weather App")

city = st.text_input("Enter city name:", "Kathmandu")

# Function to select emoji & background based on weather
def weather_style(condition):
    condition = condition.lower()
    if "sun" in condition or "clear" in condition:
        return "☀️", "linear-gradient(135deg, #f6d365 0%, #fda085 100%)"
    elif "cloud" in condition:
        return "☁️", "linear-gradient(135deg, #bdc3c7 0%, #2c3e50 100%)"
    elif "rain" in condition or "drizzle" in condition:
        return "🌧️", "linear-gradient(135deg, #74ABE2 0%, #5563DE 100%)"
    elif "snow" in condition:
        return "❄️", "linear-gradient(135deg, #83a4d4 0%, #b6fbff 100%)"
    elif "storm" in condition or "thunder" in condition:
        return "🌩️", "linear-gradient(135deg, #373B44 0%, #4286f4 100%)"
    else:
        return "🌈", "linear-gradient(135deg, #43cea2 0%, #185a9d 100%)"

if city:
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)
    data = response.json()

    try:
        temp = data['current_condition'][0]['temp_C']
        desc = data['current_condition'][0]['weatherDesc'][0]['value']
        humidity = data['current_condition'][0]['humidity']
        wind = data['current_condition'][0]['windspeedKmph']

        emoji, bg = weather_style(desc)

        # Update background color
        st.markdown(f"<style>.stApp{{background: {bg};}}</style>", unsafe_allow_html=True)

        st.markdown(f"### {emoji} Weather in **{city}**")
        st.write(f"🌡️ **Temperature:** {temp} °C")
        st.write(f"💧 **Humidity:** {humidity}%")
        st.write(f"💨 **Wind Speed:** {wind} km/h")
        st.write(f"🌈 **Condition:** {desc}")

    except KeyError:
        st.error("City not found or data unavailable.")
