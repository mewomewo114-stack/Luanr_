
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LUNAR | Instagram Dashboard</title>
<style>
*{box-sizing:border-box}
body{
 margin:0;padding:22px;
 background:#080d19;color:#eee;
 font-family:Arial,sans-serif;
}
header{margin-bottom:25px}
.logo{font-size:25px;font-weight:900;color:#a77cff}
.sub{color:#8994aa;font-size:13px}
.card{
 background:#111a2b;
 border:1px solid #26334a;
 border-radius:16px;
 padding:19px;margin:15px 0;
}
h3{margin-top:0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.stat{
 background:#18243a;padding:15px;
 border-radius:12px;
}
.number{font-size:24px;font-weight:bold}
small{color:#91a0b9}
button{
 border:0;border-radius:10px;
 padding:12px 16px;
 color:white;background:#263653;
 font-weight:bold;margin:4px 2px;
}
.primary{
 background:linear-gradient(100deg,#536bff,#a34df2);
}
input,textarea{
 width:100%;padding:13px;
 background:#091222;color:white;
 border:1px solid #34425b;
 border-radius:10px;margin:9px 0;
}
textarea{min-height:100px}
.account{
 padding:13px;background:#18243a;
 border-radius:12px;margin:10px 0;
}
.green{color:#58e6a0}
</style>
</head>
<body>
<header>
 <div class="logo">◈ LUNAR</div>
 <div class="sub">INSTAGRAM MANAGEMENT PANEL</div>
</header>

<div class="card">
 <h3>Dashboard Overview</h3>
 <div class="grid">
  <div class="stat">
   <small>Accounts</small>
   <div class="number" id="accounts">0</div>
  </div>
  <div class="stat">
   <small>System Status</small>
   <div class="number green">ONLINE</div>
  </div>
  <div class="stat">
   <small>Templates</small>
   <div class="number" id="templates">0</div>
  </div>
  <div class="stat">
   <small>Active Tasks</small>
   <div class="number">0</div>
  </div>
 </div>
</div>

<div class="card">
 <h3>Instagram Accounts</h3>
 <p class="sub">Manage your connected account records</p>
 <input id="username" placeholder="Instagram username">
 <button class="primary" onclick="addAccount()">
  + Add Account
 </button>
 <div id="accountList"></div>
</div>

<div class="card">
 <h3>Message Templates</h3>
 <input id="title" placeholder="Template name">
 <textarea id="message"
 placeholder="Write an announcement for opted-in recipients"></textarea>
 <button class="primary" onclick="saveTemplate()">
  Save Template
 </button>
 <div id="templateList"></div>
</div>

<div class="card">
 <h3>Activity Monitor</h3>
 <p class="green">● Dashboard running</p>
 <p class="sub">Automation: Disabled</p>
 <p class="sub">Instagram API: Not connected</p>
 <p class="sub">No messages sent</p>
</div>

<footer class="sub" style="text-align:center">
 LUNAR DASHBOARD © 2026
</footer>

<script>
let accounts=[];
let templates=[];

function addAccount(){
 let name=document.getElementById('username').value.trim();
 if(!name)return;
 accounts.push(name);
 document.getElementById('username').value='';
 render();
}

function saveTemplate(){
 let title=document.getElementById('title').value.trim();
 let message=document.getElementById('message').value.trim();
 if(!title||!message)return;
 templates.push({title,message});
 document.getElementById('title').value='';
 document.getElementById('message').value='';
 render();
}

function render(){
 document.getElementById('accounts').innerText=accounts.length;
 document.getElementById('templates').innerText=templates.length;

 document.getElementById('accountList').innerHTML=
 accounts.map(a=>`<div class="account">@${escapeHTML(a)}</div>`).join('');

 document.getElementById('templateList').innerHTML=
 templates.map(t=>`<div class="account"><b>${escapeHTML(t.title)}</b><p>${escapeHTML(t.message)}</p></div>`).join('');
}

function escapeHTML(s){
 return s.replace(/[&<>"']/g,c=>({
 '&':'&amp;','<':'&lt;','>':'&gt;',
 '"':'&quot;',"'":'&#39;'
 })[c]);
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
