class Solution:
    def lengthOfLongestSubstring(self, s):
        con = set()
        l = 0
        ans = 0

        for r in range(len(s)):
            while s[r] in con:
                con.remove(s[l])
                l += 1

            con.add(s[r])
            ans = max(ans, len(con))

        return ans