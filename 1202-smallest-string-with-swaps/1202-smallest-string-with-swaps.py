from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                if rank[root_x] < rank[root_y]:
                    parent[root_x] = root_y
                elif rank[root_x] > rank[root_y]:
                    parent[root_y] = root_x
                else:
                    parent[root_y] = root_x
                    rank[root_x] += 1

        # 1. Connect swappable indices
        for u, v in pairs:
            union(u, v)

        # 2. Group indices by connected component (already sorted ascending)
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        # 3. Sort characters within each component and reconstruct string
        res = list(s)
        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)