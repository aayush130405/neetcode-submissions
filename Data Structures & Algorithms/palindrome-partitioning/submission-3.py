class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, path = [], []

        def dfs(i):
            if i == len(s):
                res.append(path[:])
                return
            
            for j in range(i, len(s)):
                sub = s[i:j+1]

                if sub == sub[::-1]:
                    path.append(sub)
                    dfs(j+1)
                    path.pop()

        dfs(0)
        return res