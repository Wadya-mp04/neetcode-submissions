from collections import deque

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        entries = deque()
        have = {}
        need = Counter(t)
        formed,required = 0 , len(need)
        best = (float('inf'), 0)         # (length, start)
        l,r = 0,0
        # while r<len(s):
        #     if s[r] in t:
        #         entries.append(r)
        #         have = have.get(s[r],0) + 1
        #         if(have[s[r]] == need[s[r]]):
        #             formed+=1
        #         while formed==required:
        #             best = min(best,r-r+1)
        #             have[l]-=1
        #             l = entries.popleft()
        #     r+=1
        # return best
        for r,c in enumerate(s):
            if c not in t:
                continue
            entries.append(r)
            have[s[r]] = have.get(c, 0) + 1
            if have[c] == need[c]:
                formed+=1
            while formed==required:
                l = entries[0]
                if r - l + 1 < best[0]:
                    best = (r - l + 1, l)    # record before shrinking
                have[s[l]]-=1
                if have[s[l]] < need[s[l]]:
                    formed-=1
                entries.popleft()
        return "" if best[0] == float('inf') else s[best[1]:best[1]+best[0]]

                

            