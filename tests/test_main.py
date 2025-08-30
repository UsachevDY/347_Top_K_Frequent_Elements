import unittest

from src.main import Solution


class TestSolution(unittest.TestCase):

    def test_1(self):
        nums = [1,1,1,2,2,3]
        k = 2
        expected = [1,2]

        result = Solution().topKFrequent(nums, k)

        self.assertEqual(set(expected), set(result))

    def test_2(self):
        nums = [1,2,1,2,1,2,3,1,3,2]
        k = 2
        expected = [1, 2]

        result = Solution().topKFrequent(nums, k)

        self.assertEqual(set(expected), set(result))

    def test_3(self):
        nums = [1]
        k = 1
        expected = [1]

        result = Solution().topKFrequent(nums, k)

        self.assertEqual(set(expected), set(result))

    def test_4(self):
        nums = [1] * 10**5
        nums.extend([10, 10, 30])
        k = 2
        expected = [1, 10]
        
        result = Solution().topKFrequent(nums, k)
        self.assertEqual(set(expected), set(result))
