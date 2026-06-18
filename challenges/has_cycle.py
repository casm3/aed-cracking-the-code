def has_cycle(graph: dict[str, list[str]]) -> bool:
    visitado: set[str] = set()
    pilha: set[str] = set()

    def dfs(v: str) -> bool:
        if v in pilha:  
            return True
        if v in visitado:  
            return False

        visitado.add(v)
        pilha.add(v)

        for vizinho in graph.get(v, []):
            if dfs(vizinho):
                return True

        pilha.remove(v)
        return False

    
    for vertice in graph:
        if dfs(vertice):
            return True
    return False
