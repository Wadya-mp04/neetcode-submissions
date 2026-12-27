class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counter = {}
        for num in nums:
            counter[num] = num+1
        longest = 0
        for key in counter:
            if key-1 in counter:
                continue
            length = 1
            next = counter.get(key)
            while next in counter:
                length += 1
                next = counter.get(next)
            longest = max(longest,length)
        return longest