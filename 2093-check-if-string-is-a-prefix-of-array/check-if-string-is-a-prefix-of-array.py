class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        pref=""
        for  word in words:
            pref+=word
            if pref==s:
                return True
            if not s.startswith(pref):
                return False
        return False