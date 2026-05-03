from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WalkForwardSplit:
    train_indices: list[int]
    test_indices: list[int]


def purged_walk_forward_splits(
    *,
    n_samples: int,
    n_splits: int,
    test_size: int,
    purge: int = 0,
    embargo: int = 0,
) -> list[WalkForwardSplit]:
    if n_samples <= 0:
        raise ValueError("n_samples must be positive")
    if n_splits <= 0 or test_size <= 0:
        raise ValueError("n_splits and test_size must be positive")
    first_test_start = n_samples - n_splits * test_size
    if first_test_start <= 0:
        raise ValueError("not enough samples for requested splits")

    splits: list[WalkForwardSplit] = []
    for split_id in range(n_splits):
        test_start = first_test_start + split_id * test_size
        test_end_exclusive = test_start + test_size
        train_end = max(0, test_start - purge)
        train_indices = list(range(0, train_end))
        if embargo:
            forbidden_start = max(0, test_start - purge)
            forbidden_end = min(n_samples, test_end_exclusive + embargo)
            forbidden = set(range(forbidden_start, forbidden_end))
            train_indices = [idx for idx in train_indices if idx not in forbidden]
        splits.append(
            WalkForwardSplit(
                train_indices=train_indices,
                test_indices=list(range(test_start, test_end_exclusive)),
            )
        )
    return splits
