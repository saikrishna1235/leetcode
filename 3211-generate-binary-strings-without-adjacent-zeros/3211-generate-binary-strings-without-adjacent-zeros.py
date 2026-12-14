class Solution:
    def validStrings(self, n: int) -> List[str]:
        li=[]
        def binary(n, s=""):
            if len(s) == n:
                li.append(s)
                return
            if  s=='' or s[-1]!='0':
                binary(n,s+'0')
            binary(n,s+'1')
        binary(n)
        return li