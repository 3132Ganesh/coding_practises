class Solution:
    def secondHighest(self, s: str) -> int:
        seen={}
        for ch in s:
            if ch.isdigit():
                seen[int(ch)]=True
        if len(seen)<2:
            return -1
        seen.pop(max(seen))
        return max(seen)
        