class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        hset=set()
        for i in range(len(nums)):
            if nums[i] in hset:
                return True
            hset.add(nums[i])
            if len(hset)>k:
                hset.remove(nums[i-k])
        return False
