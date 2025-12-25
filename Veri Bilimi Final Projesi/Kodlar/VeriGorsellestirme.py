import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023)_Islemli.csv', encoding='cp1254', sep=';')

yil_bazli_toplam = df.groupby('Yil')['Toplam_Seyirci'].sum().reset_index()


plt.figure(figsize=(14, 7))
sns.set_style("whitegrid") 


sns.lineplot(
    data=yil_bazli_toplam, 
    x='Yil', 
    y='Toplam_Seyirci', 
    marker='o',          
    linewidth=2.5,       
    color='#2c3e50'      
)

# 4. GÖRSELİ ZENGİNLEŞTİRME
plt.title('Yıllara Göre Türkiye Geneli Toplam Sinema Seyirci Sayısı (2007-2023)', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Yıl', fontsize=12)
plt.ylabel('Toplam Seyirci Sayısı (Milyon)', fontsize=12)

plt.xticks(yil_bazli_toplam['Yil'], rotation=45) 

plt.ticklabel_format(style='plain', axis='y')

# Pandemi dönemini vurgulama
plt.axvspan(2019.5, 2021.5, color='red', alpha=0.1, label='Pandemi Dönemi (COVID-19)')
plt.legend() 

plt.tight_layout()
plt.show()