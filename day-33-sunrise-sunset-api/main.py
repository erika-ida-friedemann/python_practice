import requests
from datetime import datetime

MY_LAT = 53.5511
MY_LONG = 9.9937

#response = requests.get(url="http://api.open-notify.org/iss-now.json")
#response.raise_for_status()

#data = response.json()

#longitude = data["iss_position"]["longitude"]
#latitude = data["iss_position"]["latitude"]
#iss_position = (longitude, latitude)

parameters ={
    "lat":MY_LAT,
    "lng":MY_LONG,
    "formatted": 0,
}
response = requests.get(url="https://api.sunrise-sunset.org/v2", params=parameters)
response.raise_for_status()

data = response.json()

sunrise = int(data["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["sunset"].split("T")[1].split(":")[0])

print(sunrise)
print(sunset)

time_now = datetime.now()

print(time_now.hour)



