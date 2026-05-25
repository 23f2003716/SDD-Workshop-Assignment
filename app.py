import streamlit as st
import requests
import time
from datetime import datetime

# Basic setup for the dashboard
st.set_page_config(page_title="Sleek Dashboard", layout="wide")

from modules.time_module import render_clock
from modules.todo_module import render_todo
from modules.weather_module import render_weather

def load_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def main():
    load_css("style.css")
    st.title("My Dashboard")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        render_clock()
        render_weather()
        
    with col2:
        render_todo()

if __name__ == "__main__":
    main()
