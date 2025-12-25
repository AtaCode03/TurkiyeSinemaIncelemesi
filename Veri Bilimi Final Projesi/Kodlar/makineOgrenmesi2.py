import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np

# 1. Veriyi Hazırlama: Yıllara göre toplam seyirciyi buluyoruz
df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')
yil_bazli = df.groupby('Yil')['Toplam_Seyirci'].sum().reset_index()

# 2. Değişkenleri Tanımlama
X = yil_bazli[['Yil']]  # Bağımsız Değişken (Yıllar)
y = yil_bazli['Toplam_Seyirci']  # Bağımlı Değişken (Seyirci Sayısı)

# 3. Modeli Kurma ve Eğitme
model = LinearRegression()
model.fit(X, y)

# 4. Gelecek Yılları Tahmin Etme (2024 ve 2025)
gelecek_yillar = np.array([[2024], [2025],[2026]])
tahminler = model.predict(gelecek_yillar)

# Tahmin sonuçlarını yazdıralım
print(f"2024 Yılı Tahmini Seyirci Sayısı: {int(tahminler[0])}")
print(f"2025 Yılı Tahmini Seyirci Sayısı: {int(tahminler[1])}")
print(f"2026 Yılı Tahmini Seyirci Sayısı: {int(tahminler[2])}")

# 5. Görselleştirme (Geçmiş + Gelecek Tahmini)
plt.figure(figsize=(14, 7))
sns.set_style("whitegrid")

# Gerçek Veriler (Mevcut Durum)
sns.lineplot(x='Yil', y='Toplam_Seyirci', data=yil_bazli, marker='o', label='Gerçekleşen Veriler', color='#2c3e50', linewidth=2.5)

# Tahmin Verisi (Gelecek) - Çizgiyi uzatmak için son gerçek yıldan başlatıyoruz
son_yil = yil_bazli['Yil'].iloc[-1]
son_deger = yil_bazli['Toplam_Seyirci'].iloc[-1]

# Grafik çizimi için tahmin verilerini listeye ekliyoruz
tahmin_yillari = [son_yil, 2024, 2025,2026]
tahmin_degerleri = [son_deger, tahminler[0], tahminler[1],tahminler[2]]

plt.plot(tahmin_yillari, tahmin_degerleri, color='red', linestyle='--', marker='X', label='Gelecek Tahmini (Trend)', linewidth=2.5)

plt.title('Zaman Serisi Analizi ve Gelecek Tahmini (2007-2025)', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Yıl', fontsize=12)
plt.ylabel('Toplam Seyirci Sayısı (Milyon)', fontsize=12)
plt.xticks(np.arange(2007, 2027, 1), rotation=45) # Yıl aralığını genişlettik
plt.ticklabel_format(style='plain', axis='y')
plt.legend()
plt.tight_layout()
plt.show()