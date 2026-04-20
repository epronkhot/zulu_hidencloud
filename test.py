def parser():
    import requests
    import time
    from datetime import datetime
    from pytz import timezone
    from geopy.geocoders import Nominatim

    fmt = "%d-%b-%Y (%H:%M:%S)"
    
    #  Converting datetime object to string
    dateTimeObj = datetime.now(timezone('Europe/Berlin'))
    timestampStr = dateTimeObj.strftime(fmt) 
    print('Current Timestamp : ', timestampStr)
    
    

 

    
    #  Define bounding box over the regio
    params = {
    'lamin': 51.75,   # min latitude
    'lamax': 52.05,   # max latitude
    'lomin': 3.5,     # min longitude
    'lomax': 4.7      # max longitude
    }

    
  

     

    airplanes = [] #list of triples (hex, lat, lon)

    response = requests.get("https://opensky-network.org/api/states/all", params=params)

    if response.status_code == 200:
        data = response.json()
        states = data.get("states", [])
        # print(f"Found {len(states)} aircraft over the Regio")
        if states is not None:
            print(f"Found {len(states)} aircraft over the Regio")
            for s in states:
                airplanes.append((s[0],s[6],s[5]))
                hex = s[0] if s[0] else "N/A"
                callsign = s[1].strip() if s[1] else "N/A"
                lat = s[6] if s[6] else "N/A"
                lon = s[5] if s[5] else "N/A"
                altitude = s[7] if s[7] else "N/A"
                velocity = s[9] if s[9] else "N/A"
                print(f"{hex} - {callsign} - {lat} {lon} - Alt: {altitude} mtr - Speed: {velocity} m/s")
        else:
            print("No aircraft data found in 'states'")
    else:
        print("Failed to fetch data:", response.status_code)
    


    

    def get_city_suburb(lat, lon): # The function returns a dictionarY
            geolocator = Nominatim(user_agent="my_app")
            location = geolocator.reverse((lat, lon), language="en")
            addr = location.raw.get("address", {})
            return {
                "city": addr.get("city") or addr.get("town") or addr.get("village"),
                "suburb": addr.get("suburb")
            }




    def my_function(heli, lat, lon):
        dict = {'484a91' : 'ZXP01', '484a92' : 'ZXP02', '484a93' : 'ZXP03', '484a94' : 'ZXP04', '484a95' : 'ZXP05', '484a96' : 'ZXP06', '485b2f' : 'ZXP24', '484ac1' : 'ZXP25', '484ac0' : 'ZXP26', '485920' : 'Regeringsvliegtuig', 'adfdf9' : 'Air Force 1', '48605c' : 'LFL2'}
        
        location = get_city_suburb(lat, lon)

        txt = (
        timestampStr + "\n \n" +
        str(dict.get(heli, "")) +
        " boven " +
        str(location.get("city") or "de regio") +
        " " +
        str(location.get("suburb") or "") +
        "\n \n"
        )
        
        #txt = timestampStr + "\n \n" + dict[heli] + " boven " + location["city"] + ", " + location["suburb"] + "\n \n"
        print(txt)

        base_url = "https://api.telegram.org/bot8602480920:AAGsjeuz20rDytbYDTGKqztLWuSWqROkteo/sendMessage"

        message = txt

        #parameters = {'chat_id': '-5160623874', 'text': message} 
        #response = requests.get(base_url, data = parameters)
        #print(response.text)
    


    #list=['484A91', '484A92', '484A93', '484A94', '484A95', '484A96', '485B2F', '484AC0', '484AC1', '485920', '000000']

    # box.append('000000')

    for heli, lat, lon in airplanes: # find the right callsign and goto tweet-function
        if heli == "484a91" or heli == "484a92" or heli == "484a93" or heli == "484a94" or heli == "484a95" or heli == "484a96" or heli == "485b2f" or heli == "484ac0" or heli == "484ac1" or heli == "485920" or heli == "adfdf9" or heli == "48605c":
            my_function(heli, lat, lon)
            #print("heli boven de regio") #print(timestampStr, heli) #heli, end = '\n'


    return