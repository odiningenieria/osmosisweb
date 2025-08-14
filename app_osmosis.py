import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime


def render_home():
    """Renderiza la sección de inicio de la aplicación."""
    st.header("🚀 ¡Bienvenido a la APP Streamlit!")
    st.write("Esta es una aplicación simple creada con Streamlit.")
    
    # Crear contenedores para mejor organización
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌟 Características")
            # Mostrar las características principales de la aplicación
            st.write("✅ Interfaz intuitiva")
            st.write("✅ Gráficos interactivos")
            st.write("✅ Análisis de datos")
            st.write("✅ Calculadora integrada")
            st.write("✅ Calculadora de ósmosis inversa")
        
        with col2:
            st.subheader("⚙️ Información del sistema")
            # Mostrar la fecha y hora actual del sistema
            st.info(f"📅 Fecha actual: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
            # Mostrar el estado de la aplicación
            st.success("✅ Aplicación funcionando correctamente")
    
    # Agregar un poco de espacio
    st.markdown("---")
    st.write("Seleccione una opción en la barra lateral para comenzar a explorar las diferentes secciones de la aplicación.")


def render_data_analysis():
    """Renderiza la sección de análisis de datos."""
    st.header("📊 Análisis de Datos")
    
    st.markdown("""
    En esta sección puedes generar datos aleatorios para análisis.
    Haz clic en el botón para crear un conjunto de datos de ejemplo.
    """)
    
    # Generar datos de ejemplo
    if st.button("🔄 Generar datos aleatorios"):
        try:
            # Generar datos de ejemplo aleatorios
            data = {
                'Nombre': [f'Producto {i}' for i in range(1, 11)],
                'Ventas': np.random.randint(100, 1000, 10),
                'Precio': np.random.uniform(10, 100, 10).round(2),
                'Categoría': np.random.choice(['A', 'B', 'C'], 10)
            }
            df = pd.DataFrame(data)
            
            # Crear contenedores para mejor organización
            with st.container():
                st.subheader("📋 Tabla de datos")
                # Mostrar los datos en una tabla con resaltado de valores máximos
                st.dataframe(df.style.highlight_max(axis=0))
            
            # Agregar un poco de espacio
            st.markdown("---")
            
            with st.container():
                st.subheader("📈 Estadísticas")
                col1, col2, col3 = st.columns(3)
                with col1:
                    # Calcular y mostrar el total de ventas
                    st.metric("💰 Total Ventas", f"{df['Ventas'].sum():,}")
                with col2:
                    # Calcular y mostrar el precio promedio
                    st.metric("💵 Precio Promedio", f"${df['Precio'].mean():.2f}")
                with col3:
                    # Mostrar el número de productos
                    st.metric("📦 Productos", len(df))
        except Exception as e:
            st.error(f"❌ Error al generar datos: {str(e)}")


def render_charts():
    """Renderiza la sección de gráficos."""
    st.header("📈 Visualizaciones")
    
    st.markdown("""
    En esta sección puedes explorar diferentes tipos de gráficos.
    Los datos se generan aleatoriamente cada vez que se carga la página.
    """)
    
    # Crear contenedores para mejor organización
    with st.container():
        try:
            # Datos para gráficos
            # Generar valores de x entre 0 y 10
            x = np.linspace(0, 10, 100)
            # Calcular valores de seno y coseno para los valores de x
            y1 = np.sin(x)
            y2 = np.cos(x)
            
            # Gráfico de líneas
            st.subheader("📊 Gráfico de funciones trigonométricas")
            # Crear un DataFrame con los datos
            chart_data = pd.DataFrame({
                'x': x,
                'sin(x)': y1,
                'cos(x)': y2
            })
            # Mostrar el gráfico de líneas
            st.line_chart(chart_data.set_index('x'))
        except Exception as e:
            st.error(f"❌ Error al generar el gráfico de líneas: {str(e)}")
    
    # Agregar un poco de espacio
    st.markdown("---")
    
    with st.container():
        try:
            # Gráfico de barras
            st.subheader("📊 Gráfico de barras interactivo")
            # Definir categorías y generar valores aleatorios para las barras
            categorias = ['A', 'B', 'C', 'D', 'E']
            valores = np.random.randint(10, 100, 5)
            
            # Crear el gráfico de barras con Plotly
            fig = px.bar(x=categorias, y=valores, title="Ventas por Categoría")
            # Mostrar el gráfico
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"❌ Error al generar el gráfico de barras: {str(e)}")


def render_calculator():
    """Renderiza la calculadora simple."""
    st.header("🧮 Calculadora Simple")
    
    st.markdown("""
    Esta calculadora te permite realizar operaciones matemáticas básicas.
    Ingresa dos números y selecciona la operación que deseas realizar.
    """)
    
    # Crear contenedores para mejor organización
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔢 Entradas")
            num1 = st.number_input("Primer número:", value=0.0, format="%.2f")
            num2 = st.number_input("Segundo número:", value=0.0, format="%.2f")
            
        with col2:
            st.subheader("⚙️ Operación")
            operacion = st.selectbox("Selecciona una operación:", ["+", "-", "*", "/"])
            
            if st.button("🔢 Calcular"):
                try:
                    # Realizar la operación seleccionada
                    if operacion == "+":
                        # Suma
                        resultado = num1 + num2
                    elif operacion == "-":
                        # Resta
                        resultado = num1 - num2
                    elif operacion == "*":
                        # Multiplicación
                        resultado = num1 * num2
                    elif operacion == "/":
                        # División
                        if num2 != 0:
                            resultado = num1 / num2
                        else:
                            resultado = "Error: División por cero"
                    else:
                        resultado = "Operación no válida"
                    
                    st.success(f"✅ Resultado: {resultado}")
                except Exception as e:
                    st.error(f"❌ Error en el cálculo: {str(e)}")


def render_ro_plant():
    """Renderiza la calculadora de planta de ósmosis inversa."""
    st.header("💧 Reverse Osmosis Plant Calculator")
    
    st.markdown("""
    Esta calculadora permite determinar los parámetros clave de una planta de ósmosis inversa.
    Ingrese los datos de operación para calcular la eficiencia y otros indicadores importantes.
    """)
    
    # Crear contenedores para mejor organización
    with st.container():
        # Input parameters
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📥 Parámetros de Entrada")
            feed_flow = st.number_input("Flujo de alimentación (m³/h):", value=100.0, min_value=0.0, max_value=10000.0, step=10.0, format="%.1f")
            permeate_flow = st.number_input("Flujo de permeado (m³/h):", value=75.0, min_value=0.0, max_value=10000.0, step=10.0, format="%.1f")
            feed_concentration = st.number_input("Concentración de alimentación (ppm):", value=2000.0, min_value=0.0, max_value=100000.0, step=100.0, format="%.1f")
            permeate_concentration = st.number_input("Concentración de permeado (ppm):", value=50.0, min_value=0.0, max_value=10000.0, step=10.0, format="%.1f")
            operating_pressure = st.number_input("Presión de operación (bar):", value=15.0, min_value=0.0, max_value=100.0, step=1.0, format="%.1f")
        
        with col2:
            st.subheader("🔧 Parámetros de la Membrana")
            membrane_area = st.number_input("Área de membrana (m²):", value=50.0, min_value=0.0, max_value=1000.0, step=5.0, format="%.1f")
            membrane_flux = st.number_input("Flujo de diseño de la membrana (L/m²·h):", value=25.0, min_value=0.0, max_value=1000.0, step=5.0, format="%.1f")
    
    # Perform calculations
    if st.button("📊 Calcular Parámetros RO"):
        if feed_flow > 0:
            # Validar que el flujo de permeado no sea mayor que el flujo de alimentación
            if permeate_flow > feed_flow:
                st.error("❌ El flujo de permeado no puede ser mayor que el flujo de alimentación.")
                return
                
            try:
                # Basic RO calculations
                # Cálculo de la recuperación de agua: (permeado / alimentación) * 100
                water_recovery = (permeate_flow / feed_flow) * 100
                
                # Cálculo del rechazo de sal: ((alimentación - permeado) / alimentación) * 100
                salt_rejection = ((feed_concentration - permeate_concentration) / feed_concentration) * 100 if feed_concentration > 0 else 0
                
                # Cálculo del flujo de concentrado: alimentación - permeado
                concentrate_flow = feed_flow - permeate_flow
                
                # Evitar división por cero
                concentrate_concentration = 0
                if concentrate_flow > 0:
                    # Cálculo de la concentración de concentrado:
                    # (alimentación * concentración de alimentación - permeado * concentración de permeado) / flujo de concentrado
                    concentrate_concentration = (feed_flow * feed_concentration - permeate_flow * permeate_concentration) / concentrate_flow
                
                # Cálculo del factor de concentración: alimentación / permeado
                concentration_factor = feed_flow / concentrate_flow if concentrate_flow > 0 else 0
                
                # Membrane performance calculations
                # Cálculo del flujo actual de la membrana: (permeado * 1000) / área de membrana
                # Convertimos de m³/h a L/m²/h
                actual_flux = (permeate_flow * 1000) / membrane_area if membrane_area > 0 else 0
                
                # Cálculo de la utilización del flujo: (flujo actual / flujo de diseño) * 100
                flux_utilization = (actual_flux / membrane_flux) * 100 if membrane_flux > 0 else 0
                
                # Agregar un poco de espacio
                st.markdown("---")
                
                # Display results
                st.subheader("📈 Resultados del Cálculo")
                
                # Crear contenedores para mejor organización de resultados
                with st.container():
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric("💧 Recuperación de Agua", f"{water_recovery:.1f} %")
                        st.metric("🧂 Rechazo de Sal", f"{salt_rejection:.1f} %")
                        st.metric("🌊 Flujo de Concentrado", f"{concentrate_flow:.1f} m³/h")
                        st.metric("🔬 Concentración de Concentrado", f"{concentrate_concentration:.0f} ppm")
                    
                    with col2:
                        st.metric("🌀 Flujo Actual de Membrana", f"{actual_flux:.1f} L/m²·h")
                        st.metric("📊 Utilización del Flujo", f"{flux_utilization:.1f} %")
                        st.metric("⚙️ Presión de Operación", f"{operating_pressure:.1f} bar")
                        st.metric("📈 Factor de Concentración", f"{concentration_factor:.2f}")
                        
                # Performance indicators
                st.subheader("📊 Indicadores de Desempeño")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if water_recovery >= 75:
                        st.success("✅ Alta recuperación de agua")
                    elif water_recovery >= 50:
                        st.warning("⚠️ Recuperación de agua moderada")
                    else:
                        st.error("❌ Baja recuperación de agua")
                        
                with col2:
                    if salt_rejection >= 95:
                        st.success("✅ Alto rechazo de sal")
                    elif salt_rejection >= 90:
                        st.warning("⚠️ Rechazo de sal moderado")
                    else:
                        st.error("❌ Bajo rechazo de sal")
                        
                with col3:
                    if flux_utilization <= 100:
                        st.success("✅ Flujo de membrana dentro del rango")
                    else:
                        st.warning("⚠️ Flujo de membrana por encima del diseño")
                        
            except Exception as e:
                st.error(f"❌ Error en los cálculos: {str(e)}")
            
            # Agregar un poco de espacio
            st.markdown("---")
            
            # Sección de recomendaciones
            with st.container():
                st.subheader("💡 Recomendaciones")
                
                # Recomendaciones basadas en los resultados
                recomendaciones = []
                
                if water_recovery < 50:
                    recomendaciones.append("🔹 La recuperación de agua es baja. Considere revisar la presión de operación o la temperatura del agua.")
                elif water_recovery > 75:
                    recomendaciones.append("🔹 La recuperación de agua es alta. Verifique que no se esté comprometiendo la calidad del permeado.")
                
                if salt_rejection < 90:
                    recomendaciones.append("🔹 El rechazo de sal es bajo. Podría ser necesario reemplazar las membranas o revisar el sistema de limpieza.")
                
                if flux_utilization > 100:
                    recomendaciones.append("🔹 La utilización del flujo excede el 100%. Considere aumentar el área de membrana o reducir la carga.")
                elif flux_utilization < 50:
                    recomendaciones.append("🔹 La utilización del flujo es baja. Podría haber exceso de capacidad en el sistema.")
                
                if not recomendaciones:
                    st.info("✅ El sistema está operando dentro de los parámetros normales.")
                else:
                    for rec in recomendaciones:
                        st.info(rec)
        else:
            st.error("❌ Por favor ingrese un flujo de alimentación válido mayor que cero.")
    
    # Agregar un poco de espacio
    st.markdown("---")
    
    # Sección de gráficos
    with st.container():
        st.subheader("📊 Gráficos de Desempeño")
        
        # Crear un DataFrame con los resultados para graficar
        try:
            chart_data = pd.DataFrame({
                'Parámetro': ['Recuperación de Agua', 'Rechazo de Sal', 'Utilización del Flujo'],
                'Valor': [water_recovery, salt_rejection, flux_utilization]
            })
            
            # Crear un gráfico de barras con los resultados
            fig = px.bar(chart_data, x='Parámetro', y='Valor',
                         title='Indicadores de Desempeño de la Planta RO',
                         color='Parámetro',
                         color_discrete_map={
                             'Recuperación de Agua': '#1f77b4',
                             'Rechazo de Sal': '#ff7f0e',
                             'Utilización del Flujo': '#2ca02c'
                         })
            fig.update_yaxes(title_text="Valor (%)")
            st.plotly_chart(fig, use_container_width=True)
        except:
            st.warning("⚠️ No se pueden mostrar los gráficos hasta que se realicen los cálculos.")


def render_information():
    """Renderiza la sección de información de la aplicación."""
    st.header("ℹ️ Información de la Aplicación")
    
    # Crear contenedores para mejor organización
    with st.container():
        st.markdown("""
        ### 🚀 Acerca de esta aplicación
        
        Esta es una aplicación web simple creada con **Streamlit**, un framework de Python
        que permite crear aplicaciones web interactivas de manera rápida y sencilla.
        """)
    
    # Agregar un poco de espacio
    st.markdown("---")
    
    with st.container():
        st.subheader("🔧 Tecnologías utilizadas")
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("🐍 **Streamlit**: Framework principal")
            st.write("📊 **Pandas**: Manipulación de datos")
        
        with col2:
            st.write("🔢 **NumPy**: Cálculos numéricos")
            st.write("📈 **Plotly**: Gráficos interactivos")
    
    # Agregar un poco de espacio
    st.markdown("---")
    
    with st.container():
        st.subheader("🌟 Funcionalidades")
        st.markdown("""
        1. **Inicio**: Página de bienvenida
        2. **Datos**: Generación y análisis de datos
        3. **Gráficos**: Visualizaciones interactivas
        4. **Calculadora**: Operaciones matemáticas básicas
        5. **RO Plant**: Calculadora de ósmosis inversa
        6. **Información**: Esta página
        """)
    
    # Agregar un poco de espacio
    st.markdown("---")
    
    with st.container():
        st.markdown("### 🎉 ¡Gracias por usar nuestra aplicación!")
        st.balloons()


def main():
    """Función principal que ejecuta la aplicación Streamlit."""
    # Configuración de la página
    st.set_page_config(
        page_title="APP con Streamlit",
        page_icon="🚀",
        layout="wide"
    )
    
    # Título principal
    st.title("🚀 APP Streamlit")
    st.markdown("---")
    
    # Sidebar
    st.sidebar.header("Navegación")
    # Crear un menú desplegable en la barra lateral para seleccionar la sección
    opcion = st.sidebar.selectbox(
        "Selecciona una sección:",
        ["Inicio", "Datos", "Gráficos", "Calculadora", "RO Plant", "Información"]
    )
    
    # Renderizar la sección seleccionada
    # Utilizar estructura if-elif para mostrar la sección correspondiente
    if opcion == "Inicio":
        render_home()
    elif opcion == "Datos":
        render_data_analysis()
    elif opcion == "Gráficos":
        render_charts()
    elif opcion == "Calculadora":
        render_calculator()
    elif opcion == "RO Plant":
        render_ro_plant()
    elif opcion == "Información":
        render_information()
    
    # Footer
    st.markdown("---")
    st.markdown("Creado con ❤️ usando Streamlit")


if __name__ == "__main__":
    main()
