from flask import Flask, request, jsonify

app = Flask(__name__)

# Ahiya command save thase
latest_command = {"action": "wait"} 

@app.route('/')
def home():
    return "<h1>Jarvis Brain is Active! 🧠</h1>"

# 1. MOBILE MATE: Automate App ahiya command mokalse
# Aa Link yaad rakhjo: /set-command?cmd=youtube
@app.route('/set-command', methods=['GET', 'POST'])
def set_command():
    global latest_command
    # Kadi URL mathi aave, kadi JSON mathi aave
    cmd = request.args.get('cmd') 
    
    if not cmd and request.json:
        cmd = request.json.get('cmd')

    if cmd:
        latest_command = {"action": cmd}
        return jsonify({"status": "success", "message": f"Command received: {cmd}"})
    return jsonify({"status": "error", "message": "No command provided"})

# 2. PC MATE: PC ahiya thi check karse
@app.route('/get-job')
def get_job():
    global latest_command
    job = latest_command
    # Command apya pachi clear kari do
    latest_command = {"action": "wait"} 
    return jsonify(job)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
