def traverse_breadth(adj_list, root):
    seen = {root}
    frontier = [root]
    result = []
    while len(frontier) > 0:
        cur = frontier.pop(0)
        result.append(cur)
        for nxt in adj_list.get(cur, []):
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return result
