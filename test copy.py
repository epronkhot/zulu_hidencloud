def wrapper():
    
    import requests
    import time
    import tweepy
    from datetime import datetime
    from pytz import timezone

    fmt = "%d-%b-%Y (%H:%M:%S)"
    
    #  Converting datetime object to string
    dateTimeObj = datetime.now(timezone('Europe/Berlin'))
    timestampStr = dateTimeObj.strftime(fmt) 
    print('Current Timestamp : ', timestampStr)


    consumer_key = 'p8vA8LqoiTb7j01fVp0tiyjTm'
    consumer_secret = 'OTvQbJv7lAeliqtIDnGAEXBBRH9pvyx8bNd5S93c3tw5Qc2VKp' 
    access_token = '1167718248407805953-wmIXyICvtlTUiOfiOl4nf79RCvGEnM' 
    access_token_secret = 'gm6kxqNnE5VHTvg4ENna8bavDN0BQokIa6b60SN9E97tt' 

    box = []

    # Define bounding box over the regio
    params = {
        'lamin': 51.45,   # min latitude
        'lamax': 52.05,   # max latitude
        'lomin': 3.5,     # min longitude
        'lomax': 4.7      # max longitude
    }

    response = requests.get("https://opensky-network.org/api/states/all", params=params)

    if response.status_code == 200:
        data = response.json()
        states = data.get("states", [])
        print(f"Found {len(states)} aircraft over the Regio")

        for s in states:
            box.append(s[0])
            hex = s[0] if s[0] else "N/A"
            callsign = s[1].strip() if s[1] else "N/A"
            lat = s[6] if s[6] else "N/A"
            lon = s[5] if s[5] else "N/A"
            altitude = s[7] if s[7] else "N/A"
            velocity = s[9] if s[9] else "N/A"
            print(f"{hex} - {callsign} - {lat} {lon} - Alt: {altitude} mtr - Speed: {velocity} m/s")


    else:
        print("Failed to fetch data:", response.status_code)

    def OAuth():
         try:
             auth = tweepy.OAuthHandler(consumer_key, consumer_secret) 
             auth.set_access_token(access_token, access_token_secret)
             return auth
         
         except Exception as e:
             return None


    def my_function(heli):
        dict = {'484a91' : 'ZXP01', '484a92' : 'ZXP02', '484a93' : 'ZXP03', '484a94' : 'ZXP04', '484a95' : 'ZXP05', '484a96' : 'ZXP06', '485b2f' : 'ZXP24', '484ac1' : 'ZXP25', '484ac0' : 'ZXP26', '485920' : 'Regeringsvliegtuig', 'ADFDF9' : 'Air Force 1', '000000' : 'TEST'}
        txt = timestampStr + "\n \n" + dict[heli] + " boven de regio"+ "\n \n"
        print(txt)
        oauth = OAuth()
        api = tweepy.API(oauth)
        api.update_status(txt)
        print('A tweet is posted')
    
    

    #list=['484A91', '484A92', '484A93', '484A94', '484A95', '484A96', '485B2F', '484AC0', '484AC1', '485920', '000000']

    box.append('000000')

    for heli in box:
        if heli == "484a91" or heli == "484a92" or heli == "484a93" or heli == "484a94" or heli == "484a95" or heli == "484a96" or heli == "485b2f" or heli == "484ac0" or heli == "484ac1" or heli == "485920" or heli == "ADFDF9" or heli == "000000":
            my_function(heli)
            #print("heli boven de regio") #print(timestampStr, heli) #heli, end = '\n'


    
    
 
    data = {} #curly braces are used to define a dictionary
    i = 0
    for i, elem in enumerate(box):
        data[i] = elem
    
    data[i+1] = len(box) #add key/value pair aantal indices/len(box)   to dictionary data
    data[i+2] = timestampStr #add key/value pair


    
    return data
