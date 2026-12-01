class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        j = 1

        for i, char in enumerate(s):
            if not char.isalnum():
                continue

            while i < len(s) - j and not s[-j].isalnum():
                j += 1

            if i >= len(s) - j:
                break

            if char != s[-j]:
                return False

            j += 1

        return True