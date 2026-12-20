"""Split builders. Every split returns a list of (train_idx, test_idx) numpy arrays."""
import numpy as np
from sklearn.model_selection import StratifiedGroupKFold, GroupKFold


def near_identical_groups(isolate_ids, dist_pairs, threshold):
    """Union-find over isolate pairs with Mash distance below threshold.
    dist_pairs: iterable of (id_a, id_b, distance). Returns dict id -> group id."""
    parent = {i: i for i in isolate_ids}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b, d in dist_pairs:
        if d < threshold and a in parent and b in parent:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra
    return {i: find(i) for i in isolate_ids}


def random_cv(y, leak_groups, folds=5, seed=42):
    """Stratified CV that never splits a near-identical group."""
    cv = StratifiedGroupKFold(n_splits=folds, shuffle=True, random_state=seed)
    return list(cv.split(np.zeros(len(y)), y, groups=leak_groups))


def lineage_cv(lineage, folds=5):
    """Whole lineages are held out together."""
    cv = GroupKFold(n_splits=folds)
    return list(cv.split(np.zeros(len(lineage)), groups=lineage))


def check_no_overlap(splits, groups):
    """Raise if any group appears in both train and test of the same split."""
    groups = np.asarray(groups)
    for k, (tr, te) in enumerate(splits):
        shared = set(groups[tr]) & set(groups[te])
        if shared:
            raise ValueError(f"split {k}: {len(shared)} groups cross train and test")
