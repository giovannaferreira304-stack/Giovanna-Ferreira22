import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

URL = "https://raw.githubusercontent.com/giovannaferreira304-stack/Giovanna-Ferreira22/main/atividade-regressao/dados/student_exam_scores.csv"
df = pd.read_csv(URL)

X = df[["hours_studied", "sleep_hours", "attendance_percent", "previous_scores"]]
y = df["exam_score"]
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)

modelo = LinearRegression().fit(X_treino, y_treino)
previsto = modelo.predict(X_teste)
mse = mean_squared_error(y_teste, previsto)
print(f"R2: {r2_score(y_teste, previsto):.4f}  MSE: {mse:.4f}  RMSE: {mse ** 0.5:.4f}")

plt.figure(figsize=(8, 6))
plt.scatter(y_teste, previsto)
limites = [y.min(), y.max()]
plt.plot(limites, limites, color="red", label="Previsão perfeita")
plt.xlabel("Nota real")
plt.ylabel("Nota prevista")
plt.title("Regressão linear múltipla - conjunto de teste")
plt.legend()
plt.savefig("regressao_multipla.png", dpi=150, bbox_inches="tight")
plt.show()
