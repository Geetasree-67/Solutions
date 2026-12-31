class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        a = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                a[max(0, i-v)] += 1
                a[min(n, i+v+1)] -= 1
        ans = cover = length = 0
        for i in range(n):
            cover += a[i]
            if cover == 0:
                length += 1
            else:
                ans += (length + 2) // 3
                length = 0
        return ans + (length + 2) // 3