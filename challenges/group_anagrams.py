from collections import defaultdict

def group_anagrams(words: list[str]) -> list[list[str]]:
    grupos: dict[str, list[str]] = defaultdict(list)
    for palavra in words:
        chave = "".join(sorted(palavra))
        grupos[chave].append(palavra)
    resultado = [sorted(grupo) for grupo in grupos.values()]
    return sorted(resultado)
