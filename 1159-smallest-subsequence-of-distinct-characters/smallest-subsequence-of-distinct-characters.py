class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last_idx={ch: i for i ,ch in enumerate(s)}
        seen=set()
        stack=[]
        for i ,ch in enumerate(s):
            if ch in seen:
                continue
            while stack  and ch<stack[-1] and i<last_idx[stack[-1]]:
                popped=stack.pop()
                seen.remove(popped)
            stack.append(ch)
            seen.add(ch)
        return "".join(stack)

        

        