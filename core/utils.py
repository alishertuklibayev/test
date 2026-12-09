import requests

def valyutalar(lst):   # ['rub', 'eur', 'usd']
    url = 'https://cbu.uz/uz/arkhiv-kursov-valyut/json/'
    response = requests.get(url).json()
    natija = [x for x in response if x['Ccy'].lower() in lst]

    return natija



