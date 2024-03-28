import requests
import pandas as pd

def generate_request(url, params={}):
    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.json()

def get_username(params={}):
    response = generate_request('https://randomuser.me/api', params)
    if response:
       user = response.get('results')[0]
       return user.get('name').get('first')
    return ''

def import_FileFromExcel(file,sheet_name):
    df = None
    df = pd.read_excel(file,sheet_name)
    values = df.values
    return values

def get_record_value(value,long):
        long_value = len(value)
        if long_value == long:
            return value
        elif long_value < long:
            return value.zfill(long)
        else:
            return "Ha ocurrido un error, la longitud del dato supera lo permitido"
        
def get_record_string(value,long):
        text = ""
        long_value = len(value)
        if long_value == long:
            return value
        elif long_value < long:
            cant = long-long_value
            for i in range(cant):
                text = text+" "
            return value+text
        else:
            return "Ha ocurrido un error, la longitud del dato"+value+"supera lo permitido"