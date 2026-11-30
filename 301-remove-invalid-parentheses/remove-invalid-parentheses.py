class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        def isValid(s):
            count = 0
            for c in s:
                if c == '(':
                    count += 1
                elif c == ')':
                    count -= 1
                
                if count < 0:
                    return False
            return count == 0

        q = [s]
        visited = {s}
        res = []

        while q:
            cur = q.pop(0)

            if isValid(cur):
                res.append(cur)
            if res:
                continue

            for i in range(len(cur)):
                if cur[i] not in '()':
                    continue
                new_s = cur[:i] + cur[i + 1:]

                if new_s not in visited:
                    visited.add(new_s)
                    q.append(new_s)
        return res