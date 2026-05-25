import streamlit as st
import requests
from ratelimit import RateLimitException
from geopy.geocoders import Nominatim
from modules.rate_limit import geocode_limit, weather_limit

# Initialize geocoder (user_agent is required by Nominatim)
geolocator = Nominatim(user_agent="streamlit_dashboard_app")

@st.cache_data(ttl=3600)
@geocode_limit
def get_coordinates(location_query):
    # Append ", India" to prioritize Indian locations if not already present
    if "india" not in location_query.lower():
        location_query += ", India"
        
    location = geolocator.geocode(location_query)
    if location:
        return location.latitude, location.longitude, location.address
    return None, None, None

@st.cache_data(ttl=1800)
@weather_limit
def get_weather_data(lat, lon):
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&timezone=auto"
    response = requests.get(weather_url)
    response.raise_for_status()
    return response.json()

def render_weather():
    st.subheader("Weather Forecast")
    
    location_input = st.text_input("Enter Location", value="Bengaluru")
    
    if location_input:
        try:
            lat, lon, address = get_coordinates(location_input)
            
            if lat is not None and lon is not None:
                weather_data = get_weather_data(lat, lon)
                
                current = weather_data.get("current", {})
                temp = current.get("temperature_2m", "N/A")
                
                st.success(f"Weather in {address}: {temp}°C")
            else:
                st.error("Location not found. Please try a different name.")
                
        except RateLimitException:
            st.warning("Rate limit exceeded! Please wait a moment and try again. (Serving cached data if available)")
        except Exception as e:
            st.error(f"Error fetching data: {e}")
