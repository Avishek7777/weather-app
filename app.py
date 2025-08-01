from flask import Flask, render_template, request, jsonify
import os
import requests


#JSON => JavaScript Object Notation

app = Flask(__name__)

API_KEY = "d56fe790325c09977310a163f159f2f1"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_weather', methods=['POSt'])
def get_weather():
    data = request.get_json()
    lat = data.get('lat')
    lon = data.get('lon')

    print(f"Printing {lat} {lon}")
    if not lat or not lon:
        return jsonify({'error': 'Missing Coordinates'})
    
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

    try:
        res = requests.get(url).json()
        weather = {
            'location': f"{res['name']}, {res['sys']['country']}",
            'tempreature': res['main']['temp'],
            'description': res['weather'][0]['description'].capitalize(),
            'icon': f"https://api.openweathermap.org/img/wn/{res['weather'][0]['icon']}.png"
        }

        return jsonify(weather)
    except Exception as e:
        return jsonify({'error': 'failed to retrieve wether data'}), 500
    
if __name__ == "__main__":
    app.run()