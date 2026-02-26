import streamlit as st
import pandas as pd
import plotly.express as px
import pycountry

df = pd.read_csv('happy.csv')

label_to_column = {
    col.replace('_',' ').title(): col
    for col in df.columns
    if col not in ('country')
}

topics = label_to_column.keys()

st.title("Happiness Worldwide")


# Scatter Plot

x_variable = st.selectbox('Select data for the x-axis', topics)
y_variable = st.selectbox('Select data for the y-axis', topics)

x_data = label_to_column[x_variable]
y_data = label_to_column[y_variable]

st.subheader(f'{x_variable} vs. {y_variable}')

figure = px.scatter(data_frame=df, x=x_data, y=y_data, hover_name='country')
st.plotly_chart(figure)


# World Map

st.subheader('World map rankings for...')

def country_to_iso(name):
    try:
        return pycountry.countries.lookup(name).alpha_3
    except:
        return None

fixes = {
    'United States': 'USA',
    'South Korea': 'KOR',
    'North Korea': 'PRK',
    'Russia': 'RUS',
    'Iran': 'IRN',
    'Venezuela': 'VEN',
    'Bolivia': 'BOL',
    'Tanzania': 'TZA'
}

map_variable = st.selectbox('Select data to display', topics)

df['iso_code'] = df['country'].apply(country_to_iso)
df['iso_code'] = df['iso_code'].fillna(df['country'].map(fixes))

map_fig = px.choropleth(
    data_frame=df,
    locations='iso_code',
    color=label_to_column[map_variable],
    hover_name='country',
    color_continuous_scale='Viridis'
)

st.plotly_chart(map_fig, use_container_width=True)