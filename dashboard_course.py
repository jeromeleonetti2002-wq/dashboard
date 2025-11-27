import streamlit as st 
import pandas as pd 
# import requests library
import requests
import json
# import plotting library
import matplotlib
import matplotlib.pyplot as plt
from datetime import date, datetime, timedelta

endpoint = 'https://apidatos.ree.es'

get_archives = '/en/datos/mercados/precios-mercados-tiempo-real'

headers = {'Accept': 'application/json',
           'Content-Type': 'application/json',
           'Host': 'apidatos.ree.es'}

params = {'start_date': '2021-11-01T00:00', 'end_date': '2021-11-02T00:00', 'time_trunc':'hour'}

response = requests.get(endpoint+get_archives, headers=headers, params=params)

print(response.status_code)

data = pd.DataFrame.from_dict(response.json()['included'][1],orient='index')

st.title('My first app')
st.write('welcome. This is the st.write() function')

st.dataframe(data.iloc[0:5])