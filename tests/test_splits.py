import numpy as np
from ecoli_amr.splits import lineage_cv, random_cv, check_no_overlap, near_identical_groups


def test_lineage_cv_has_no_group_overlap():
    lineage = np.repeat(np.arange(20), 5)
    check_no_overlap(lineage_cv(lineage, folds=5), lineage)


def test_random_cv_keeps_leak_groups_together():
    y = np.tile([0, 1], 50)
    leak = np.repeat(np.arange(50), 2)
    check_no_overlap(random_cv(y, leak, folds=5), leak)


def test_near_identical_groups_merge_close_pairs():
    g = near_identical_groups(["a", "b", "c"], [("a", "b", 0.0001), ("b", "c", 0.5)], 0.001)
    assert g["a"] == g["b"] and g["a"] != g["c"]
