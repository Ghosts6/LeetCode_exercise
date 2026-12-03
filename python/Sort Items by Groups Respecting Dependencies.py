import collections

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        """Assign unique groups to ungrouped items, build item and group dependency graphs,
        topologically sort both, then merge items grouped by their topological group order."""
        new_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = new_id
                new_id += 1

        item_graph = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_graph = collections.defaultdict(set)
        group_indeg = [0] * new_id

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indeg[i] += 1
                gp_prev, gp_cur = group[prev], group[i]
                if gp_prev != gp_cur and gp_cur not in group_graph[gp_prev]:
                    group_graph[gp_prev].add(gp_cur)
                    group_indeg[gp_cur] += 1

        item_order = self._topo_sort(n, item_graph, item_indeg)
        group_order = self._topo_sort(new_id, [group_graph[i] for i in range(new_id)], group_indeg)

        if not item_order or not group_order:
            return []

        groups = collections.defaultdict(list)
        for item in item_order:
            groups[group[item]].append(item)

        return [item for g in group_order for item in groups[g]]

    def _topo_sort(self, num_nodes, graph, indegree):
        """Kahn's algorithm: returns topological order or None if a cycle exists."""
        queue = [i for i in range(num_nodes) if indegree[i] == 0]
        order = []
        i = 0
        while i < len(queue):
            node = queue[i]
            order.append(node)
            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
            i += 1
        return order if len(order) == num_nodes else None

# Test cases
if __name__ == "__main__":
    sol = Solution()

    # case 1
    n = 8
    m = 2
    group = [-1, -1, 1, 0, 0, 1, 0, -1]
    beforeItems = [[], [6], [5], [6], [3, 6], [], [], []]
    print(f"Result of test case 1 : {sol.sortItems(n, m, group, beforeItems)}") # Expected: [6,3,4,1,5,2,0,7]

    # case 2
    n2 = 8
    m2 = 2
    group2 = [-1, -1, 1, 0, 0, 1, 0, -1]
    beforeItems2 = [[], [6], [5], [6], [3], [], [4], []]
    print(f"Result of test case 2 : {sol.sortItems(n2, m2, group2, beforeItems2)}") # Expected: []
