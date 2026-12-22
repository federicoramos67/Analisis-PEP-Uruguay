![Análisis de PEP en Uruguay · 857 registros y 108 organismos](pep-ficha.png)

**¿Cómo se distribuyen los cargos de las personas políticamente expuestas entre los organismos uruguayos?**

[Notebook](notebooks/1.Analisis_PEP_Uruguay.ipynb) · [Código en Python](src/analisis_pep.py) · [Gráfico de organismos](notebooks/viz_02_top_organismos.png)

Este caso de portafolio explora datos públicos para la prevención del lavado de activos. El análisis agrupa cargos y organismos, revisa la calidad de los datos y compara la representación del sector financiero.

| Archivo histórico | Registros |
|---|---:|
| Poder Judicial | 97 |
| Poder Legislativo | 66 |
| Fiscalía General de la Nación | 59 |
| Otros organismos | 635 |
| **Total** | **857** |

## Fuente y alcance

El archivo del proyecto abarca **108 denominaciones de organismos**. Tres registros corresponden a la Administración Nacional de Correos. La [ficha del Correo Uruguayo](https://catalogodatos.gub.uy/dataset/correo-pep_correo) describe únicamente a sus jerarcas. Para consultar el listado general, véase el [recurso nacional de SENACLAFT](https://catalogodatos.gub.uy/dataset/bcf06dc6-c41e-4307-b466-8168e7556542/resource/fdb17214-13a8-4604-acec-b11a1c612957).

La versión exacta de la descarga histórica está pendiente de confirmar. Los resultados describen el archivo incluido en el proyecto y no deben usarse como lista vigente.

**Interpretación.** La condición de PEP no implica sospecha de delito. Las categorías de este ejercicio se asignan por reglas sobre el cargo. No son calificaciones oficiales ni predicciones de conducta individual. El conjunto no contiene transacciones que permitan detectar lavado de activos.

**Datos personales.** El CSV original incluye nombres y cédulas. El rango etario es una aproximación sin validar a partir del documento y no equivale a la edad observada.

### Project overview

Exploratory analysis of a historical Uruguayan PEP dataset. The project examines public roles and institutions for financial crime prevention research. The categories describe roles, not individual conduct.

## 🛠️ Tecnologías Utilizadas

| Tecnología | Uso |
|-----------|-----|
| **Python 3.8+** | Lenguaje principal |
| **Pandas 2.0+** | Análisis y transformación de datos |
| **NumPy** | Operaciones numéricas |
| **Matplotlib 3.7+** | Visualizaciones (estilo oscuro profesional) |
| **Seaborn 0.12+** | Heatmaps y gráficos estadísticos |
| **Jupyter Notebook** | Análisis interactivo, compatible con Google Colab |

---

## 📊 Visualizaciones

El proyecto incluye **5 visualizaciones profesionales** con estilo oscuro consistente
(fondo `#0f0f17`, rojo `#e63946`, teal `#2a9d8f`), generadas en el notebook principal.

### 1. Distribución por Nivel de Riesgo
Barras horizontales ordenadas por cantidad, con coloreado semántico por nivel de riesgo (rojo = alto, teal = medio, púrpura = otros).

### 2. Top 15 Organismos con Más PEPs
Gráfico de barras verticales coloreado por tipo institucional con leyenda integrada.

### 3. Distribución por Tipo de Organismo (Dona)
Gráfico de dona con tabla de datos complementaria al costado.

### 4. Sector Financiero Destacado
Panel doble: PEPs por institución financiera + tabla de cargos en categoría alta.

### 5. Heatmap Rango Etario × Tipo de Organismo
Mapa de calor de concentración demográfica + distribución etaria global.

> Los archivos PNG se generan en `notebooks/` al ejecutar el notebook.

---

## 📊 Metodología

El proyecto sigue un pipeline de análisis reproducible:

1.  **Setup y Carga de Datos**: El script `src/analisis_pep.py` y el notebook cargan el dataset desde `data/`.
2.  **Limpieza y Verificación**: Comprobaciones de duplicados y valores nulos.
3.  **Análisis y Transformación**: Se crean columnas adicionales (`NIVEL_RIESGO`, `TIPO_ORGANISMO`, `RANGO_EDAD`) para enriquecer el dataset.
4.  **Análisis Cruzado**: Se identifican PEPs en instituciones financieras y se comparan las categorías de cargo.
5.  **Visualizaciones**: 5 gráficos profesionales con estilo oscuro consistente.
6.  **Comunicación y Exportación**: Se generan reportes y archivos derivados en `data/`.

---

## 🔍 Hallazgos Principales

### Distribución por Nivel de Riesgo

| Nivel de Riesgo | Cantidad | % |
|-----------------|----------|---|
| Alto - Ejecutivo/Legislativo | 181 | 21.1% |
| Alto - Poder Judicial | 143 | 16.7% |
| Alto - Dirección General | 20 | 2.3% |
| Medio-Alto - Diplomático/Policial | 11 | 1.3% |
| Medio - Dirección/Gerencia | 229 | 26.7% |
| Medio - Representación Local | 186 | 21.7% |
| Otros | 87 | 10.2% |

📌 **Alto riesgo: 344 (40.1%)**
📌 **Medio riesgo: 426 (49.7%)**

### Distribución por Tipo de Organismo

| Tipo de Organismo | PEPs | % |
|-------------------|------|---|
| Poder Legislativo | 244 | 28.5% |
| Ministerios | 172 | 20.1% |
| Poder Judicial | 158 | 18.4% |
| Otros Organismos | 98 | 11.4% |
| Gobiernos Departamentales | 87 | 10.2% |
| Instituciones Financieras | 52 | 6.1% |
| Empresas Públicas | 35 | 4.1% |
| Educación | 11 | 1.3% |

---

## Sector financiero

Las reglas del proyecto agrupan cuatro registros en la categoría alta y 48 en la media. Son resultados de la clasificación de cargos.

## 📂 Estructura del Proyecto

```
Analisis-PEP-Uruguay/
│
├── data/
│   ├── 2.lista-actualizada-de-pep.csv       # Archivo histórico de trabajo
│   ├── pep_enriquecido.csv                  # Dataset con columnas de análisis
│   ├── pep_alto_riesgo_finanzas.csv         # 4 cargos en categoría alta
│   └── pep_medio_riesgo_finanzas.csv        # 48 PEPs riesgo medio en finanzas
│
├── notebooks/
│   ├── 1.Analisis_PEP_Uruguay.ipynb         # Notebook principal (Colab-ready)
│   ├── viz_01_riesgo_distribucion.png
│   ├── viz_02_top_organismos.png
│   ├── viz_03_tipo_organismo.png
│   ├── viz_04_sector_financiero.png
│   └── viz_05_rango_etario.png
│
├── src/
│   └── analisis_pep.py                      # Script principal de análisis
│
├── requirements.txt
└── README.md
```

---

## 💻 Cómo Usar Este Proyecto

### Opción A — Google Colab (recomendado, sin instalación)

1. Abrir el notebook `notebooks/1.Analisis_PEP_Uruguay.ipynb` en Google Colab.
2. El notebook clona el repositorio automáticamente en la primera celda de setup.
3. Ejecutar todas las celdas en orden (`Runtime > Run all`).

### Opción B — Local

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/federicoramos67/Analisis-PEP-Uruguay.git
    cd Analisis-PEP-Uruguay
    ```

2.  **Crear un entorno virtual e instalar dependencias:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Ejecutar el script de análisis:**
    ```bash
    python src/analisis_pep.py
    ```

4.  **O abrir el notebook:**
    ```bash
    jupyter notebook notebooks/1.Analisis_PEP_Uruguay.ipynb
    ```

---

## 📦 Resultados y Archivos Generados

El notebook y el script generan los siguientes archivos:

**En `data/`:**
- `pep_enriquecido.csv`: Dataset completo con `NIVEL_RIESGO`, `TIPO_ORGANISMO`, `RANGO_EDAD`.
- `pep_alto_riesgo_finanzas.csv`: 4 registros en la categoría alta del ejercicio.
- `pep_medio_riesgo_finanzas.csv`: 48 PEPs de riesgo medio en sector financiero.

**En `notebooks/`:**
- 5 gráficos PNG con estilo oscuro profesional (150 DPI).

> **Sobre el nivel de riesgo y los datos personales.** `NIVEL_RIESGO` clasifica el **cargo** según
> criterios de debida diligencia (Ley 19.574); no es una evaluación de la conducta de ninguna persona.
> Los archivos derivados no incluyen la cédula de identidad: solo se usa, dentro del análisis, para
> estimar el rango etario.

---

## Aplicaciones del análisis

- Control de calidad y normalización de listas públicas.
- Comparación de organismos y revisión de criterios de clasificación.
- Formación en análisis de datos para prevención de lavado de activos.

## 📈 Próximos Pasos

- [x] Visualizaciones profesionales (estilo oscuro, 5 gráficos)
- [x] Notebook interactivo completo (Google Colab compatible)
- [ ] Dashboard interactivo (Plotly/Dash)
- [ ] API REST
- [ ] Series temporales
- [ ] Modelos predictivos
- [ ] Integración KYC

---

## 📄 Licencia

Licencia **MIT**. El uso de los datos se rige por las condiciones de su fuente. Uso educativo y analítico.
