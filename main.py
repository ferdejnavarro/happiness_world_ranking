import streamlit as st
import pandas as pd
import plotly.express as px
import pycountry

def country_to_iso(name):
    try:
        return pycountry.countries.lookup(name).alpha_3
    except:
        return None

df = pd.read_csv('happy.csv')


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

df['iso_code'] = df['country'].apply(country_to_iso)
df['iso_code'] = df['iso_code'].fillna(df['country'].map(fixes))


print(df['happiness'].squeeze())

st.title("Happiness Worldwide")

topics = ('GDP', 'Happiness', 'Generosity', 'Corruption', 'Life Expectancy')

x_variable = st.selectbox('Select data for the x-axis', topics)
y_variable = st.selectbox('Select data for the y-axis', topics)


st.subheader(f'{x_variable} v.s. {y_variable}')

x_data = df[x_variable.lower().replace(' ', '_')]
y_data = df[y_variable.lower().replace(' ', '_')]

figure = px.scatter(data_frame=df, x=x_data, y=y_data, hover_name='country')
st.plotly_chart(figure)

st.subheader('World map rankings for...')

map_variable = st.selectbox('Select data to display', topics)

map_fig = px.choropleth(
    data_frame=df,
    locations='iso_code',
    color=map_variable.lower().replace(' ', '_'),
    hover_name='country',
    color_continuous_scale='Viridis'
)

st.plotly_chart(map_fig, use_container_width=True)