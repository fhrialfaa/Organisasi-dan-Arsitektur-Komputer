# Simulasi memori dan register
memori = {}
ACC = 0

# Definisi instruksi
def LOAD(alamat):
    global ACC
    ACC = memori[alamat]

def ADD(alamat):
    global ACC
    ACC += memori[alamat]

def STORE(alamat):
    memori[alamat] = ACC

def HALT():
    print("Program berhenti")

# Inisialisasi memori
memori[14] = 2
memori[15] = 3
# memori[13] kosong (belum diisi)

# Program (urutan instruksi)
LOAD(14)      # ACC = 2
ADD(15)       # ACC = 2 + 3
STORE(13)     # memori[13] = 5
HALT()

# Cek hasil
print("Hasil Alamat 13 =", memori[13])