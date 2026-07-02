import streamlit as st
import pandas as pd
from api_client import obtener_clima

st.set_page_config(
    page_title="API CLIMA",
    page_icon="🌤️",
    layout="wide"
)

st.title("API DEL CLIMA - Jose Luis Dominguez")
st.write("Esta aplicación permite consultar el clima actual utilizando la API pública Open-Meteo.")

menu = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Consultar Clima"
    ]
)

# Coordenadas de ciudades
ciudades = {
    "Tegucigalpa": (14.0723, -87.1921),
    "San Pedro Sula": (15.5007, -88.0338),
    "La Ceiba": (15.7703, -86.7919),
    "Comayagua": (14.4514, -87.6376),
    "Choluteca": (13.3017, -87.1908)
}

# ---------------- INICIO ----------------
if menu == "Inicio":
    st.header("Bienvenido")
    st.write("Esta aplicación consulta información del clima mediante una API pública.")

    st.info("Seleccione 'Consultar Clima' en el menú lateral para comenzar.")

elif menu == "Consultar Clima":
    st.header("🌤️ Consultar Clima")
    st.write("API utilizada:")
    st.code("https://api.open-meteo.com/v1/forecast")

    ciudad = st.selectbox(
        "Seleccione una ciudad",
        list(ciudades.keys())
    )

    if st.button("Consultar Clima"):
        latitud, longitud = ciudades[ciudad]
        datos = obtener_clima(latitud, longitud)

        if datos:
            clima = datos["current"]
            st.success(f"Clima actual en {ciudad}")
            col1, col2, col3 = st.columns(3)
            col1.metric(
                "Temperatura",
                f"{clima['temperature_2m']} °C"
            )

            col2.metric(
                "Humedad",
                f"{clima['relative_humidity_2m']} %"
            )

            col3.metric(
                "Viento",
                f"{clima['wind_speed_10m']} km/h"
            )

            st.divider()
            st.subheader("Tabla de datos")
            df = pd.DataFrame([{
                "Ciudad": ciudad,
                "Temperatura (°C)": clima["temperature_2m"],
                "Humedad (%)": clima["relative_humidity_2m"],
                "Viento (km/h)": clima["wind_speed_10m"],
                "Hora": clima["time"]
            }])

            st.dataframe(df, use_container_width=True)
        else:
            st.error("No fue posible obtener la información del clima.")