import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
from scipy import stats

# 1. Veriyi Yükleme ve Temizleme
df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')

# Sayısal sütunları garantiye al (Hata önlemek için)
cols_to_convert = ['Sinema_Kullanim_Orani', 'Toplam_Seyirci', 'Koltuk_Sayisi', 'Yerli_Film_Sayisi', 'Yabanci_Film_Sayisi']
for col in cols_to_convert:
    if df[col].dtype == 'O': # Object ise
        df[col] = df[col].astype(str).str.replace(',', '.').apply(pd.to_numeric, errors='coerce')

df_clean = df.dropna(subset=cols_to_convert)

# --- ANALİZ 1: KORELASYON MATRİSİ (Slayt 26) ---
plt.figure(figsize=(10, 8))
corr_matrix = df_clean[cols_to_convert].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Değişkenler Arası Korelasyon Isı Haritası (Heatmap)')
plt.show()


# Bağımlı Değişken (Y): Toplam Seyirci
# Bağımsız Değişken (X): Koltuk Sayısı
y = df_clean['Toplam_Seyirci']
x = df_clean['Koltuk_Sayisi']
x = sm.add_constant(x) # Sabit katsayı ekleme

model = sm.OLS(y, x).fit()
print("\n--- REGRESYON SONUÇLARI (OLS) ---")
print(model.summary())

# --- ANALİZ 3: ANOVA TESTİ (Slayt 16) ---
# Soru: Pandemi öncesi (2015-2019) ile Pandemi sonrası (2021-2023) ortalamaları farklı mı?
grup_pre = df_clean[(df_clean['Yil'] >= 2015) & (df_clean['Yil'] <= 2019)]['Sinema_Kullanim_Orani']
grup_post = df_clean[(df_clean['Yil'] >= 2021) & (df_clean['Yil'] <= 2023)]['Sinema_Kullanim_Orani']

f_stat, p_value = stats.f_oneway(grup_pre, grup_post)
print(f"\n--- ANOVA TESTİ SONUCU ---")
print(f"F-İstatistiği: {f_stat:.4f}")
print(f"P-Değeri: {p_value}")

if p_value < 0.05:
    print("Sonuç: Gruplar arasında anlamlı bir fark VARDIR (H0 Reddedilir).")
else:
    print("Sonuç: Gruplar arasında anlamlı bir fark YOKTUR.")