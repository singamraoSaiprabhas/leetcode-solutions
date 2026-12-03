from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        # 1. Assign unique group IDs to ungrouped (-1) items
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build item-level and group-level graphs
        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(set)
        group_indegree = [0] * group_id

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        # Helper for Kahn's topological sort
        def topo_sort(adj, indegree: List[int], total_nodes: int) -> List[int]:
            queue = deque(node for node in range(total_nodes) if indegree[node] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in adj[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == total_nodes else []

        # 3. Topologically sort both items and groups
        item_order = topo_sort(item_adj, item_indegree, n)
        if not item_order:
            return []

        group_order = topo_sort(group_adj, group_indegree, group_id)
        if not group_order:
            return []

        # 4. Group sorted items into buckets and flatten by group_order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result