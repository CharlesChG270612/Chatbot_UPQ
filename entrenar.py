"""Entrena y compara algoritmos supervisados y guarda modelo.pkl / vectorizador.pkl.

Uso:  python entrenar.py
"""
import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

from utils import limpiar_texto

SEED = 42
df = pd.read_csv("datos/corpus_upq.csv")
X_tr, X_te, y_tr, y_te = train_test_split(
    df["texto"], df["intencion"], test_size=0.2, stratify=df["intencion"], random_state=SEED
)


def nuevo_vectorizador():
    return TfidfVectorizer(preprocessor=limpiar_texto, analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)


def modelos():
    return {
        "SVM lineal": CalibratedClassifierCV(LinearSVC(C=1.0, random_state=SEED), cv=3),
        "Regresión Logística": LogisticRegression(C=20, max_iter=2000, random_state=SEED),
        "Naive Bayes": MultinomialNB(alpha=0.1),
        "KNN (k=3, coseno)": KNeighborsClassifier(n_neighbors=3, metric="cosine", weights="distance"),
    }


vec = nuevo_vectorizador()
Xtr, Xte = vec.fit_transform(X_tr), vec.transform(X_te)
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
resultados = {}
for nombre, m in modelos().items():
    m.fit(Xtr, y_tr)
    f1_test = f1_score(y_te, m.predict(Xte), average="macro")
    pipe = make_pipeline(nuevo_vectorizador(), modelos()[nombre])
    f1_cv = cross_val_score(pipe, df["texto"], df["intencion"], cv=cv, scoring="f1_macro").mean()
    resultados[nombre] = (f1_test, f1_cv)
    print(f"{nombre:22s} F1-macro test={f1_test:.3f}  CV(5)={f1_cv:.3f}")

mejor = max(resultados, key=lambda n: (resultados[n][1], resultados[n][0]))
print("Seleccionado:", mejor)

# Modelo final: se reentrena con TODO el corpus
vec_final = nuevo_vectorizador()
X_all = vec_final.fit_transform(df["texto"])
modelo_final = modelos()[mejor].fit(X_all, df["intencion"])
joblib.dump(modelo_final, "modelos/modelo.pkl")
joblib.dump(vec_final, "modelos/vectorizador.pkl")
print("Guardados modelos/modelo.pkl y modelos/vectorizador.pkl")

# ---------- Etapa 2: preguntas frecuentes (KNN de 1 vecino, coseno) con datos/faq_upq.csv ----------
faq = pd.read_csv("datos/faq_upq.csv")
pares = [(q.strip(), t) for t, qs in zip(faq["tema"], faq["preguntas"]) for q in str(qs).split("|") if q.strip()]
Xq, yq = [p[0] for p in pares], [p[1] for p in pares]
vec_faq = nuevo_vectorizador()
knn_faq = KNeighborsClassifier(n_neighbors=1, metric="cosine").fit(vec_faq.fit_transform(Xq), yq)
joblib.dump(knn_faq, "modelos/faq_modelo.pkl")
joblib.dump(vec_faq, "modelos/faq_vectorizador.pkl")
print(f"FAQ: {len(set(yq))} temas, {len(yq)} preguntas -> modelos/faq_modelo.pkl y faq_vectorizador.pkl")
