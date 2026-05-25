import streamlit as st
import streamlit.components.v1 as components

def render_clock():
    st.subheader("Clock & Timer")
    
    # HTML/JS component for a smooth clock and stopwatch
    # We use this to avoid constant Streamlit backend reruns
    clock_html = """
    <div style="font-family: 'Inter', sans-serif; color: #fff; text-align: center; padding: 10px;">
        <h1 id="clock" style="font-size: 3rem; margin: 0; text-shadow: 0 2px 10px rgba(0,0,0,0.5);">00:00:00</h1>
        <p id="date" style="color: #aaa; margin-top: 5px;">Loading date...</p>
        
        <div style="margin-top: 20px; background: rgba(0,0,0,0.2); padding: 15px; border-radius: 8px;">
            <h3 style="margin-top: 0;">Stopwatch</h3>
            <h2 id="stopwatch" style="font-family: monospace; font-size: 2rem; margin: 10px 0;">00:00:00.00</h2>
            <button onclick="startSw()" style="background: #4caf50; color: white; border: none; padding: 5px 15px; border-radius: 4px; cursor: pointer; margin-right: 5px;">Start</button>
            <button onclick="stopSw()" style="background: #f44336; color: white; border: none; padding: 5px 15px; border-radius: 4px; cursor: pointer; margin-right: 5px;">Stop</button>
            <button onclick="resetSw()" style="background: #2196f3; color: white; border: none; padding: 5px 15px; border-radius: 4px; cursor: pointer;">Reset</button>
        </div>
    </div>
    
    <script>
        // Clock
        function updateClock() {
            const now = new Date();
            document.getElementById('clock').innerText = now.toLocaleTimeString();
            document.getElementById('date').innerText = now.toLocaleDateString(undefined, { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
        }
        setInterval(updateClock, 1000);
        updateClock();
        
        // Stopwatch
        let swInterval;
        let swStartTime;
        let swElapsedTime = 0;
        let swRunning = false;
        
        function formatTime(ms) {
            let totalSeconds = Math.floor(ms / 1000);
            let hours = Math.floor(totalSeconds / 3600);
            let minutes = Math.floor((totalSeconds % 3600) / 60);
            let seconds = totalSeconds % 60;
            let centiseconds = Math.floor((ms % 1000) / 10);
            
            return (hours < 10 ? "0" + hours : hours) + ":" + 
                   (minutes < 10 ? "0" + minutes : minutes) + ":" + 
                   (seconds < 10 ? "0" + seconds : seconds) + "." + 
                   (centiseconds < 10 ? "0" + centiseconds : centiseconds);
        }
        
        function startSw() {
            if(!swRunning) {
                swStartTime = Date.now() - swElapsedTime;
                swInterval = setInterval(() => {
                    swElapsedTime = Date.now() - swStartTime;
                    document.getElementById('stopwatch').innerText = formatTime(swElapsedTime);
                }, 10);
                swRunning = true;
            }
        }
        
        function stopSw() {
            if(swRunning) {
                clearInterval(swInterval);
                swRunning = false;
            }
        }
        
        function resetSw() {
            stopSw();
            swElapsedTime = 0;
            document.getElementById('stopwatch').innerText = "00:00:00.00";
        }
    </script>
    """
    
    components.html(clock_html, height=350)
