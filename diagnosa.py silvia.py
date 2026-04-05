# Program Diagnosa Penyakit Sederhana (Rule-Based)

print("=== Sistem Diagnosa Penyakit ===")

# Input gejala
demam = input("Apakah Anda demam? (ringan/tinggi/tidak): ").lower()
batuk = input("Apakah Anda batuk? (ya/tidak): ").lower()
pilek = input("Apakah Anda pilek? (ya/tidak): ").lower()
sesak = input("Apakah Anda sesak napas? (ya/tidak): ").lower()
sakit_kepala = input("Apakah Anda sakit kepala? (ya/tidak): ").lower()
nyeri_otot = input("Apakah Anda nyeri otot? (ya/tidak): ").lower()

# Proses diagnosa (Rule-Based IF-THEN)
if demam == "ringan" and batuk == "ya" and pilek == "ya":
    hasil = "Flu"
elif demam == "tinggi" and batuk == "ya" and sesak == "ya":
    hasil = "COVID"
elif demam == "tinggi" and sakit_kepala == "ya" and nyeri_otot == "ya":
    hasil = "COVID"
elif demam == "tinggi" and batuk == "tidak" and pilek == "tidak" and sesak == "tidak":
    hasil = "Demam Biasa"
else:
    hasil = "Perlu pemeriksaan lebih lanjut"

# Output
print("\n=== HASIL DIAGNOSA ===")
print("Diagnosa:", hasil)