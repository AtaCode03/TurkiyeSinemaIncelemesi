import pandas as pd
import scipy.stats as ss

# df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')
# ozet_tablo = df[['Koltuk_Sayisi', 'Toplam_Seyirci']].describe()
# print(ozet_tablo)

df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')
df['Sinema_Kullanim_Orani'] = df['Sinema_Kullanim_Orani'].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')

# temiz_veri = df['Sinema_Kullanim_Orani'].dropna()

# carpiklik = ss.skew(temiz_veri)
# print(f"Sinema Kullanım Oranı Çarpıklık (Skewness) Değeri: {carpiklik}")

# basiklik = ss.kurtosis(temiz_veri)
# print(f"Sinema Kullanım Oranı Basıklık (Kurtosis) Değeri: {basiklik}")

# if carpiklik > 0:
#     print("Yorum: Dağılım Sağa Çarpıktır (Pozitif).")
# elif carpiklik < 0:
#     print("Yorum: Dağılım Sola Çarpıktır (Negatif).")

# if basiklik > 0:
#     print("Yorum: Dağılım Sivridir (Leptokurtic).")
# else:
#     print("Yorum: Dağılım Basıktır (Platykurtic).")


import seaborn as sns
import matplotlib.pyplot as plt


df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')

df['Sinema_Kullanim_Orani'] = df['Sinema_Kullanim_Orani'].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')
df_clean = df.dropna(subset=['Sinema_Kullanim_Orani'])


Q1 = df_clean['Sinema_Kullanim_Orani'].quantile(0.25)
Q3 = df_clean['Sinema_Kullanim_Orani'].quantile(0.75)
IQR = Q3 - Q1


alt_sinir = Q1 - 1.5 * IQR
ust_sinir = Q3 + 1.5 * IQR

print(f"Alt Sınır: {alt_sinir:.2f}")
print(f"Üst Sınır: {ust_sinir:.2f}")


aykiri_sehirler = df_clean[(df_clean['Sinema_Kullanim_Orani'] < alt_sinir) | (df_clean['Sinema_Kullanim_Orani'] > ust_sinir)]
print("\nİstatistiksel Olarak Aykırı (Outlier) Kabul Edilen Şehirler ve Oranları:")
print(aykiri_sehirler[['Sehir', 'Yil', 'Sinema_Kullanim_Orani']].sort_values(by='Sinema_Kullanim_Orani', ascending=False).head(10))

# 4. Box Plot Grafiği Çizme
plt.figure(figsize=(10, 6))
sns.boxplot(x=df_clean['Sinema_Kullanim_Orani'], color='orange')
plt.title('Sinema Kullanım Oranı - Aykırı Değer (Box Plot) Analizi')
plt.xlabel('Kişi Başına Sinema Kullanım Oranı (%)')
plt.show()

