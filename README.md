# Sprint-7-
Análisis de anuncios de coches en EE.UU. — Aplicación Web con Streamlit
Descripción del proyecto
Esta aplicación web fue desarrollada como parte del proyecto del Sprint 7 de TripleTen, con el objetivo de aplicar herramientas de desarrollo de software en un entorno real. Utiliza Streamlit para construir una interfaz interactiva que permite visualizar datos de anuncios de venta de coches en Estados Unidos.

El propósito principal es facilitar el análisis exploratorio de datos mediante visualizaciones dinámicas, ayudando a identificar patrones y tendencias relevantes en el conjunto de datos.

Funcionalidades principales
✅ Visualización de histograma: Muestra la distribución de valores en la columna odometer, permitiendo observar el kilometraje de los vehículos anunciados.

✅ Gráfico de dispersión: Representa la relación entre el precio (price) y el año del modelo (model_year) de los vehículos.

✅ Interactividad: El usuario puede activar cada gráfico mediante casillas de verificación (st.checkbox()), lo que permite una experiencia personalizada.

✅ Visualización con Plotly: Los gráficos son interactivos y responsivos, adaptándose al ancho del contenedor para una mejor experiencia.

Estructura del proyecto
├── README.md
├── app.py
├── vehicles_us.csv
├── requirements.txt
└── notebooks
    └── EDA.ipynb

Cómo ejecutar la aplicación
Instala las dependencias:
pip install -r requirements.txt
Ejecuta la aplicación:
streamlit run app.py

https://sprint-7-qv32.onrender.com