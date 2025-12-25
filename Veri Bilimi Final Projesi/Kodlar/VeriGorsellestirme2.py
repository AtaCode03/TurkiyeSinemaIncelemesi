import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')
yerli_yil_bazli_toplam = df.groupby('Yil')['Yerli_Seyirci'].sum().reset_index()
yabanci_yil_bazli_toplam = df.groupby('Yil')['Yabanci_Seyirci'].sum().reset_index()

plt.figure(figsize=(14, 7))
sns.set_style("whitegrid")

sns.lineplot(
    data=yerli_yil_bazli_toplam,
    x='Yil',
    y='Yerli_Seyirci',
    marker='o',
    linewidth=2.5,
    color='#27ae60',
    label='Yerli Film Seyirci Sayısı'
)
sns.lineplot(
    data=yabanci_yil_bazli_toplam,
    x='Yil',
    y='Yabanci_Seyirci',
    marker='o',
    linewidth=2.5,
    color='#c0392b',
    label='Yabancı Film Seyirci Sayısı'
)

plt.title('Yıllara Göre Türkiye Geneli Yerli ve Yabancı Film Seyirci Sayısı (2007-2023)',
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Yıl', fontsize=12)
plt.ylabel('Seyirci Sayısı (Milyon)', fontsize=12)
plt.xticks(yerli_yil_bazli_toplam['Yil'], rotation=45)
plt.ticklabel_format(style='plain', axis='y')
plt.legend()

plt.tight_layout()
plt.show()