
from flask import Flask
from threading import Thread
import logging

# Suppress Flask's default logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask('')

@app.route('/')
def home():
    return "Discord Bot is alive!"

@app.route('/status')
def status():
    return {"status": "running", "message": "Bot is operational"}

def run():
    app.run(host='0.0.0.0', port=8080, debug=False)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True
    t.start()
