from problem_2 import konstruksi_konfigurasi_server

def test_tuple_construction():
    hw = ("8GB", "SSD 512GB")
    os = "Win11"
    st = "Prod"
    expected = ("Win11", "8GB", "SSD 512GB", "Prod")
    assert konstruksi_konfigurasi_server(hw, os, st) == expected