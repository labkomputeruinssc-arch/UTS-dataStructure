from problem_4 import sinkronisasi_database_user

def test_dict_sync():
    old = {"ID_1": "Active"}
    new = {"ID_2": "New", "ID_1": "Updated"}
    expected = {"ID_1": "Updated", "ID_2": "New"}
    assert sinkronisasi_database_user(old, new) == expected