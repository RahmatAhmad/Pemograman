# Parent class
class Kendaraan:
    def __init__(self, nama):
        self.nama = nama
    
    # Method akan di-override oleh subclass
    def deskripsi(self):
        return f"{self.nama} adalah kendaraan umum"
    
    # Method overloading - satu nama, parameter berbeda
    def info(self, detail=None):
        if detail:
            return f"{self.nama}: {detail}"
        return f"{self.nama}: Tidak ada detail tambahan"

# Subclass 1
class Mobil(Kendaraan):
    def deskripsi(self):  # Override method
        return f"🚗 {self.nama} berjalan dengan 4 roda"

# Subclass 2
class Motor(Kendaraan):
    def deskripsi(self):  # Override method
        return f"🏍️ {self.nama} berjalan dengan 2 roda"

# Subclass 3
class Bicykel(Kendaraan):
    def deskripsi(self):  # Override method
        return f"🚲 {self.nama} dikayuh dengan tenaga manusia"

# ========================
# CONTOH RUNTIME POLYMORPHISM
# ========================
print("=== POLYMORPHISM SAAT RUNTIME ===")
garasi = [Mobil("Toyota"), Motor("Honda"), Bicykel("Polygon")]

for kendaraan in garasi:
    # Method yang sama (deskripsi()) tapi hasil berbeda
    # tergantung objek yang memanggilnya
    print(kendaraan.deskripsi())



# ========================
# CONTOH COMPILE-TIME POLYMORPHISM
# ========================
print("\n=== POLYMORPHISM SAAT KOMPILASI ===")
mobil = Mobil("BMW")
print(mobil.info())  # Tanpa parameter
print(mobil.info("Warna hitam, tahun 2023"))  # Dengan parameter

# Output:
# BMW: Tidak ada detail tambahan
# BMW: Warna hitam, tahun 2023