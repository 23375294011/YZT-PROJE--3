import pandas as pd
import matplotlib.pyplot as plt

# Veri yükleme
df = pd.read_csv(r"C:\Users\Bruger\Desktop\yzt3\munich.csv", sep=';')  # CSV noktalı virgül ile ayrılmış

# Tarih sütununu datetime formatına çevir
df['time'] = pd.to_datetime(df['time'])

# Eksik verileri temizle
df = df.dropna(subset=['time', 'precipitation_sum (mm)', 'snowfall_sum (cm)'])

# Ortalama yağış ve kar
print("Toplam Yağış (mm):", df['precipitation_sum (mm)'].sum())
print("Toplam Kar (cm):", df['snowfall_sum (cm)'].sum())

# Yağış grafiği
plt.figure(figsize=(12,6))
plt.bar(df['time'], df['precipitation_sum (mm)'], color='blue')
plt.title("Günlük Yağış (mm)")
plt.xlabel("Tarih")
plt.ylabel("Yağış (mm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Kar grafiği
plt.figure(figsize=(12,6))
plt.bar(df['time'], df['snowfall_sum (cm)'], color='gray')
plt.title("Günlük Kar (cm)")
plt.xlabel("Tarih")
plt.ylabel("Kar (cm)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
