import requests
from datetime import datetime
import smtplib
from config import MY_EMAIL, MY_PASSWORD, TO_EMAIL  # secrets live in config.py (not uploaded)

MY_LAT = 53.5511
MY_LONG = 9.9937

my_email = MY_EMAIL
password = MY_PASSWORD

#----------------------------ISS LOCATION--------------------------------
def is_iss_overhed():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    # If Your position is within +5 or -5 degrees of the ISS position
    if MY_LAT - 5 < iss_latitude < MY_LAT + 5 and MY_LONG - 5 < iss_longitude < MY_LONG + 5:
        return True




#----------------------------SUNSET, SUNRISE--------------------------------
def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()
    hour_now = time_now.hour
    # if it is currently dark
    if hour_now <= sunrise or hour_now >= sunset:
        return True

#---------------------Email-------------------------------

if is_iss_overhed() and is_night():

    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                            to_addrs=TO_EMAIL,
                            msg="Subject:ISS\n\nThe ISS is currently above you in the sky :) ")








