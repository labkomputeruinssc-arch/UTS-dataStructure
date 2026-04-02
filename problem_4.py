def sinkronisasi_database_user(db_lama, data_update):
    """
    TUGAS 4: PURE DICTIONARY - DB SYNC (C6)
    
    Skenario:
    Melakukan sinkronisasi dua sumber data pengguna.
    
    Aturan (Tanpa IF):
    1. Masukkan seluruh data dari 'data_update' ke dalam 'db_lama'.
    2. Jika ada Key yang sama, maka nilai di 'db_lama' akan tertimpa oleh 'data_update'.
    3. Kembalikan 'db_lama' yang sudah terupdate.
    
    Input:
        db_lama (Dict): {"01": "Alice"}
        data_update (Dict): {"01": "Alice Revised", "02": "Bob"}
    Output:
        Dict: {"01": "Alice Revised", "02": "Bob"}
    """
    # Gunakan method .update()
    pass