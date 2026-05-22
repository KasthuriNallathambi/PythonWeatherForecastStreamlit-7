import streamlit as st
import plotly.express as px
import pandas as pd
from streamlit import plotly_chart

st.title("Insearch of Happiness")

df = pd.read_csv('happy.csv')
values =df.columns.values.tolist()

x_axis_label=st.selectbox("Select the data for X-axis",options=values)
y_axis_label=st.selectbox("Select the data for Y-axis",options=values)
st.subheader(f"{x_axis_label} and {y_axis_label}")
x_axis=df[f'{x_axis_label}'].tolist()
y_axis=df[f'{y_axis_label}'].tolist()


figure=px.scatter(data_frame=df,x=x_axis,y=y_axis,labels={"x":f"{x_axis_label}","y":f"{y_axis_label}"})
st.plotly_chart(figure)