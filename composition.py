# ===== (a) Class Penulis dengan atribut nama =====
class Penulis:
    def __init__(self, nama):
        self.nama = nama


# ===== (b) Class Buku yang MEMILIKI Penulis (composition) =====
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis      # Composition: atribut ini berisi objek Penulis

    def info(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"


# ===== (c) Mengakses data penulis dari objek buku =====
penulis = Penulis("Andrea Hirata")          
buku = Buku("Laskar Pelangi", penulis)      

print(buku.info())
print("Nama penulis:", buku.penulis.nama)  