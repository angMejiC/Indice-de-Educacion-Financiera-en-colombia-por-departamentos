import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import scipy.stats as stats
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de la página
st.set_page_config(
    page_title="Análisis Educación Financiera vs Pobreza",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("📈 Análisis Avanzado: Educación Financiera vs Pobreza en Colombia")
st.markdown("---")

# Cargar datos
df = pd.read_csv("dataset_analitico_indice_pobreza.csv")

# Limpiar nombres de departamentos
df['Departamento'] = df['Departamento'].str.replace('"', '')

# ===== ANÁLISIS ESTADÍSTICO AVANZADO =====
# Calcular correlación
correlacion = df['Indice_Educacion_Financiera'].corr(df['Incidencia_Pobreza_2024'])

# Clasificar departamentos por quintiles
df['Quintil_Pobreza'] = pd.qcut(df['Incidencia_Pobreza_2024'], 5, labels=['Muy Bajo', 'Bajo', 'Medio', 'Alto', 'Muy Alto'])
df['Quintil_Indice'] = pd.qcut(df['Indice_Educacion_Financiera'], 5, labels=['Muy Bajo', 'Bajo', 'Medio', 'Alto', 'Muy Alto'])

# Calificar desempeño
def clasificar_desempenho(row):
    if row['Indice_Educacion_Financiera'] > 60 and row['Incidencia_Pobreza_2024'] < 25:
        return 'Alto Desempeño'
    elif row['Indice_Educacion_Financiera'] < 40 and row['Incidencia_Pobreza_2024'] > 50:
        return 'Bajo Desempeño'
    else:
        return 'Desempeño Medio'

df['Clasificacion'] = df.apply(clasificar_desempenho, axis=1)

# ===== SECCIÓN 1: INTRODUCCIÓN =====
st.header("🎯 Contexto del Análisis")

col1, col2 = st.columns([2, 1])

with col1:
    st.write("""
    **Objetivo:** Analizar la relación entre el índice de desarrollo y los niveles de pobreza monetaria 
    a nivel departamental en Colombia para 2024.
    
    **Metodología:**
    - Análisis correlacional entre índice de desarrollo y pobreza
    - Clustering departamental por desempeño
    - Identificación de outliers y patrones regionales
    - Análisis de brechas territoriales
    
    **Audiencia:** Instituciones públicas, investigadores y organizaciones de desarrollo territorial.
    """)

with col2:
    st.metric("Correlación Índice-Pobreza", f"{correlacion:.3f}")
    st.metric("Departamentos Analizados", len(df))
    st.metric("Rango Pobreza", f"{df['Incidencia_Pobreza_2024'].min():.1f}% - {df['Incidencia_Pobreza_2024'].max():.1f}%")

# ===== SECCIÓN 2: VISUALIZACIONES AVANZADAS =====
st.header("📊 Visualizaciones Avanzadas")

# ---- Gráfico 1: Mapa de Calor de Correlación ----
st.subheader("Mapa de Calor de Relaciones")

fig_heatmap = go.Figure(data=go.Heatmap(
    z=df[['Indice_Educacion_Financiera', 'Incidencia_Pobreza_2024']].T,
    x=df['Departamento'],
    y=['Indice_Educacion_Financiera', 'Pobreza (%)'],
    colorscale='RdYlBu_r',
    showscale=True
))

fig_heatmap.update_layout(
    title="Mapa de Calor: Índice vs Pobreza por Departamento",
    xaxis_title="Departamentos",
    yaxis_title="Variables",
    height=400
)

st.plotly_chart(fig_heatmap, use_container_width=True)

# ---- Gráfico 2: Scatter Plot con Análisis de Regresión ----
st.subheader("Análisis de Regresión y Correlación")

col3, col4 = st.columns([3, 1])

with col3:
    # Calcular línea de regresión
    z = np.polyfit(df['Indice_Educacion_Financiera'], df['Incidencia_Pobreza_2024'], 1)
    p = np.poly1d(z)
    
    fig_scatter = px.scatter(df, 
                           x='Indice_Educacion_Financiera',
                           y='Incidencia_Pobreza_2024',
                           size='Incidencia_Pobreza_2024',
                           color='Quintil_Pobreza',
                           hover_name='Departamento',
                           text='Departamento',
                           title='Relación: Índice de Desarrollo vs Pobreza',
                           labels={'Indice_Educacion_Financiera': 'Índice de Desarrollo',
                                  'Incidencia_Pobreza_2024': 'Pobreza (%)'})
    
    # Añadir línea de regresión
    fig_scatter.add_trace(go.Scatter(
        x=df['Indice_Educacion_Financiera'],
        y=p(df['Indice_Educacion_Financiera']),
        mode='lines',
        name='Línea de Regresión',
        line=dict(color='red', dash='dash')
    ))
    
    fig_scatter.update_traces(textposition='top center')
    st.plotly_chart(fig_scatter, use_container_width=True)

with col4:
    st.metric("Coeficiente Correlación", f"{correlacion:.3f}")
    st.metric("R² Ajustado", f"{(correlacion**2):.3f}")
    st.metric("Pendiente Regresión", f"{z[0]:.3f}")
    
    # Test de significancia
    r, p_value = stats.pearsonr(df['Indice_Educacion_Financiera'], df['Incidencia_Pobreza_2024'])
    st.metric("Valor-p", f"{p_value:.4f}")

# ---- Gráfico 3: Análisis de Distribución ----
st.subheader("Análisis de Distribuciones")

col5, col6 = st.columns(2)

with col5:
    # Histograma doble
    fig_hist = go.Figure()
    fig_hist.add_trace(go.Histogram(
        x=df['Indice_Educacion_Financiera'],
        name='Índice Desarrollo',
        opacity=0.7,
        nbinsx=15
    ))
    fig_hist.add_trace(go.Histogram(
        x=df['Indice_Educacion_Financiera'],
        name='Pobreza (%)',
        opacity=0.7,
        nbinsx=15
    ))
    
    fig_hist.update_layout(
        title="Distribución de Variables",
        xaxis_title="Valores",
        yaxis_title="Frecuencia",
        barmode='overlay'
    )
    st.plotly_chart(fig_hist, use_container_width=True)

with col6:
    # Box plots comparativos
    fig_box = go.Figure()
    fig_box.add_trace(go.Box(
        y=df['Indice_Educacion_Financiera'],
        name='Índice Desarrollo',
        boxpoints='all'
    ))
    fig_box.add_trace(go.Box(
        y=df['Incidencia_Pobreza_2024'],
        name='Pobreza (%)',
        boxpoints='all'
    ))
    
    fig_box.update_layout(
        title="Diagramas de Caja - Comparación de Distribuciones"
    )
    st.plotly_chart(fig_box, use_container_width=True)

# ===== SECCIÓN 3: ANÁLISIS TERRITORIAL AVANZADO =====
st.header("🏞️ Análisis Territorial Avanzado")

# ---- Gráfico 4: Matriz de Clasificación ----
st.subheader("Matriz de Clasificación Departamental")

# Crear matriz de desempeño
pivot_data = df.pivot_table(
    index='Quintil_Indice',
    columns='Quintil_Pobreza',
    values='Departamento',
    aggfunc='count',
    fill_value=0
)

fig_matrix = px.imshow(
    pivot_data,
    text_auto=True,
    aspect="auto",
    title="Matriz: Quintil Índice vs Quintil Pobreza",
    color_continuous_scale='Blues'
)

st.plotly_chart(fig_matrix, use_container_width=True)

# ---- Gráfico 5: Radar Chart para Top Departamentos ----
st.subheader("Perfil Comparativo - Departamentos Extremos")

# Seleccionar departamentos para comparar
top_departments = df.nlargest(3, 'Indice_Educacion_Financiera')
bottom_departments = df.nsmallest(3, 'Indice_Educacion_Financiera')
comparison_df = pd.concat([top_departments, bottom_departments])

# Normalizar datos para radar chart
scaler = StandardScaler()
radar_data = comparison_df[['Indice_Educacion_Financiera', 'Incidencia_Pobreza_2024']].copy()
radar_data_scaled = pd.DataFrame(
    scaler.fit_transform(radar_data),
    columns=['Índice Desarrollo', 'Pobreza'],
    index=comparison_df['Departamento']
)

# Crear radar chart
fig_radar = go.Figure()

for dept in radar_data_scaled.index:
    fig_radar.add_trace(go.Scatterpolar(
        r=radar_data_scaled.loc[dept].values,
        theta=radar_data_scaled.columns,
        fill='toself',
        name=dept
    ))

fig_radar.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[-2, 2]
        )),
    showlegend=True,
    title="Perfil Comparativo: Departamentos Extremos (Datos Estandarizados)"
)

st.plotly_chart(fig_radar, use_container_width=True)

# ===== SECCIÓN 4: ANÁLISIS ESTADÍSTICO DETALLADO =====
st.header("🔍 Análisis Estadístico Detallado")

col7, col8 = st.columns(2)

with col7:
    st.subheader("Estadísticas Descriptivas")
    
    stats_df = df[['Indice_Educacion_Financiera', 'Incidencia_Pobreza_2024']].describe()
    stats_df = stats_df.round(3)
    st.dataframe(stats_df)
    
    # Análisis de outliers usando IQR
    Q1_idx = df['Indice_Educacion_Financiera'].quantile(0.25)
    Q3_idx = df['Indice_Educacion_Financiera'].quantile(0.75)
    IQR_idx = Q3_idx - Q1_idx
    
    outliers_idx = df[
        (df['Indice_Educacion_Financiera'] < (Q1_idx - 1.5 * IQR_idx)) | 
        (df['Indice_Educacion_Financiera'] > (Q3_idx + 1.5 * IQR_idx))
    ]
    
    st.write(f"**Outliers en Índice:** {len(outliers_idx)} departamentos")

with col8:
    st.subheader("Análisis de Clusters Naturales")
    
    # Identificar clusters naturales
    high_performers = df[df['Clasificacion'] == 'Alto Desempeño']
    low_performers = df[df['Clasificacion'] == 'Bajo Desempeño']
    medium_performers = df[df['Clasificacion'] == 'Desempeño Medio']
    
    st.write(f"**Alto Desempeño:** {len(high_performers)} departamentos")
    st.write(f"**Desempeño Medio:** {len(medium_performers)} departamentos") 
    st.write(f"**Bajo Desempeño:** {len(low_performers)} departamentos")
    
    # Mostrar departamentos por cluster
    if len(low_performers) > 0:
        st.write("**Departamentos Bajo Desempeño:**")
        st.write(low_performers['Departamento'].tolist())

# ===== SECCIÓN 5: CONCLUSIONES Y RECOMENDACIONES =====
st.header("💡 Conclusiones y Recomendaciones Estratégicas")

# Análisis de brechas
brecha_pobreza = df['Incidencia_Pobreza_2024'].max() - df['Incidencia_Pobreza_2024'].min()
brecha_indice = df['Indice_Educacion_Financiera'].max() - df['Indice_Educacion_Financiera'].min()

col9, col10, col11 = st.columns(3)

with col9:
    st.metric("Brecha de Pobreza", f"{brecha_pobreza:.1f}%")
with col10:
    st.metric("Brecha de Índice", f"{brecha_indice:.1f} pts")
with col11:
    efficiency_ratio = df['Indice_Educacion_Financiera'].mean() / df['Incidencia_Pobreza_2024'].mean()
    st.metric("Eficiencia Promedio", f"{efficiency_ratio:.2f}")

st.subheader("Hallazgos Clave")
st.markdown(f"""
1. **Correlación Significativa:** Relación inversa entre índice de desarrollo y pobreza (r = {correlacion:.3f})
2. **Brechas Territoriales:** Diferencias de {brecha_pobreza:.1f}% en pobreza entre departamentos
3. **Outliers Identificados:** {len(outliers_idx)} departamentos con comportamiento atípico
4. **Clusters Naturales:** {len(high_performers)} departamentos de alto desempeño vs {len(low_performers)} de bajo desempeño
""")

st.subheader("Recomendaciones Estratégicas")
st.markdown("""
🎯 **Intervenciones Específicas por Cluster:**
- **Alto Desempeño:** Modelos de réplica y mejores prácticas
- **Bajo Desempeño:** Programas intensivos de desarrollo territorial
- **Desempeño Medio:** Optimización de recursos existentes

📊 **Seguimiento y Monitoreo:**
- Sistema de alertas tempranas para departamentos en riesgo
- Dashboard interactivo para seguimiento continuo
- Evaluación de impacto de intervenciones

🤝 **Coordinación Institucional:**
- Mesas técnicas regionales
- Transferencia de conocimiento entre departamentos
- Alianzas público-privadas para desarrollo territorial
""")

# ===== SECCIÓN 6: DATOS COMPLETOS =====
st.header("📋 Dataset Completo")

# Mostrar datos con formato
styled_df = df.style.background_gradient(
    subset=['Indice_Educacion_Financiera', 'Incidencia_Pobreza_2024'], 
    cmap='RdYlBu_r'
).format({
    'Indice_Educacion_Financiera': '{:.1f}',
    'Incidencia_Pobreza_2024': '{:.1f}%'
})

st.dataframe(styled_df, use_container_width=True)

# Botón de descarga
csv = df.to_csv(index=False)
st.download_button(
    label="📥 Descargar Dataset Completo",
    data=csv,
    file_name="analisis_pobreza_desarrollo_colombia.csv",
    mime="text/csv"
)

# ===== PIE DE PÁGINA =====
st.markdown("---")
st.markdown(
    "**Análisis desarrollado con técnicas avanzadas de analytics | "
    "Fuente: Datos oficiales pobreza monetaria departamental 2024  DANE"
    "| "
    "anex-PMDepartamental-2024 Banca de oportunidades **"
)