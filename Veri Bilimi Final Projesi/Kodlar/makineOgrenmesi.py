import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# 1. Veriyi Yükleme ve Hazırlama
df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')

# Sayısal dönüşümler
cols = ['Sinema_Kullanim_Orani', 'Koltuk_Sayisi', 'Toplam_Seyirci', 'Salon_Sayisi']
for col in cols:
    if df[col].dtype == 'O':
        df[col] = df[col].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')

df_clean = df.dropna(subset=cols)

# --- ANALİZ 1: K-MEANS KÜMELEME (Slayt 47) ---
# Veri Normalizasyonu (Min-Max Normalization - Slayt 20)
scaler = MinMaxScaler()
X_cluster = df_clean[['Koltuk_Sayisi', 'Toplam_Seyirci']]
X_scaled = scaler.fit_transform(X_cluster)

# K-Means Modeli (k=3 olarak belirleyelim: Düşük, Orta, Yüksek)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df_clean['Kume'] = kmeans.fit_predict(X_scaled)

# Kümeleme Görselleştirmesi
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df_clean, x='Koltuk_Sayisi', y='Toplam_Seyirci', hue='Kume', palette='viridis', s=100)
plt.title('K-Means Algoritması ile Şehirlerin Kümelenmesi')
plt.xlabel('Koltuk Sayısı')
plt.ylabel('Toplam Seyirci')
plt.show()

# --- ANALİZ 2: KARAR AĞACI İLE SINIFLANDIRMA (Slayt 27) ---
# Hedef: Bir ilin Sinema Kullanım Oranı ortalamadan yüksekse "1" (Başarılı), değilse "0" diyelim.
threshold = df_clean['Sinema_Kullanim_Orani'].mean()
df_clean['Basari_Durumu'] = (df_clean['Sinema_Kullanim_Orani'] > threshold).astype(int)

# Bağımsız Değişkenler (Girdi) ve Bağımlı Değişken (Çıktı)
X = df_clean[['Koltuk_Sayisi', 'Salon_Sayisi', 'Yerli_Film_Sayisi']]
y = df_clean['Basari_Durumu']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Karar Ağacı Modeli
dt_model = DecisionTreeClassifier(max_depth=3, criterion='entropy', random_state=42) 
dt_model.fit(X_train, y_train)

y_pred = dt_model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"\n--- KARAR AĞACI SONUÇLARI ---")
print(f"Model Doğruluğu (Accuracy): %{acc*100:.2f}")
print("\nSınıflandırma Raporu:")
print(classification_report(y_test, y_pred))


plt.figure(figsize=(15, 8))
plot_tree(dt_model, feature_names=X.columns, class_names=['Düşük', 'Yüksek'], filled=True)
plt.title('Sinema Başarısı Karar Ağacı (Decision Tree)')
plt.show()