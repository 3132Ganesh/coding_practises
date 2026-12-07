class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        b = 0
        lsb = -2
        k = len(hamsters)

        for i in range(k):
            if hamsters[i] == 'H':
                if lsb == i - 1:
                    continue
                if i + 1 < k and hamsters[i + 1] == '.':
                    b += 1
                    lsb = i + 1
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    b += 1
                    lsb = i - 1
                else:
                    return -1

        return b