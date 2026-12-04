from collections import deque

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        have = {}
        formed, required = 0, len(need)
        order = deque()                  # indices of relevant chars, in order
        best = (float('inf'), 0)         # (length, start)

        for r, c in enumerate(s):
            if c not in need:
                continue
            order.append(r)
            have[c] = have.get(c, 0) + 1
            if have[c] == need[c]:
                formed += 1

            while formed == required:
                l = order[0]
                if r - l + 1 < best[0]:
                    best = (r - l + 1, l)    # record before shrinking
                lc = s[l]
                have[lc] -= 1
                if have[lc] < need[lc]:
                    formed -= 1
                order.popleft()

        return "" if best[0] == float('inf') else s[best[1]:best[1] + best[0]]
                

            