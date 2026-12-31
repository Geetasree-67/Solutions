class Solution(object):
    def kthDistinct(self, arr, k):
        result=[]
        for x in arr:
            if arr.count(x) == 1:
                result.append(x)
        if k<=len(result):
            return result[k-1]
        else:
            return ""
        