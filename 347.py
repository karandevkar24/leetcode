class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        freq_list=[]
        for key,value in freq.items():
            freq_list.append((value,key))
        freq_list.sort(reverse=True)
        result=[]
        for i in range(k):
            result.append(freq_list[i][1])
        return result
