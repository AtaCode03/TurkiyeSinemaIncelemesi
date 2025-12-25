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
df['Koltuk_Sayisi'] = pd.to_numeric(df['Koltuk_Sayisi'], errors='coerce')

sns.regplot(
    data=df,
    x='Koltuk_Sayisi',
    y='Sinema_Kullanim_Orani',
    scatter_kws={'alpha':0.5, 'color':'#2980b9'},
    line_kws={'color':'#e74c3c', 'linewidth':2}
)

plt.title('Koltuk Doluluk Performansı', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Koltuk Sayısı', fontsize=12)
plt.ylabel('Koltuk Doluluk Performansı', fontsize=12)    
plt.ticklabel_format(style='plain', axis='y')
plt.tight_layout()
plt.show()