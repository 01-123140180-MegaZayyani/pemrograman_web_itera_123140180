# program penghitung BMI (Body Mass Index) sederhana

def hitung_bmi(berat_kg, tinggi_m):
    """Menghitung BMI berdasarkan berat (kg) dan tinggi (m)"""
    if tinggi_m <= 0:
        raise ValueError("Tinggi harus lebih besar dari nol.")
    bmi = berat_kg / (tinggi_m ** 2)
    return bmi

def kategorikan_bmi(bmi):
    """Mengkategorikan BMI berdasarkan nilai yang dihitung"""
    if bmi < 18.5:
        return "Kurus"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"
    
    
hitung_berat = float(input("Masukkan berat badan (kg): "))
hitung_tinggi = float(input("Masukkan tinggi badan (m): "))
bmi = hitung_bmi(hitung_berat, hitung_tinggi)
kategori = kategorikan_bmi(bmi)
print(f"Indeks Massa Tubuh (BMI) Anda: {bmi:.2f} - Kategori: {kategori}")