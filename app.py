from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY')

def render_error(text):
    return render_template('error.html', text=text)

@app.route('/')
def homepage():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def get_weather():
    city_name = request.form.get('city')
    lat_lon_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={WEATHER_API_KEY}"
    try:
        lat_response = requests.get(lat_lon_url)
        if lat_response.status_code == 200:
            l_data = lat_response.json()
            lat = l_data[0]['lat']
            lon = l_data[0]['lon']
        else:
            return render_error("City not found....")
    except Exception as e:
        return render_error(f"Error occurred: {str(e)}")
    
    current_weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(current_weather_url)
        if response.status_code == 200:
            data = response.json()
            description = data["weather"][0]['description']
            temperature = data["main"]["temp"]
            feel_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            wind_speed = data["main"]["wind"]["speed"] * (0.278)
            visibility = data["visibility"]
            city = data["name"]
        else:
            return render_error("An error occured... Please try again later")
    except Exception as e:
        return render_error(f"Error occurred: {str(e)}")
    
    uv_url = f"https://currentuvindex.com/api/v1/uvi?latitude={lat}&longitude={lon}"
    try:
        u_res = requests.get(uv_url)
        if u_res.status_code == 200:
            uv_data = u_res.json()
            uv_index = uv_data["now"]["uvi"]
        else:
            uv_index = "Not available"
    except Exception as e:
        return render_error(f"Error occurred: {str(e)}")
    return render_template('index.html', temp=temperature, feels_like=feel_like, desc=description, humidity=humidity, pressure=pressure, wind_speed=wind_speed, visibility=visibility, uv=uv_index)
    

if __name__ == '__main__':
    app.run(debug=True)