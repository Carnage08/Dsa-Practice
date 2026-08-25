class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:
            if s[l] != s[r]:
                shiftl = s[l+1:r+1]
                shiftr = s[l:r]

                return (
                    shiftl == shiftl[::-1]
                    or shiftr == shiftr[::-1]
                )

            l, r = l + 1, r - 1

        return True