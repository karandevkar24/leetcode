class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hset=set()
        for i in nums:
            if i not in hset:
                hset.add(i)
            else:
                return True
        return False
        
