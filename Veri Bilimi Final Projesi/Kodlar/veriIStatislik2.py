import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import scipy.stats as ss
import numpy as np

# 1. Veriyi Yükleme ve Temizleme
df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')
df['Sinema_Kullanim_Orani'] = df['Sinema_Kullanim_Orani'].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')
veri = df['Sinema_Kullanim_Orani'].dropna()

# --- ANALİZ 1: GÖRSEL NORMALLİK (Histogram ve QQ-Plot) ---
fig, ax = plt.subplots(1, 2, figsize=(14, 6))

# Histogram (Slayt 18)
sns.histplot(veri, kde=True, ax=ax[0], color='blue')
ax[0].set_title('Sinema Kullanım Oranı Histogramı ve Yoğunluk Eğrisi')
ax[0].set_xlabel('Kullanım Oranı (%)')

# QQ-Plot (Slayt 25)
ss.probplot(veri, dist="norm", plot=ax[1])
ax[1].set_title('Q-Q Plot (Teorik Normallik Çizgisi)')

plt.tight_layout()
plt.show()

# --- ANALİZ 2: İSTATİSTİKSEL TEST (Shapiro-Wilk) (Slayt 20) ---
stat, p_value = ss.shapiro(veri)
print(f"\nShapiro-Wilk Test Sonucu:")
print(f"Test İstatistiği: {stat:.4f}")
print(f"P-Değeri: {p_value}")

if p_value > 0.05:
    print("Sonuç: Veriler Normal Dağılıma Uygundur (H0 Reddedilemez).")
else:
    print("Sonuç: Veriler Normal Dağılıma Uygun DEĞİLDİR (H0 Reddedilir).")

# --- ANALİZ 3: Z-SKORU İLE AYKIRI DEĞER (Slayt 32) ---
# Z-skoru hesapla
z_scores = np.abs(ss.zscore(veri))
# Eşik değeri genellikle 3 alınır (Slayt 32)
aykiri_indexler = np.where(z_scores > 3)

print(f"\nZ-Skoru Yöntemine Göre Aykırı Şehir Sayısı: {len(aykiri_indexler[0])}")
print("Z-Skoru > 3 Olan İlk 5 Örnek:")
print(df.iloc[aykiri_indexler[0]][['Sehir', 'Yil', 'Sinema_Kullanim_Orani']].head())