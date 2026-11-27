from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lunar Dashboard</title>
<style>
* {box-sizing:border-box}
body {
  margin:0;
  padding:20px;
  background:linear-gradient(140deg,#071b27,#17132c);
  color:#edf1fa;
  font-family:Arial,sans-serif;
}
h2 {margin-top:10px}
.card {
  background:#171d27;
  border:1px solid #303746;
  border-radius:17px;
  padding:20px;
  margin:18px 0;
}
.tabs {display:flex;flex-wrap:wrap;gap:10px}
button {
  padding:13px;
  border:1px solid #343b49;
  border-radius:11px;
  background:#242b36;
  color:white;
  font-weight:bold;
}
.active {
  background:linear-gradient(90deg,#36b8ed,#a34df2);
}
.status {color:#ffbd50}
input {
  display:block;
  width:100%;
  padding:14px;
  margin:12px 0;
  background:#0d1119;
  border:1px solid #343b49;
  border-radius:10px;
  color:white;
}
.green {background:#32bd62;color:#071b0c}
</style>
</head>
<body>

<h2>🤖 LUNAR DASHBOARD</h2>
<p>Account Management Panel</p>

<div class="card">
  <h3>Dashboard Navigation</h3>
  <div class="tabs">
    <button class="active">🚀 Dashboard</button>
    <button onclick="alert('Session management')">📡 Sessions</button>
    <button onclick="alert('Settings')">⚙️ Settings</button>
    <button onclick="alert('Logs')">🔔 Logs</button>
  </div>
</div>

<div class="card">
  <h3>System Overview</h3>
  <p>Server Status: <span class="status">● Online</span></p>
  <p>Dashboard: Running</p>
  <p>Active Tasks: 0</p>
  <p>Errors: 0</p>
</div>

<div class="card">
  <h3>Session Management</h3>
  <input placeholder="Session display name">
  <button class="active"
    onclick="alert('Demo interface only')">
    Add Session
  </button>
</div>

<div class="card">
  <h3>Task Monitor</h3>
  <p>Status: Stopped</p>
  <button class="green"
    onclick="alert('Demo control only')">
    ▶ Start
  </button>
  <button onclick="alert('Demo control only')">
    ■ Stop
  </button>
</div>

<p style="text-align:center;color:#8993a5">
Lunar Dashboard © 2026
</p>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
