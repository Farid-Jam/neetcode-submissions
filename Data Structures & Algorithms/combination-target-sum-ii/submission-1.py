class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        subset = []
        
        def dfs(total, idx):
            if total > target:
                return

            if total == target:
                res.append(subset.copy())
                return

            for i in range(idx, len(candidates)):
                if i > idx and candidates[i] == candidates[i - 1]:
                    continue
                    
                subset.append(candidates[i])
                dfs(total + candidates[i], i + 1)
                subset.pop()
        
        dfs(0, 0)
        return res