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

#Scatter plot 2D

import matplotlib.pyplot as plt

# Pisahkan data berdasarkan class
fuji = df[df["class"] == 0]
red = df[df["class"] == 1]

plt.figure()

# Fuji → merah cerah
plt.scatter(
    fuji["r_norm"],
    fuji["g_norm"],
    color='red',
    s=60,
    alpha=0.8,
    label="Fuji"
)

# Red Devil → merah gelap
plt.scatter(
    red["r_norm"],
    red["g_norm"],
    color='darkred',
    s=60,
    alpha=0.8,
    label="Red Del"
)

plt.xlabel("r_norm")
plt.ylabel("g_norm")
plt.title("Scatter Plot 2D: Fuji vs Red Del")

plt.legend()
plt.grid(True)

plt.show()

# Scatter plot 3D
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Pisahkan data
fuji = df[df["class"] == 0]
red = df[df["class"] == 1]

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Fuji → merah cerah
ax.scatter(
    fuji["r_norm"],
    fuji["g_norm"],
    fuji["b_norm"],
    color='red',        # merah cerah
    label="Fuji"
)

# Red Devil → merah gelap
ax.scatter(
    red["r_norm"],
    red["g_norm"],
    red["b_norm"],
    color='darkred',    # merah gelap
    label="Red Del"
)

ax.set_xlabel("R")
ax.set_ylabel("G")
ax.set_zlabel("B")
ax.set_title("3D Scatter Plot Apel")

plt.legend()
plt.show()