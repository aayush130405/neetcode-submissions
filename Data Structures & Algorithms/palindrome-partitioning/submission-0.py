class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, path =[], []

        def backtrack(start):
            if len(s) == start:
                res.append(path.copy())
                return
            
            for i in range(start, len(s)):
                sub = s[start:i+1]

                if sub == sub[::-1]:
                    path.append(sub)
                    backtrack(i+1)
                    path.pop()
        
        backtrack(0)
        return res