import datetime as dt
import smtplib
import random
from config import MY_EMAIL, MY_PASSWORD, TO_EMAIL  # secrets live in config.py (not uploaded)

my_email = MY_EMAIL
password = MY_PASSWORD

now = dt.datetime.now()
day_of_the_week = now.weekday()

def choose_quote():
    global quote_of_the_day
    with open("quotes.txt", "r") as file:
        quotes = file.readlines()
        quote_of_the_day = quotes[random.randint(0, len(quotes) - 1)]



if day_of_the_week == 5:
    choose_quote()
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                        to_addrs= TO_EMAIL,
                        msg=f"Subject:Hello\n\n{quote_of_the_day}")


