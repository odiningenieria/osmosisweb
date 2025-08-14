# Mi Aplicación Simple con Streamlit

Una aplicación web interactiva creada con Streamlit que incluye múltiples funcionalidades.

## Características

- 🏠 **Inicio**: Página de bienvenida con información general
- 📊 **Datos**: Generación y análisis de datos aleatorios
- 📈 **Gráficos**: Visualizaciones interactivas con Plotly
- 🧮 **Calculadora**: Operaciones matemáticas básicas
- 💧 **RO Plant**: Calculadora de ósmosis inversa con recomendaciones y gráficos
- ℹ️ **Información**: Detalles sobre la aplicación

## Instalación

1. Navega al directorio del proyecto:
```bash
cd streamlit_app
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecución

Para ejecutar la aplicación:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## Tecnologías utilizadas

- **Streamlit**: Framework principal para la aplicación web
- **Pandas**: Manipulación y análisis de datos
- **NumPy**: Cálculos numéricos
- **Plotly**: Gráficos interactivos

## Funcionalidades de la Calculadora RO Plant

La sección de ósmosis inversa incluye:

- 🧮 Cálculos avanzados de parámetros de ósmosis inversa
- 📊 Visualización gráfica de indicadores de desempeño
- 💡 Recomendaciones basadas en los resultados
- 📈 Factor de concentración y otros parámetros clave

Los parámetros calculados incluyen:

- Recuperación de agua
- Rechazo de sal
- Flujo de concentrado
- Concentración de concentrado
- Flujo actual de membrana
- Utilización del flujo
- Factor de concentración

## Estructura del proyecto

```
streamlit_app/
├── app.py              # Aplicación principal
├── requirements.txt    # Dependencias
└── README.md          # Este archivo
