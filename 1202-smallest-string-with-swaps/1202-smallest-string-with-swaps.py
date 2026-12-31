class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        for a, b in pairs:
            parent[find(a)] = find(b)
        groups = {}
        for i in range(n):
            root = find(i)
            groups.setdefault(root, []).append(i)
        res = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, ch in zip(sorted(indices), chars):
                res[i] = ch
        return ''.join(res)
        