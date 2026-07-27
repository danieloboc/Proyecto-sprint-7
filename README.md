# Proyecto-sprint-7
Proyecto del Sprint 7 de TripleTen sobre ventas de celulares

# 📱 Dashboard de Análisis de Ventas de iPhone

¡Bienvenido al repositorio oficial del **Dashboard de Análisis de Ventas de iPhone**! Esta aplicación web interactiva fue diseñada para explorar, analizar y visualizar de manera dinámica las tendencias de mercado, precios, distribución por modelo y métricas clave de dispositivos iPhone a partir de datos de ventas.

> "Transformando datos de mercado móvil en insights interactivos para la toma de decisiones."

---

## 🚀 Características Principales

* 📊 **Análisis por Modelo:** Visualización de la cantidad de unidades vendidas clasificadas por versión de iPhone mediante gráficos de barras interactivos.
* 💰 **Distribución de Precios:** Histograma dinámico para examinar los rangos de precios en USD (`price_usd`).
* 🔋 **Salud de Batería vs. Precio:** Gráfico de dispersión (*Scatter plot*) que analiza la correlación entre la degradación de la batería (`battery_health_pct`) y el precio final del dispositivo.
* ⚙️ **Interactividad Dinámica:** Filtros y casillas de verificación en tiempo real impulsados por Streamlit y Plotly.

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje de Programación:** Python 3.13
* **Análisis de Datos:** Pandas
* **Visualización Interactiva:** Plotly Graph Objects
* **Despliegue de Aplicación Web:** Streamlit
* **Entorno de Desarrollo:** Visual Studio Code & Jupyter Notebooks
* **Control de Versiones:** Git & GitHub

---

## 📁 Estructura del Proyecto

```text
PROYECTO-SPRINT-7/
├── data/
│   └── iphone_sales.csv      # Dataset principal con datos de ventas
├── notebooks/
│   └── EDA.ipynb             # Análisis Exploratorio de Datos en Jupyter
├── prompts/
│   ├── prompt_app.txt        # Prompt utilizado para estructurar app.py
│   ├── prompt_datos.txt      # Prompt para el procesamiento y análisis del dataset
│   └── prompt_readme.txt     # Prompt utilizado para redactar esta documentación
├── app.py                    # Aplicación web interactiva de Streamlit
├── requirements.txt          # Lista de librerías y dependencias
└── README.md                 # Documentación principal del proyecto