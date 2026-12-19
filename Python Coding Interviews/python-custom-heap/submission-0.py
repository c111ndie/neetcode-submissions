import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    tuples = []
    for n in nums:
        tuples.append((-n, n))
    heapq.heapify(tuples)
    res = []
    while tuples:
        res.append(heapq.heappop(tuples)[1])
    return res



# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
