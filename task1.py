# Weather Data Visualization using OpenWeatherMap API and Matplotlib
import requests
import matplotlib.pyplot as plt

# OpenWeatherMap API key
api_key="44e75b51a9d9f8631103edb9203dba74"

# Name of the city for which data is fetched
city=input("Enter the name of the city:")

# API URL with city name and API key
url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&IN&appid={api_key}&units=metric"

# Sends request to API
response=requests.get(url)

# Converts API response to json
data=response.json()
print(data)

# Extracts weather data
temp=data['main']['temp']
feels_like=data['main']['feels_like']
humidity=data['main']['humidity']
wind_speed=data['wind']['speed']
pressure=data['main']['pressure']

# Data for bar graph
lable=['Temperature (°C)' ,'Feels Like (°C)', 'Humidity (%)', 'Wind Speed (m/s)', 'Pressure (hPa)']
values=[temp,feels_like,humidity,wind_speed,pressure]

# Creates bar graph and displays values on top of each bar
bars=plt.bar(lable,values)
for bar in bars:
    height=bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2,height,f"{height}",ha='center',va='bottom')

# Adds title and shows the graph    
plt.title(f"Weather Data of {city}")
plt.show()
