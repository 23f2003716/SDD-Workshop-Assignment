import streamlit as st
import requests
import json
import datetime
from streamlit.components.v1 import html

# Configure page
st.set_page_config(page_title="Sleek Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for Sleek Modern Look (Glassmorphism & Typography)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #2a2a40 100%);
        color: #ffffff;
    }
    
    /* Glassmorphism containers */
    .glass-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
    }
    
    /* Headings */
    h1, h2, h3 {
        color: #e0e0e0;
        font-weight: 600;
    }
    
    /* Checkboxes */
    .stCheckbox label {
        color: #e0e0e0 !important;
        font-size: 1.1rem;
    }
    
    /* Metric styling */
    div[data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 600;
        color: #4facfe;
    }
    
    /* Text Inputs */
    .stTextInput > div > div > input {
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 10px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #4facfe;
        box-shadow: 0 0 0 1px #4facfe;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        color: #1a1a2e;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(79, 172, 254, 0.4);
    }
</style>
""", unsafe_allow_html=True)

st.title("✨ My Sleek Dashboard")

# Initialize session state for To-Do list
if 'todos' not in st.session_state:
    st.session_state.todos = [
        {"task": "Plan the day", "done": False},
        {"task": "Review emails", "done": False},
        {"task": "Exercise", "done": False}
    ]

# Create layout with 2 main columns
col1, col2 = st.columns([1, 1.5], gap="large")

with col1:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    st.subheader("⏱️ Time Center")
    
    # HTML/JS for live clock, stopwatch, and timer to ensure smooth UI without Streamlit reruns
    clock_html = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
        body { font-family: 'Inter', sans-serif; color: #fff; margin: 0; padding: 0; background: transparent; }
        .clock-container { text-align: center; margin-top: 10px; }
        .tabs { display: flex; justify-content: center; margin-bottom: 15px; border-bottom: 1px solid rgba(255,255,255,0.2); }
        .tab { padding: 8px 15px; cursor: pointer; color: #aaa; transition: 0.3s; }
        .tab.active { color: #4facfe; border-bottom: 2px solid #4facfe; font-weight: 600; }
        .time-display { font-size: 3rem; font-weight: 300; letter-spacing: 2px; text-shadow: 0 0 10px rgba(255,255,255,0.2); margin: 20px 0;}
        .controls button { background: rgba(79, 172, 254, 0.2); color: #4facfe; border: 1px solid #4facfe; padding: 5px 15px; border-radius: 5px; cursor: pointer; margin: 0 5px; font-weight: 600; transition: 0.3s;}
        .controls button:hover { background: #4facfe; color: #1a1a2e; }
        .panel { display: none; }
        .panel.active { display: block; }
        .input-timer { background: rgba(255,255,255,0.1); border: 1px solid #aaa; color: #fff; padding: 5px; width: 60px; text-align: center; border-radius: 5px; font-size: 1.2rem; }
    </style>
    
    <div class="clock-container">
        <div class="tabs">
            <div class="tab active" onclick="switchTab('clock')">Clock</div>
            <div class="tab" onclick="switchTab('stopwatch')">Stopwatch</div>
            <div class="tab" onclick="switchTab('timer')">Timer</div>
        </div>
        
        <div id="clock-panel" class="panel active">
            <div id="clock-display" class="time-display">00:00:00</div>
            <div id="date-display" style="color: #aaa; font-size: 1.1rem;"></div>
        </div>
        
        <div id="stopwatch-panel" class="panel">
            <div id="sw-display" class="time-display">00:00:00.00</div>
            <div class="controls">
                <button onclick="startSw()">Start</button>
                <button onclick="stopSw()">Stop</button>
                <button onclick="resetSw()">Reset</button>
            </div>
        </div>
        
        <div id="timer-panel" class="panel">
            <div id="timer-display" class="time-display">00:05:00</div>
            <div style="margin-bottom: 10px;">
                <input type="number" id="timer-min" class="input-timer" value="5" min="0"> min
                <input type="number" id="timer-sec" class="input-timer" value="0" min="0" max="59"> sec
            </div>
            <div class="controls">
                <button onclick="startTimer()">Start</button>
                <button onclick="stopTimer()">Stop</button>
                <button onclick="resetTimer()">Set</button>
            </div>
        </div>
    </div>
    
    <script>
        // Tab switching
        function switchTab(tabId) {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
            event.target.classList.add('active');
            document.getElementById(tabId + '-panel').classList.add('active');
        }
        
        // Clock
        function updateClock() {
            const now = new Date();
            document.getElementById('clock-display').innerText = now.toLocaleTimeString();
            document.getElementById('date-display').innerText = now.toLocaleDateString(undefined, { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
        }
        setInterval(updateClock, 1000);
        updateClock();
        
        // Stopwatch
        let swInterval;
        let swTime = 0;
        let swRunning = false;
        
        function updateSwDisplay() {
            let h = Math.floor(swTime / 3600000);
            let m = Math.floor((swTime % 3600000) / 60000);
            let s = Math.floor((swTime % 60000) / 1000);
            let ms = Math.floor((swTime % 1000) / 10);
            document.getElementById('sw-display').innerText = 
                (h > 0 ? h.toString().padStart(2, '0') + ':' : '') +
                m.toString().padStart(2, '0') + ':' + 
                s.toString().padStart(2, '0') + '.' + 
                ms.toString().padStart(2, '0');
        }
        
        function startSw() {
            if(!swRunning) {
                swRunning = true;
                let start = Date.now() - swTime;
                swInterval = setInterval(() => {
                    swTime = Date.now() - start;
                    updateSwDisplay();
                }, 10);
            }
        }
        function stopSw() { swRunning = false; clearInterval(swInterval); }
        function resetSw() { stopSw(); swTime = 0; updateSwDisplay(); }
        
        // Timer
        let tInterval;
        let tTime = 300; // 5 mins in seconds
        let tRunning = false;
        
        function updateTimerDisplay() {
            let h = Math.floor(tTime / 3600);
            let m = Math.floor((tTime % 3600) / 60);
            let s = tTime % 60;
            document.getElementById('timer-display').innerText = 
                (h > 0 ? h.toString().padStart(2, '0') + ':' : '') +
                m.toString().padStart(2, '0') + ':' + 
                s.toString().padStart(2, '0');
        }
        
        function startTimer() {
            if(!tRunning && tTime > 0) {
                tRunning = true;
                tInterval = setInterval(() => {
                    if(tTime > 0) {
                        tTime--;
                        updateTimerDisplay();
                    } else {
                        stopTimer();
                        alert("Timer finished!");
                    }
                }, 1000);
            }
        }
        function stopTimer() { tRunning = false; clearInterval(tInterval); }
        function resetTimer() {
            stopTimer();
            let m = parseInt(document.getElementById('timer-min').value) || 0;
            let s = parseInt(document.getElementById('timer-sec').value) || 0;
            tTime = m * 60 + s;
            updateTimerDisplay();
        }
        resetTimer();
    </script>
    """
    html(clock_html, height=250)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    st.subheader("✅ Daily 3-Item To-Do")
    st.write("Stay focused! What are your top 3 priorities today?")
    
    for i in range(3):
        col_chk, col_txt = st.columns([1, 9])
        with col_chk:
            done = st.checkbox("Done", value=st.session_state.todos[i]["done"], key=f"chk_{i}", label_visibility="collapsed")
            st.session_state.todos[i]["done"] = done
        with col_txt:
            task = st.text_input("Task", value=st.session_state.todos[i]["task"], key=f"txt_{i}", label_visibility="collapsed")
            st.session_state.todos[i]["task"] = task
            
        if done:
            st.markdown(f"<strike style='color: #888;'>Task {i+1}: Completed</strike>", unsafe_allow_html=True)
            
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-container">', unsafe_allow_html=True)
    st.subheader("🌤️ Detailed Weather Forecast")
    
    location = st.text_input("Enter a city for the forecast:", "New York", key="loc_input")
    
    if location:
        with st.spinner(f"Fetching weather for {location}..."):
            try:
                # 1. Geocoding
                geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}&count=1&language=en&format=json"
                geo_res = requests.get(geo_url).json()
                
                if "results" in geo_res and len(geo_res["results"]) > 0:
                    lat = geo_res["results"][0]["latitude"]
                    lon = geo_res["results"][0]["longitude"]
                    city_name = geo_res["results"][0]["name"]
                    country = geo_res["results"][0].get("country", "")
                    
                    # 2. Weather fetching
                    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,uv_index_max&timezone=auto"
                    weather_res = requests.get(weather_url).json()
                    
                    if "current_weather" in weather_res:
                        curr = weather_res["current_weather"]
                        st.markdown(f"### {city_name}, {country}")
                        
                        m1, m2, m3 = st.columns(3)
                        m1.metric("Temperature", f"{curr['temperature']} °C")
                        m2.metric("Wind Speed", f"{curr['windspeed']} km/h")
                        m3.metric("Wind Direction", f"{curr['winddirection']}°")
                        
                        st.markdown("#### 7-Day Forecast")
                        daily = weather_res["daily"]
                        
                        forecast_cols = st.columns(7)
                        for i in range(7):
                            with forecast_cols[i]:
                                date_obj = datetime.datetime.strptime(daily['time'][i], "%Y-%m-%d")
                                day_str = date_obj.strftime("%a")
                                
                                st.markdown(f"""
                                <div style="text-align: center; background: rgba(0,0,0,0.2); padding: 10px; border-radius: 10px; margin-bottom: 10px;">
                                    <b>{day_str}</b><br/>
                                    <span style="color: #ff9a9e;">{daily['temperature_2m_max'][i]}°</span> / 
                                    <span style="color: #a1c4fd;">{daily['temperature_2m_min'][i]}°</span><br/>
                                    <small style="color: #ccc;">💧 {daily['precipitation_sum'][i]}mm</small><br/>
                                    <small style="color: #ffecd2;">☀️ UV {daily['uv_index_max'][i]}</small>
                                </div>
                                """, unsafe_allow_html=True)
                                
                    else:
                        st.error("Could not fetch current weather data.")
                else:
                    st.error("Location not found. Please try another city.")
            except Exception as e:
                st.error(f"Error fetching data: {str(e)}")
                
    st.markdown('</div>', unsafe_allow_html=True)
