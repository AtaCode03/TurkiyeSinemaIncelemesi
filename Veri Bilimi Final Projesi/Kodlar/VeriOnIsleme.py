import pandas as pd
import os

def veri_on_isleme(dosya_yolu):
    df = pd.read_csv(dosya_yolu, encoding='cp1254', sep=';')

    df.rename(columns={
        'Yıl': 'Yil',
        'Şehir Adı': 'Sehir',
        'Şehir Kodu': 'Plaka_Kodu',
        'Yerli Film Sayısı': 'Yerli_Film_Sayisi',
        'Yabancı Film Sayısı': 'Yabanci_Film_Sayisi',
        'Koltuk Sayısı': 'Koltuk_Sayisi',
        'Salon Sayısı': 'Salon_Sayisi',
        'Yerli Film Seyirci Sayısı': 'Yerli_Seyirci',   
        'Yabancı Film Seyirci Sayısı': 'Yabanci_Seyirci', 
        'Toplam Seyirci Sayısı': 'Toplam_Seyirci',
        'Nüfus': 'Nufus',
        'Oran': 'Sinema_Kullanim_Orani',
        'Koltuk Doluluk Performansı': 'Koltuk_Doluluk_Performansi'
    }, inplace=True)
    
    df['Sehir'] = df['Sehir'].str.strip().str.title()

    df = df[df['Koltuk_Sayisi'] > 0]
    df.dropna(subset=['Nufus'], inplace=True)

    print("Veri Başarıyla Yüklendi ve İşlendi!")
    print("-" * 30)
    print(df.info()) # Veri tiplerini gösterir (Float/Int kontrolü)
    print("-" * 30)
    print("İlk 5 Satır:")
    print(df[['Yil', 'Sehir', 'Nufus', 'Toplam_Seyirci', 'Sinema_Kullanim_Orani']].head())

    if os.path.exists(dosya_yolu):
        yeni_dosya_yolu = dosya_yolu.replace(".csv", "_Islemli.csv")

        df.to_csv(yeni_dosya_yolu, index=False, encoding='cp1254', sep=';')
        print(f"İşlenmiş veri '{yeni_dosya_yolu}' olarak güvenle kaydedildi.")

veri_on_isleme(r'D:\Projeler\Veri Bilimi Final Projesi\Turkey_Cinema_Data_(2000 - 2023).csv')