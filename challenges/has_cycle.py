def has_cycle(graph: dict[str, list[str]]) -> bool:

    explorado = set()
    pilha = set()

    def dfs(no):
        if no in pilha:
            return True
        
        if no in explorado:
            return False

        pilha.add(no)

        for vizinho in graph.get(no,[]):
            if dfs(vizinho):
                return True

        pilha.remove(no)
        explorado.add(no)

        return False
    
    for vertice in graph:
        if vertice not in explorado:
            if dfs(vertice):
                return True
    return False