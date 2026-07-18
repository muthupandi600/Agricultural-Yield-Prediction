from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    crop = data['crop']
    rainfall = float(data['rainfall'])
    temperature = float(data['temperature'])
    humidity = float(data['humidity'])
    soil_ph = float(data['soil_ph'])
    fertilizer = float(data['fertilizer'])
    lang = data.get('lang', 'ta')

    base_yields = {
        'rice': 3500,
        'wheat': 3000,
        'maize': 4000,
        'sugarcane': 70000,
        'cotton': 1500,
        'onion': 12000,
        'banana': 25000,
        'coconut': 8000,
        'groundnut': 2000,
        'turmeric': 5000,
        'chilli': 3000,
        'soybean': 1800
    }

    base = base_yields.get(crop, 3000)

    rain_factor = 1 + (rainfall - 100) * 0.002
    temp_factor = 1 - abs(temperature - 25) * 0.01
    humidity_factor = 1 + (humidity - 50) * 0.003
    ph_factor = 1 - abs(soil_ph - 6.5) * 0.05
    fertilizer_factor = 1 + fertilizer * 0.01

    predicted_yield = base * rain_factor * temp_factor * humidity_factor * ph_factor * fertilizer_factor
    predicted_yield = max(500, round(predicted_yield, 2))

    rec = []

    if rainfall < 80:
        rec.append("low_rain")
    elif rainfall > 200:
        rec.append("high_rain")
    if temperature > 35:
        rec.append("high_temp")
    elif temperature < 15:
        rec.append("low_temp")
    if humidity < 40:
        rec.append("low_hum")
    if soil_ph < 6:
        rec.append("acid")
    elif soil_ph > 7.5:
        rec.append("alka")
    if fertilizer < 20:
        rec.append("low_fert")
    if not rec:
        rec.append("good")

    return jsonify({
        'predicted_yield': predicted_yield,
        'unit': 'kg/hectare',
        'recommendations': rec,
        'lang': lang
    })

if __name__ == '__main__':
    app.run(debug=True)