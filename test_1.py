from problem_1 import pipeline_manajemen_log

def test_list_pipeline():
    awal = ["Z", "M"]
    baru = ["A", "C"]
    limit = 2
    # Step: ["Z", "M", "A", "C"] -> Sort: ["A", "C", "M", "Z"] -> Slice 2 Akhir: ["M", "Z"]
    assert pipeline_manajemen_log(awal, baru, limit) == ["M", "Z"]

def test_list_full_slice():
    assert pipeline_manajemen_log(["C"], ["B", "A"], 3) == ["A", "B", "C"]