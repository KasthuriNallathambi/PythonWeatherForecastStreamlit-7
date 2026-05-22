import streamlit as st
import plotly.express as px
import requests
from streamlit import plotly_chart
import dotenv
import os
dotenv.load_dotenv()
API_KEY = os.getenv("API_KEY")

#API_KEY="443de7ecd3a5210110ad6a159cd49995"

st.title("Weather Forecast for the Next Days")

place = st.text_input("Place:")

url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
response = requests.get(url)
data = response.json()


days = st.slider("Forecast Days",min_value=0,max_value=5,help= "Select the number of days to forcast")
if days ==0:
    days =1
option = st.selectbox("Select data to view",("Sky","Temperature"))
st.subheader(f"{option} for the next {days} days in {place}")


kind =""
nvar = days*8
if place:
    try:
        filtered_data = data['list'][:nvar]
        if option=="Temperature":
            tempratures = [temp['main']['temp']/10 for temp in filtered_data]
            d = [dict['dt_txt'] for dict in filtered_data]
            print(tempratures,d)
            figure = px.line(x=d, y=tempratures, labels={"x": "date", "y": "temperature"})
            st.plotly_chart(figure)
        elif option =="Sky":
            filtered_data =[sky['weather'][0]['main'] for sky in filtered_data]
            fileimages = {"Clear":"images/clear.png","Clouds":"images/cloud.png",
                      "Rain":"images/rain.png","Snow":"images/sonw.png"}
            images = [fileimages[sky] for sky in filtered_data]

            st.image(images,width=115)

    except KeyError:
        st.write("Data not for the place that you entered")