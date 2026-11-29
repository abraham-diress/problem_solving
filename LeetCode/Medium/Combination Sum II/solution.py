class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        tmp = [] 
        candidates.sort()

        def backtrack(ind, target):
            if target == 0:
                ans.append(tmp.copy())
                return 
            
            for i in range(ind, len(candidates)):
                if i > ind and candidates[i - 1] == candidates[i]:
                    continue 
                
                if candidates[i] > target:
                    break 
                
                tmp.append(candidates[i])
                backtrack(i + 1, target - candidates[i])
                tmp.pop()
        
        backtrack(0, target)
        return ans
        