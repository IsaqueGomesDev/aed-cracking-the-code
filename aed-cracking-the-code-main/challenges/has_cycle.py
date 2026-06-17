def has_cycle(graph: dict[str, list[str]]) -> bool:
    visitados = set()
    caminho = set()

    def dfs(no):
        visitados.add(no)
        caminho.add(no)

        for vizinho in graph.get(no, []):

            if vizinho not in visitados:

                if dfs(vizinho):
                    return True

            elif vizinho in caminho:
                return True

        caminho.remove(no)

        return False

    for no in graph:

        if no not in visitados:

            if dfs(no):
                return True

    return False
