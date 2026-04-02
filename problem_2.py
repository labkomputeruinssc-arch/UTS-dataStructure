def konstruksi_konfigurasi_server(info_hardware, versi_os, status):
    """
    TUGAS 2: PURE TUPLE - CONFIGURATION BUILDER (C6)
    
    Skenario:
    Membangun paket data konfigurasi yang bersifat immutable (tetap).
    
    Aturan (Tanpa IF):
    1. Buat tuple baru yang menggabungkan: (versi_os) di awal, 
       diikuti seluruh elemen dari 'info_hardware', dan (status) di akhir.
    2. Kembalikan tuple hasil penggabungan tersebut.
    
    Input:
        info_hardware (Tuple): ("CPU 4 Core", "RAM 16GB")
        versi_os (String): "Ubuntu 22.04"
        status (String): "Active"
    Output:
        Tuple: ("Ubuntu 22.04", "CPU 4 Core", "RAM 16GB", "Active")
    """
    # Gunakan operator penggabungan tuple (+)
    pass