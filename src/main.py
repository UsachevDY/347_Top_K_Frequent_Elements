from collections import defaultdict
from typing import List


class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        memory = defaultdict(int)
        max_val = 0

        for num in nums:
            memory[num] += 1
            max_val = max(max_val, memory[num])

        buckets = [None] * (max_val + 1)

        for num, count in memory.items():
            if buckets[count] is None:
                buckets[count] = []
            buckets[count].append(num)

        result = []
        for i in range(len(buckets) - 1, 0, -1):
            if buckets[i] is not None:
                for num in buckets[i]:
                    result.append(num)
                if len(result) == k:
                    break

        return result