import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# === LOAD DATA ===
fuji = pd.read_excel("Apel Fuji.xlsm")
red = pd.read_excel("Apel Red Del.xlsm")

# Label
fuji["class"] = 0
red["class"] = 1

df = pd.concat([fuji, red], ignore_index=True)

# === FITUR ===
X = df[["r_norm", "g_norm", "b_norm"]]
y = df["class"]

# === STANDARDISASI (WAJIB untuk PCA) ===
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# === PCA ===
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# === DATAFRAME HASIL PCA ===
df_pca = pd.DataFrame(X_pca, columns=["PC1", "PC2"])
df_pca["class"] = y

# Pisahkan
fuji_pca = df_pca[df_pca["class"] == 0]
red_pca = df_pca[df_pca["class"] == 1]

# === PLOT ===
plt.figure()

# Fuji → merah cerah
plt.scatter(
    fuji_pca["PC1"],
    fuji_pca["PC2"],
    color='red',
    label="Fuji",
    s=60,
    alpha=0.8
)

# Red Devil → merah gelap
plt.scatter(
    red_pca["PC1"],
    red_pca["PC2"],
    color='darkred',
    label="Red Del",
    s=60,
    alpha=0.8
)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA: Fuji vs Red Del")

plt.legend()
plt.grid(True)
plt.show()

print("Explained Variance Ratio:", pca.explained_variance_ratio_)