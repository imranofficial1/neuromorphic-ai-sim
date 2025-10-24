from flask import Flask, render_template, jsonify
import random, time

app = Flask(__name__)

@app.route('/')
def home():
    return open("index.html").read()

@app.route('/live-data')
def live_data():
    return jsonify({
        "cropHealth": round(80 + random.random()*20, 2),
        "powerUsage": round(10 + random.random()*5, 2),
        "accuracy": round(87 + random.random()*3, 2),
        "solarStatus": "Charging" if random.random()>0.5 else "Discharging"
    })

if __name__ == '__main__':
    app.run(debug=True)
