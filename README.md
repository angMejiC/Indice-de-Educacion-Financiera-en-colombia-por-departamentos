# 📊 Análisis de Educación Financiera vs Pobreza en Colombia

## 📋 Descripción del Proyecto

Aplicación Streamlit para análisis avanzado de la relación entre índice de desarrollo y pobreza monetaria a nivel departamental en Colombia (2024). Incluye visualizaciones interactivas, análisis estadísticos y recomendaciones estratégicas.

## 🎯 Objetivos

- Analizar correlación entre índice de desarrollo y pobreza
- Identificar clusters departamentales por desempeño
- Detectar outliers y patrones regionales
- Generar recomendaciones para políticas públicas

## 🚀 Instalación y Ejecución

### Prerrequisitos
Python 3.8+

### 1. Clonar y configurar entorno
```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación
```bash
streamlit run app.py
```

### 3. Acceder a la aplicación
Abrir http://localhost:8501 en el navegador


## 🔧 Dependencias

```txt
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.14.0
streamlit>=1.24.0
scipy>=1.10.0
scikit-learn>=1.2.0
matplotlib>=3.7.0
seaborn>=0.12.0
openpyxl>=3.1.0
```

## 📈 Características Principales

### 🔍 Análisis Estadístico Avanzado
- Correlación Pearson y significancia estadística
- Análisis de regresión lineal
- Detección de outliers (método IQR)
- Clasificación por quintiles

### 📊 Visualizaciones Interactivas
- Mapas de calor de correlación
- Scatter plots con línea de regresión
- Histogramas superpuestos
- Diagramas de caja comparativos
- Matrices de clasificación
- Radar charts multidimensionales

### 🎯 Insights Accionables
- Clasificación de departamentos por desempeño
- Identificación de clusters naturales
- Recomendaciones específicas por región
- Métricas de eficiencia y brechas

## 💡 Uso de la Aplicación

1. **Panorama General**: Visualización inicial de correlaciones y distribuciones
2. **Análisis Territorial**: Comparación departamental y matriz de clasificación
3. **Estadísticas Detalladas**: Métricas avanzadas y detección de outliers
4. **Conclusiones**: Hallazgos clave y recomendaciones estratégicas

## 📁 Datos

### Fuentes
- Dataset analítico íanex-PMDepartamental-2024 Banca de oportunidades
- Datos oficiales de pobreza monetaria 2024 DANE

### Estructura de Datos
```python
Departamento: str           # Nombre del departamento
Indice_Educacion_Financiera: float     # Índice de desarrollo (0-100)
Incidencia_Pobreza_2024: float  # Porcentaje de pobreza (%)
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request



## 📞 Contacto

Luis Angel Mejía Carmona

**Desarrollado como parte del Diplomado en Analítica de Datos en la Gestión Empresarial**
