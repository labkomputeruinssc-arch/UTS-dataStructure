from problem_3 import analisis_akses_keamanan

def test_set_operations():
    admin = {"A", "B"}
    staff = {"B", "C"}
    guest = {"A"}
    # (A, B, C) - (A) = {B, C}
    assert analisis_akses_keamanan(admin, staff, guest) == {"B", "C"}