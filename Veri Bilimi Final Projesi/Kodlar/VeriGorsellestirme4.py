import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')

df['Sinema_Kullanim_Orani'] = (
    df['Sinema_Kullanim_Orani']
    .astype(str)
    .str.replace(',', '.', regex=False)
)

df['Sinema_Kullanim_Orani'] = pd.to_numeric(df['Sinema_Kullanim_Orani'], errors='coerce')

toplam_sinema_kullanım_oranı = df.groupby('Sehir')['Sinema_Kullanim_Orani'].mean().reset_index()
top_10 = toplam_sinema_kullanım_oranı.nlargest(10, 'Sinema_Kullanim_Orani')
plt.figure(figsize=(14, 7))
sns.set_style("whitegrid")
sns.barplot(
    data=top_10,
    x='Sinema_Kullanim_Orani',
    y='Sehir',
    palette='viridis'
)
plt.title('En Yüksek Ortalama Sinema Kullanım Oranına Sahip İlk 10 Şehir (2000-2023)',
          fontsize=16, fontweight='bold', pad=20)   
plt.xlabel('Ortalama Sinema Kullanım Oranı (%)', fontsize=12)
plt.ylabel('Şehir', fontsize=12)
plt.tight_layout()
plt.show()
