import requests
import requests_cache
import datetime as dt
import smtplib
from config import MY_EMAIL, MY_PASSWORD, TO_EMAIL, STOCK_API_KEY, NEWS_API_KEY  # secrets live in config.py (not uploaded)

my_email = MY_EMAIL
password = MY_PASSWORD

STOCK_NAME = "ANT"
COMPANY_NAME = "Anthropic"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_APY_KEY = STOCK_API_KEY
NEWS_APY_KEY = NEWS_API_KEY

    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]

#TODO 2. - Get the day before yesterday's closing stock price

#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp

#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.

#TODO 5. - If TODO4 percentage is greater than 5 then print("Get News").

stock_params = {"function": "TIME_SERIES_DAILY",
                "symbol": STOCK_NAME,
                "apikey": STOCK_APY_KEY
                  }

response = requests.get(url= STOCK_ENDPOINT, params=stock_params)
response.raise_for_status()
stock_data = response.json()
print(stock_data)

closing_stock_data = {date:data['4. close'] for (date, data) in stock_data['Time Series (Daily)'].items()}

yesterday = str(dt.date.today() - dt.timedelta(days=1))
day_before_yesterday = str(dt.date.today() - dt.timedelta(days=2))

stock1 = float(closing_stock_data[day_before_yesterday])
stock2 = float(closing_stock_data[yesterday])

difference = abs(stock2 - stock1)
print(difference)

percentage_difference = int(stock2 / stock1 * 100)
print(percentage_difference)

if percentage_difference > 105:
    percentage_difference = f"🔺{percentage_difference -100 }%"
    send_news()

elif percentage_difference < 95:
    percentage_difference = f" 🔻{100 - percentage_difference}%"
    send_news()



    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

#TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.

#TODO 7. - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation

def get_news():
    news_params = {"q": COMPANY_NAME,
           "from": yesterday,
           "sortBy": "popularity",
            "pageSize": 3,
           "apiKey": NEWS_APY_KEY
                   }

    response = requests.get(url= NEWS_ENDPOINT, params=news_params)
    response.raise_for_status()
    news_data = response.json()
    articles = news_data['articles']
    titles = [(article['title'], article['description']) for article in articles]

    email_text = (f"{COMPANY_NAME }: {percentage_difference}\n"
                  f"Headline: {titles[1][1]}\nBrief: {titles[1][2]})\n"
                  f"Headline: {titles[2][1]}\nBrief: {titles[2][2]})\n"
                  f"Headline: {titles[3][1]}\nBrief: {titles[3][2]})\n")
    return email_text



    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 

#TODO 8. - Create a new list of the first 3 article's headline and description using list comprehension.

#TODO 9. - Send each article as a separate message via Twilio.

def send_news():
    get_news()
    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email,
                        to_addrs= TO_EMAIL,
                        msg=f"Subject:Stock News\n\n{get_news()}")






#Optional TODO: Format the message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

