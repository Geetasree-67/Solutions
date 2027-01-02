class Solution(object):
    def secondHighest(self, s):
        digits = sorted(set(int(c) for c in s if c.isdigit()), reverse=True)
        if len(digits) < 2:
            return -1
        return digits[1]
        