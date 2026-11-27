from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        counter = {}
        for num in nums:
            counter[num] = counter.get(num,0) + 1
        
        bucket = [ [] for _ in range(len(nums)+1)]

        for num, count in counter.items():
            bucket[count].append(num)
        
        length = k
        result = []
        for i in range(len(bucket)-1,0,-1):
            for num in bucket[i]:
                if(length>0):
                    result.append(num)
                    length -=1

        return result        

























        # frequency = Counter(nums)

        # # buckets[i] contains numbers appearing i times
        # buckets = [[] for _ in range(len(nums) + 1)]

        # for number, count in frequency.items():
        #     buckets[count].append(number)

        # result = []

        # # Start with the highest frequency
        # for count in range(len(nums), 0, -1):
        #     for number in buckets[count]:
        #         result.append(number)

        #         if len(result) == k:
        #             return result