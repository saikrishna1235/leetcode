class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:   

                freq[ch] = 1
        a=sorted(freq,key=freq.get,reverse=True)
        ans=""
        for i in a:
            ans+=i*freq[i]
        return ans