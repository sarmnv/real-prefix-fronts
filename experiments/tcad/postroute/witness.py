"""Stable network identities shared by selection and physical evaluation."""
import hashlib

import numpy as np


def witness_digest(witness, n: int) -> str:
    """Match the SHA-256 digest of the corresponding uint8 CellMap matrix."""
    matrix = np.zeros((n, n), dtype=np.uint8)
    for x, row in enumerate(witness):
        for y in range(x + 1):
            if (row >> y) & 1:
                matrix[x, y] = 1
    return hashlib.sha256(matrix.tobytes()).hexdigest()
