class Solution:
    def maximumProduct(self, arr: list[int]) -> int:
        smallest=float('inf')
        s_smallest=float('inf')
        third=float('-inf')
        second=float('-inf')
        largest=float('-inf')
        for i in range(len(arr)):
            if smallest>=arr[i]:
                s_smallest=smallest
                smallest=arr[i]
            elif s_smallest>=arr[i]:
                s_smallest=arr[i]

            if largest<arr[i]:
                third=second
                second=largest
                largest=arr[i]
            elif third<=arr[i]<=second:
                third=arr[i]
            elif second<=arr[i]<=largest:
                third=second
                second=arr[i]
        pro1=largest*smallest*s_smallest
        pro2=largest*second*third

        if len(arr)>3:
            if pro1>pro2:
                return pro1
            else:
                return pro2
        else:
            return arr[0]*arr[1]*arr[2]
