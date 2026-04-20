def parser():
    import requests
    import time
    import tweepy
    from datetime import datetime
    from pytz import timezone
    from geopy.geocoders import Nominatim

    fmt = "%d-%b-%Y (%H:%M:%S)"
    
    #  Converting datetime object to string
    dateTimeObj = datetime.now(timezone('Europe/Berlin'))
    timestampStr = dateTimeObj.strftime(fmt) 
    print('Current Timestamp : ', timestampStr)
    
    base_url = "https://api.telegram.org/bot8602480920:AAGsjeuz20rDytbYDTGKqztLWuSWqROkteo/sendMessage"
    
    txt = timestampStr + " test test"

    parameters = {'chat_id': '-5160623874', 'text': txt} 
    
    response = requests.get(base_url, data = parameters)
    print(response.text)

