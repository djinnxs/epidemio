import streamlit as st
import folium 
from streamlit_folium import st_folium

# Configurar la página
st.set_page_config(page_title="Mapa Satelital de Argentina", page_icon=":satellite:", layout="wide")

# Crear el mapa base centrado en Argentina con vista satelital
m = folium.Map(location=[-38.416097, -63.616672], zoom_start=4, tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', attr='Esri')

# Añadir capa de fronteras y divisiones políticas
folium.TileLayer(
    tiles='https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',
    attr='Esri',
    name='Divisiones Políticas',
    overlay=True
).add_to(m)

# Añadir control de capas
folium.LayerControl().add_to(m)

# Mostrar el mapa en Streamlit
st_folium(m, width=800, height=600)