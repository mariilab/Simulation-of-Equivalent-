import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Definisi Parameter ---
marr = 0.12  # Suku bunga 12%
umur_proyek = 5

# --- 2. Input Data Arus Kas / Cash Flow ---
# Format: [Tahun 0, Tahun 1, ..., Tahun 5]

# Alternatif A: Mesin Manual
# Tahun 0: -150jt (Beli)
# Tahun 1-4: -40jt (Operasional)
# Tahun 5: -40jt (Operasional) + 20jt (Jual Mesin) = -20jt
cf_a = [-150000000, -40000000, -40000000, -40000000, -40000000, -20000000]

# Alternatif B: Mesin Otomatis
# Tahun 0: -250jt (Beli)
# Tahun 1-4: -15jt (Operasional)
# Tahun 5: -15jt (Operasional) + 50jt (Jual Mesin) = +35jt
cf_b = [-250000000, -15000000, -15000000, -15000000, -15000000, 35000000]

# --- 3. Fungsi Perhitungan Ekivalensi (NPV) ---
def hitung_npv(cash_flows, rate):
    npv = 0
    for t, cf in enumerate(cash_flows):
        # Rumus P = F / (1+i)^n
        pv = cf / ((1 + rate) ** t)
        npv += pv
    return npv

# --- 4. Perhitungan ---
npv_a = hitung_npv(cf_a, marr)
npv_b = hitung_npv(cf_b, marr)

# --- 5. DataFrame ---
df_cashflow = pd.DataFrame({
    'Tahun': range(umur_proyek + 1),
    'Cash Flow A': cf_a,
    'Cash Flow B': cf_b
})

# kolom Present Value (PV)
df_cashflow['PV A'] = df_cashflow['Cash Flow A'] / ((1 + marr) ** df_cashflow['Tahun'])
df_cashflow['PV B'] = df_cashflow['Cash Flow B'] / ((1 + marr) ** df_cashflow['Tahun'])

# --- 6. Output ---
print("=== ANALISIS EKIVALENSI (NPV) ===")
print(f"MARR: {marr*100}%")
print("-" * 30)
print(f"NPV Alternatif A (Manual)  : Rp {npv_a:,.2f}")
print(f"NPV Alternatif B (Otomatis): Rp {npv_b:,.2f}")
print("-" * 30)

if npv_a > npv_b:
    print("KESIMPULAN: Pilih Alternatif A (Biaya seumur hidup lebih rendah/Profit lebih tinggi)")
else:
    print("KESIMPULAN: Pilih Alternatif B (Biaya seumur hidup lebih rendah/Profit lebih tinggi)")
print("\nDetail Aliran Kas:")
display(df_cashflow.style.format("{:,.0f}"))

# --- 7. Visualisasi (Grafik Perbandingan) ---
plt.figure(figsize=(10, 6))
bar_width = 0.35
index = np.arange(len(cf_a))

bar1 = plt.bar(index, cf_a, bar_width, label='Mesin A', color='salmon', alpha=0.7)
bar2 = plt.bar(index + bar_width, cf_b, bar_width, label='Mesin B', color='skyblue', alpha=0.7)

plt.axhline(0, color='black', linewidth=0.8)
plt.xlabel('Tahun Ke-')
plt.ylabel('Arus Kas (Rupiah)')
plt.title('Diagram Arus Kas (Cash Flow Diagram)')
plt.xticks(index + bar_width / 2, index)
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.show()
