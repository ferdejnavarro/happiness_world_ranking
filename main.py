import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('happy.csv')
print(df['happiness'].squeeze())

st.title("Happiness Worldwide")

topics = ('GDP', 'Happiness', 'Generosity', 'Corruption')

x_variable = st.selectbox('Select data for the x-axis', topics)
y_variable = st.selectbox('Select data for the y-axis', topics)


st.subheader(f'{x_variable} and {y_variable}')

x_data = df[x_variable.lower()]
y_data = df[y_variable.lower()]

figure = px.scatter(data_frame=df, x=x_data, y=y_data)
st.plotly_chart(figure)

