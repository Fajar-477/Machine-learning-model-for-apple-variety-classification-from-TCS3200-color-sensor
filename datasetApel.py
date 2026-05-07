import pandas as pd

# Load data
fuji = pd.read_excel("Apel Fuji.xlsm")
red = pd.read_excel("Apel Red Del.xlsm")

# Tambahkan label
fuji["class"] = 0   # Fuji
red["class"] = 1    # Red Devil

# Gabungkan dataset
df = pd.concat([fuji, red], ignore_index=True)

print(df.to_string())

# Normalisasi rgb
x = df[["r_norm", "g_norm", "b_norm"]]
y = df[["class"]]

# Spilt Data
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)