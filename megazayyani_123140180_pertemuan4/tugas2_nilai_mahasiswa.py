# program pengelolaan data nilai mahasiswa

data_mahasiswa = [
 {"nama": "Mega", "nim": "123140180", "uts": 85, "uas": 90, "tugas": 80},
 {"nama": "Revolusi", "nim": "1233140199", "uts": 87, "uas": 90, "tugas": 90},
 {"nama": "Aliyah", "nim": "123220183", "uts": 80, "uas": 85, "tugas": 75},
 {"nama": "Andryano", "nim": "123140205", "uts": 70, "uas": 75, "tugas": 80},
 {"nama": "Alief", "nim": "123140184", "uts": 60, "uas": 65, "tugas": 70}
]

def hitung_nilai_akhir(nilai_uts, nilai_uas, nilai_tugas):
    """Menghitung nilai akhir berdasarkan bobot: UTS 30%, UAS 40%, Tugas 30%"""
    return (nilai_uts * 0.3) + (nilai_uas * 0.4) + (nilai_tugas * 0.3)

def grade_nilai(nilai_akhir):
    """Menentukan grade berdasarkan nilai akhir"""
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"
    
def tampilkan_data_mahasiswa(data):
    """Menampilkan data mahasiswa beserta nilai akhir dan grade"""
    print(f"{'Nama':<15} | {'NIM':<12} | {'UTS':>5} | {'UAS':>5} | {'Tugas':>5} | {'Nilai Akhir':>12} | {'Grade':^5}")
    print("-" * 86)
    data_dengan_nilai = []
    for mhs in data:
        nilai_akhir = hitung_nilai_akhir(mhs["uts"], mhs["uas"], mhs["tugas"])
        grade = grade_nilai(nilai_akhir)
        data_dengan_nilai.append((mhs, nilai_akhir))
        print(f"{mhs['nama']:<15} | {mhs['nim']:<12} | {mhs['uts']:>5} | {mhs['uas']:>5} | {mhs['tugas']:>5} | {nilai_akhir:>12.2f} | {grade:^5}")

    mahasiswa_tertinggi, nilai_tertinggi = max(data_dengan_nilai, key=lambda item: item[1])
    mahasiswa_terendah, nilai_terendah = min(data_dengan_nilai, key=lambda item: item[1])
    print(f"\nNilai akhir tertinggi: {mahasiswa_tertinggi['nama']} (NIM {mahasiswa_tertinggi['nim']}) - {nilai_tertinggi:.2f}")
    print(f"Nilai akhir terendah: {mahasiswa_terendah['nama']} (NIM {mahasiswa_terendah['nim']}) - {nilai_terendah:.2f}")
    
# Program utama
tampilkan_data_mahasiswa(data_mahasiswa)