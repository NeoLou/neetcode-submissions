class Solution:
    def get_closest_node(self, node_dists, finalized):
        min_dist = float('inf')
        min_node = float('inf')
        for node, dist in node_dists.items():
            if dist == 0:
                continue
            if finalized[node]:
                continue
            if dist < min_dist:
                min_node = node
                min_dist = dist
        return min_node
        
    def update(self, n, edges, nodes_dists, cur_node, dest_node, weight):
        cur_dist = nodes_dists[cur_node]
        dest_dist = nodes_dists[dest_node]
        if cur_dist + weight < dest_dist:
            nodes_dists[dest_node] = cur_dist + weight
            return True
        return False

    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        nodes_dists = {}
        minHeap = [src]
        for i in range(n):
            if i == src:
                nodes_dists[i] = 0
            else:
                nodes_dists[i] = float('inf')
        cur_node = src
        while minHeap:
            cur_node =  heapq.heappop(minHeap)
            for edge in edges:
                if edge[0] == cur_node: 
                    if self.update(n, edges, nodes_dists, edge[0], edge[1], edge[2]):
                        heapq.heappush(minHeap, edge[1])
        for node, dist in nodes_dists.items():
            if dist == float('inf'):
                nodes_dists[node] = -1
        return nodes_dists


