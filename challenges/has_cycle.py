def has_cycle(graph: dict[str, list[str]]) -> bool:
    
    visitados = set()
    pilha = set()

    def dfs(node):
        if node in pilha:
            return True

        if node in visitados:
            return False

        visitados.add(node)
        pilha.add(node)

        for vizinho in graph.get(node, []):
            if dfs(vizinho):
                return True

        pilha.remove(node)
        return False

    for node in graph:
        if dfs(node):
            return True

    return False
