from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        out_minus_in = defaultdict(int)

        # Build the directed graph and track net degree (out_degree - in_degree)
        for u, v in pairs:
            adj[u].append(v)
            out_minus_in[u] += 1
            out_minus_in[v] -= 1

        # Pick the starting node:
        # - If an Eulerian path (not a circuit), start at the unique node with out - in == 1
        # - If an Eulerian circuit (all nodes balanced), start at any node with outgoing edges
        start = pairs[0][0]
        for node, diff in out_minus_in.items():
            if diff == 1:
                start = node
                break

        # Iterative Hierholzer's algorithm to avoid Python recursion limits
        stack = [start]
        path = []

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        # Reverse the post-order node sequence and pair consecutive nodes into edges
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]