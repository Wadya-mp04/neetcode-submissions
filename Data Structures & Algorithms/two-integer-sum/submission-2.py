class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {}
        for i, num in enumerate(nums):
            if num in counter:
                return [counter[num],i]
            complement = target - num
            counter[complement] = i
