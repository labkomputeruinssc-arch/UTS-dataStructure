def analisis_akses_keamanan(set_admin, set_staff, set_guest):
    """
    TUGAS 3: PURE SET - SECURITY ANALYZER (C6)
    
    Skenario:
    Menganalisis tumpang tindih akses jaringan menggunakan operasi himpunan.
    
    Aturan (Tanpa IF):
    1. Gabungkan (Union) antara 'set_admin' dan 'set_staff'.
    2. Cari perbedaan (Difference) antara hasil gabungan tersebut dengan 'set_guest'.
    3. Kembalikan hasilnya dalam bentuk SET.
    
    Input:
        set_admin: {"IP_1", "IP_2"}
        set_staff: {"IP_2", "IP_3"}
        set_guest: {"IP_1"}
    Output:
        Set: {"IP_2", "IP_3"}
    """
    # Gunakan operator set ( | dan - )
    pass