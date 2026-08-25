class Solution:
    def isPalindrome(self, s: str) -> bool:
        m = ''.join([char for char in s if char.isalnum()])
        m=m.lower()
        m.split()
        m=list(m)
        n=len(m)
        i=0
        j=n-1
        while(i<j):
            if m[i]==m[j]:
                i+=1
                j-=1
            else:
                return False
        return True
        