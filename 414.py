class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        largest=float('-inf')
        second=float('-inf')
        third=float('-inf')
        for i in range(len(nums)):
            if largest<nums[i]:
                third=second
                second=largest
                largest=nums[i]
            elif third<nums[i]<second:
                third=nums[i]
            elif second<nums[i]<largest:
                third=second
                second=nums[i]
        if third==float('-inf'):
            return largest
        return third
        
