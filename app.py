import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# Título y encabezado principal de la aplicación
st.title("📱 Dashboard de Análisis de Ventas de iPhone")

st.header("Análisis Exploratorio de Datos")
st.write(
    "Selecciona las opciones a continuación para explorar la distribución por modelo, "
    "los precios o la relación entre el estado de la batería y el precio."
)

# Cargar los datos desde la carpeta data
iphone_data = pd.read_csv('data/iphone_sales.csv')

# Casillas de verificación para construir los gráficos
build_models_bar = st.checkbox('Mostrar ventas por Modelo de iPhone')
build_histogram = st.checkbox('Mostrar histograma de precios')
build_scatter = st.checkbox('Mostrar gráfico de dispersión (Batería vs Precio)')

# 1. Lógica para el gráfico de barras por modelo
if build_models_bar:
    st.write('### Cantidad de Dispositivos por Modelo')
    
    # Conteo de registros por modelo
    model_counts = iphone_data['model'].value_counts().reset_index()
    model_counts.columns = ['model', 'count']
    
    # Crear gráfico de barras con Plotly
    fig_models = go.Figure(data=[go.Bar(
        x=model_counts['model'],
        y=model_counts['count'],
        text=model_counts['count'],
        textposition='auto'
    )])
    
    fig_models.update_layout(
        title_text='Distribución de Unidades por Modelo',
        xaxis_title='Modelo de iPhone',
        yaxis_title='Cantidad de Unidades',
        xaxis_tickangle=-45
    )
    
    st.plotly_chart(fig_models, use_container_width=True)

# 2. Lógica para el histograma de precios
if build_histogram:
    st.write('### Distribución de precios de los iPhones')
    
    fig_hist = go.Figure(data=[go.Histogram(x=iphone_data['price_usd'])])
    fig_hist.update_layout(
        title_text='Distribución de Precios (USD)',
        xaxis_title='Precio (USD)',
        yaxis_title='Cantidad de Celulares'
    )
    
    st.plotly_chart(fig_hist, use_container_width=True)

# 3. Lógica para el gráfico de dispersión
if build_scatter:
    st.write('### Relación entre Salud de Batería y Precio')
    
    fig_scatter = go.Figure(data=[go.Scatter(
        x=iphone_data['battery_health_pct'], 
        y=iphone_data['price_usd'], 
        mode='markers'
    )])
    fig_scatter.update_layout(
        title_text='Salud de Batería (%) vs. Precio (USD)',
        xaxis_title='Salud de Batería (%)',
        yaxis_title='Precio (USD)'
    )
    
    st.plotly_chart(fig_scatter, use_container_width=True)