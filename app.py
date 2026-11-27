from flask import Flask, render_template_string, request, jsonify, session
import threading
import time
import random
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

app = Flask(__name__)
app.secret_key = 'siren_insta_secret_2026'

# --- State Management ---
session_state = {
    "logged_in": False,
    "otp_needed": False,
    "otp_entered": False,
    "username": "",
    "password": ""
}

# Spam Configuration
spam_config = {
    "target_type": "name", # or "gc_id"
    "target_value": "",
    "message": "",
    "delay_seconds": 1
}

# --- Selenium Instagram Bot Simulation ---
def start_insta_bot(username, password):
    """Simulates Instagram login with OTP handling"""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless') # Run in background
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://www.instagram.com/accounts/login/")
    
    try:
        # Enter Username
        wait = WebDriverWait(driver, 10)
        username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
        username_field.clear()
        username_field.send_keys(username)
        
        # Enter Password
        password_field = driver.find_element(By.NAME, "password")
        password_field.clear()
        password_field.send_keys(password)
        
        # Click Login
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Check for OTP
        time.sleep(2)
        if "two_factor" in driver.current_url or "checkpoint" in driver.current_url:
            session_state["otp_needed"] = True
            # Wait for user to input OTP via Flask UI
            while not session_state["otp_entered"]:
                time.sleep(1)
            
            # Simulate typing OTP into the input field
            otp_input = driver.find_element(By.CSS_SELECTOR, "input[name='otp']") # Adjust selector based on actual Insta UI
            otp_input.clear()
            otp_input.send_keys(session_state["user_otp"])
            
            # Click Verify
            driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
            time.sleep(2)
        
        session_state["logged_in"] = True
        driver.quit()
        return True
        
    except Exception as e:
        print(f"[INSTA BOT] Error: {e}")
        driver.quit()
        return False

# --- Spam Logic ---
def run_spam_campaign():
    """Simulates spamming a group or user"""
    target = spam_config["target_value"]
    message = spam_config["message"]
    delay = int(spam_config["delay_seconds"])
    
    count = 0
    while True:
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] [INSTA_BOT] SENT → Target: {target} ({spam_config['target_type']}) | Msg: '{message}'"
        logs.append(log_entry)
        
        count += 1
        time.sleep(delay)

# --- Routes ---

@app.route('/')
def index():
    if session_state["logged_in"]:
        return redirect('/dashboard')
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    session_state["username"] = username
    session_state["password"] = password
    
    # Start bot thread
    thread = threading.Thread(target=start_insta_bot, args=(username, password))
    thread.daemon = True
    thread.start()
    
    # Check if OTP is needed
    if session_state["otp_needed"]:
        return render_template_string(OTP_TEMPLATE, error="")
    else:
        session_state["logged_in"] = True
        return redirect('/dashboard')

@app.route('/verify-otp', methods=['POST'])
def verify_otp():
    otp = request.form.get('otp')
    session_state["user_otp"] = otp
    session_state["otp_entered"] = True
    return redirect('/dashboard')

@app.route('/dashboard')
def dashboard():
    if not session_state["logged_in"]:
        return redirect('/')
    return render_template_string(DASHBOARD_TEMPLATE)

@app.route('/api/config', methods=['POST'])
def update_config():
    global spam_config
    data = request.json
    spam_config.update(data)
    return jsonify({"status": "Config Updated"})

@app.route('/api/launch', methods=['POST'])
def launch():
    thread = threading.Thread(target=run_spam_campaign)
    thread.daemon = True
    thread.start()
    return jsonify({"status": "Spam Campaign Started"})

@app.route('/api/logs')
def get_logs():
    return jsonify({"logs": logs[-50:]})

# --- HTML Templates ---

LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Siren Clan // Insta Login</title></head>
<body style="background:#0a0a0a; color:#00ff00; font-family:monospace; display:flex; justify-content:center; align-items:center; height:100vh;">
    <div style="border:1px solid #00ff00; padding:40px; text-align:center;">
        <h1>SIREN CLAN // INSTA LOGIN</h1>
        <form action="/login" method="POST">
            <input type="text" name="username" placeholder="Instagram Username" style="display:block; margin:10px auto; width:200px; background:#000; color:#0f0; border:1px solid #0f0;"><br>
            <input type="password" name="password" placeholder="Instagram Password" style="display:block; margin:10px auto; width:200px; background:#000; color:#0f0; border:1px solid #0f0;"><br>
            <button type="submit" style="padding:10px 20px; background:#004400; color:white; border:1px solid #0f0; cursor:pointer;">Log In</button>
        </form>
    </div>
</body>
</html>
"""

OTP_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Siren Clan // OTP</title></head>
<body style="background:#0a0a0a; color:#00ff00; font-family:monospace; display:flex; justify-content:center; align-items:center; height:100vh;">
    <div style="border:1px solid #00ff00; padding:40px; text-align:center;">
        <h1>ENTER OTP</h1>
        <p>Insta asked for OTP. Enter it here.</p>
        <form action="/verify-otp" method="POST">
            <input type="text" name="otp" placeholder="Enter OTP" style="display:block; margin:10px auto; width:200px; background:#000; color:#0f0; border:1px solid #0f0;"><br>
            <button type="submit" style="padding:10px 20px; background:#004400; color:white; border:1px solid #0f0; cursor:pointer;">Verify & Login</button>
        </form>
    </div>
</body>
</html>
"""

DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Siren Clan // Spam Control</title>
<style>
    body { background-color: #0a0a0a; color: #00ff00; font-family: 'Courier New', monospace; padding: 20px; }
    .container { max-width: 800px; margin: 0 auto; }
    h1 { border-bottom: 2px solid #00ff00; padding-bottom: 10px; }
    .config-panel { border: 1px solid #333; padding: 20px; margin-bottom: 20px; }
    label { display: block; margin-top: 10px; }
    input, select { width: 100%; padding: 8px; background: #000; color: #0f0; border: 1px solid #0f0; box-sizing: border-box; }
    button { padding: 10px 20px; margin-top: 20px; cursor: pointer; font-weight: bold; }
    .btn-launch { background-color: #004400; color: white; border: 1px solid #00ff00; }
    .log-window { background-color: #000; border: 1px solid #333; height: 300px; overflow-y: scroll; padding: 10px; font-size: 12px; }
    .log-entry { margin: 2px 0; }
    .sent { color: #00ff00; }
</style>
</head>
<body>
    <div class="container">
        <h1>SIREN CLAN // INSTA SPAM CONTROL</h1>
        
        <div class="config-panel">
            <h3>Spam Configuration</h3>
            
            <label>Target Type:</label>
            <select id="target_type" onchange="toggleTargetInput()">
                <option value="name">Hater Full Name</option>
                <option value="gc_id">GC ID / Group Link</option>
            </select>
            
            <label id="target_label">Hater Full Name:</label>
            <input type="text" id="target" placeholder="e.g., John Doe or https://discord.gg/...">
            
            <label>Spam Message:</label>
            <input type="text" id="message" placeholder="What to spam?">
            
            <label>Delay (Seconds between messages):</label>
            <input type="number" id="delay" value="1" min="0.1" step="0.1">
            
            <button class="btn-launch" onclick="saveConfig()">Save Config</button>
            <button class="btn-launch" onclick="launch()" style="background:#006600;">LAUNCH 24/7 CAMPAIGN</button>
        </div>

        <h3>LIVE TELEMETRY LOGS</h3>
        <div class="log-window" id="logs"></div>
    </div>

    <script>
        function toggleTargetInput() {
            const type = document.getElementById('target_type').value;
            const label = document.getElementById('target_label');
            const input = document.getElementById('target');
            if (type === 'name') {
                label.textContent = "Hater Full Name:";
                input.placeholder = "e.g., John Doe";
            } else {
                label.textContent = "GC ID / Group Link:";
                input.placeholder = "e.g., https://discord.gg/...";
            }
        }

        function saveConfig() {
            fetch('/api/config', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    target_type: document.getElementById('target_type').value,
                    target_value: document.getElementById('target').value,
                    message: document.getElementById('message').value,
                    delay_seconds: document.getElementById('delay').value
                })
            });
            alert("Config Saved!");
        }

        function launch() {
            fetch('/api/launch');
            alert("24/7 Campaign Launched!");
        }

        function updateLogs() {
            fetch('/api/logs')
                .then(response => response.json())
                .then(data => {
                    const logContainer = document.getElementById('logs');
                    logContainer.innerHTML = '';
                    data.logs.forEach(log => {
                        const div = document.createElement('div');
                        div.className = 'log-entry sent';
                        div.textContent = log;
                        logContainer.appendChild(div);
                    });
                    logContainer.scrollTop = logContainer.scrollHeight;
                });
        }
        setInterval(updateLogs, 2000);
    </script>
</body>
</html>
"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
