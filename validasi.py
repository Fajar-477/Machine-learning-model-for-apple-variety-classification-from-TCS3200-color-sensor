import pandas as pd

# Load data
fuji = pd.read_excel("Apel Fuji.xlsm")
red = pd.read_excel("Apel Red Del.xlsm")

# Tambahkan label
fuji["class"] = 0   # Fuji
red["class"] = 1    # Red Devil

# Gabungkan dataset
df = pd.concat([fuji, red], ignore_index=True)


# Normalisasi rgb
x = df[["r_norm", "g_norm", "b_norm"]]
y = df[["class"]]

# Spilt Data
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

model_lr = make_pipeline(
    StandardScaler(),
    LogisticRegression()
)

model_lr.fit(x_train, y_train)
y_pred = model_lr.predict(x_test)

print("=== Logistic Regression ===")
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model_lr, x, y, cv=5)
print("Cross Validation Accuracy:", scores.mean())