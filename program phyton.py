# Sistem Diagnosa Sederhana (Rule-Based)
def diagnosa():
    print("=== SISTEM DIAGNOSA PENYAKIT ===")
    print("Jawab dengan 'ya' atau 'tidak'\n")

    # Input gejala
    demam = input("Apakah mengalami demam? ").lower()
    demam_tinggi = input("Apakah demam tinggi? ").lower()
    pilek = input("Apakah mengalami pilek? ").lower()
    batuk = input("Apakah mengalami batuk? ").lower()
    sesak = input("Apakah mengalami sesak napas? ").lower()
    sakit_kepala = input("Apakah mengalami sakit kepala? ").lower()
    nyeri_otot = input("Apakah mengalami nyeri otot? ").lower()

    print("\n=== HASIL DIAGNOSA ===")

    # R2: COVID (prioritas tinggi)
    if demam_tinggi == "ya" and batuk == "ya" and sesak == "ya":
        print("Diagnosa: COVID")
        print("Rule yang aktif: R2")

    # R3: COVID
    elif demam_tinggi == "ya" and sakit_kepala == "ya" and nyeri_otot == "ya":
        print("Diagnosa: COVID")
        print("Rule yang aktif: R3")

    # R7: Flu berat
    elif demam_tinggi == "ya" and batuk == "ya" and pilek == "ya":
        print("Diagnosa: Flu Berat")
        print("Rule yang aktif: R7")

    # R1: Flu
    elif demam == "ya" and demam_tinggi == "tidak" and pilek == "ya" and batuk == "ya":
        print("Diagnosa: Flu")
        print("Rule yang aktif: R1")

    # R6: Flu ringan
    elif demam == "tidak" and pilek == "ya" and sakit_kepala == "ya":
        print("Diagnosa: Flu Ringan")
        print("Rule yang aktif: R6")

    # R4: Demam biasa
    elif demam_tinggi == "ya" and pilek == "tidak" and batuk == "tidak" and sesak == "tidak":
        print("Diagnosa: Demam Biasa")
        print("Rule yang aktif: R4")

    # R8: Sesak tanpa demam
    elif sesak == "ya" and demam == "tidak":
        print("Diagnosa: Perlu pemeriksaan lanjut (kemungkinan gangguan pernapasan lain)")
        print("Rule yang aktif: R8")

    # R5: Default
    else:
        print("Diagnosa: Perlu pemeriksaan lebih lanjut")
        print("Rule yang aktif: R5")

diagnosa()