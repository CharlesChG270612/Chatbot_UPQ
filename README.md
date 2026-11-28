# Asistente virtual UPQ · Clasificador de intenciones con ML supervisado

Tarea especial 2/2. Chatbot de preguntas frecuentes de la **Universidad Politécnica de Querétaro** basado en **TF-IDF + aprendizaje supervisado** (scikit-learn). Todo corre **localmente**: sin APIs comerciales ni servicios en la nube.

**Integrantes:** _(escribir nombres del equipo)_

## Contenido

| Archivo | Descripción |
|---|---|
| `datos/corpus_upq.csv` | Corpus: 15 intenciones, ≥25 variantes cada una. Columnas `texto`, `intencion`, `respuesta` |
| `entrenamiento_modelo.ipynb` | Notebook documentado: carga, limpieza, TF-IDF, comparación de 4 algoritmos (F1, matrices de confusión), umbral de fallback |
| `entrenar.py` | Mismo entrenamiento en script; genera los `.pkl` |
| `modelos/modelo.pkl`, `modelos/vectorizador.pkl` | Modelo y vectorizador entrenados |
| `app.py` | Interfaz de chat en Streamlit (carga modelo, aplica fallback, responde) |
| `utils.py` | Función de limpieza de texto compartida |
| `img/` | Gráficas generadas (distribución, matrices de confusión, umbral) |

## Ejecución paso a paso

```bash
# 1. Clonar y entrar
git clone <URL_DEL_REPOSITORIO>
cd chatbot-upq

# 2. Entorno virtual
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Dependencias
pip install -r requirements.txt

# 4. (Opcional) Reentrenar y regenerar modelos/*.pkl
python entrenar.py
#    o abrir el notebook:
jupyter notebook entrenamiento_modelo.ipynb

# 5. Levantar la interfaz
streamlit run app.py
```
Se abre en http://localhost:8501.

## Metodología

1. **Corpus**: 15 intenciones (saludo, despedida, ubicación, contacto, oferta educativa, admisión, costos, becas, calendario, estadía, servicio social, titulación, inglés, trámites escolares, servicios del campus), ~25 variantes por intención, incluyendo formas sin acentos y coloquiales.
2. **Limpieza**: minúsculas, sin acentos ni puntuación, espacios normalizados.
3. **Vectorización**: TF-IDF con n-gramas de caracteres (3–5, `char_wb`, `sublinear_tf`), robusto a faltas de ortografía.
4. **Modelos comparados** (mismo split estratificado 80/20 y validación cruzada de 5 pliegues): SVM lineal calibrado, Regresión Logística, Naive Bayes, KNN.
5. **Métricas**: accuracy, precisión, recall y F1 macro, matrices de confusión y reporte por clase.
6. **Selección**: Regresión Logística (mejor F1 macro en CV; probabilidades nativas útiles para el umbral). Se reentrena con todo el corpus para el modelo final.
7. **Fallback**: si la probabilidad máxima < 0.40 (ajustable en la barra lateral) se responde con un mensaje de no reconocido.

## Resultados (F1 macro)

| Modelo | Prueba | CV-5 |
|---|---|---|
| Regresión Logística | 0.893 | 0.843 |
| SVM lineal | 0.881 | 0.838 |
| Naive Bayes | 0.803 | 0.770 |
| KNN | 0.688 | 0.659 |

## Nota sobre las respuestas

Las respuestas oficiales son generales y remiten a https://www.upq.mx para datos que cambian (costos, fechas, convocatorias). Verifica y ajusta la columna `respuesta` del CSV con información oficial vigente antes de la entrega; después ejecuta `python entrenar.py` (las respuestas se leen del CSV, no requieren reentrenar si solo cambias ese texto).
