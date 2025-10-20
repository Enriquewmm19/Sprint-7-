import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Encabezado de la aplicación
st.header('Análisis interactivo de anuncios de coches en EE.UU.')

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

# Casilla de verificación para el histograma
show_histogram = st.checkbox('Mostrar histograma del odómetro')

if show_histogram:
    st.write('Histograma de la columna "odometer"')
    fig_hist = go.Figure(data=[go.Histogram(x=car_data['odometer'])])
    fig_hist.update_layout(title_text='Distribución del Odómetro')
    st.plotly_chart(fig_hist, use_container_width=True)

# Casilla de verificación para el gráfico de dispersión
show_scatter = st.checkbox('Mostrar gráfico de dispersión: Precio vs. Año del Modelo')

if show_scatter:
    st.write('Gráfico de dispersión entre "price" y "model_year"')
    fig_scatter = go.Figure(data=[go.Scatter(
        x=car_data['model_year'],
        y=car_data['price'],
        mode='markers',
        marker=dict(color='green', opacity=0.6)
    )])
    fig_scatter.update_layout(title_text='Precio vs. Año del Modelo')
    st.plotly_chart(fig_scatter, use_container_width=True)
