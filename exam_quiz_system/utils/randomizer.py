"""Random selection of quiz questions."""

import random
from typing import List


def pick_random(items: List, count: int) -> List:
    """Return `count` different items in random order.

    The original list is not changed. If `count` is larger than the
    list, every item is returned.
    """
    return random.sample(items, min(count, len(items)))
