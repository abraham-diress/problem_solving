class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = [] 
        tmp = []

        def backtrack(i):
            if i == len(nums):
                ans.append(tmp.copy())
                return
            
            tmp.append(nums[i])
            backtrack(i + 1)
            tmp.pop()
            backtrack(i + 1)
        
        backtrack(0)
        return ans
         