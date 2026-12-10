class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        count = 0
        k = 3
        for i in range(len(s) - k + 1):
            window = s[i:i+k]
            if len(set(window)) == 3:
                count += 1
        return count