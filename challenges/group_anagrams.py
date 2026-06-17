def group_anagrams(words: list[str]) -> list[list[str]]:
    anagrama = {}

    for palavra in words:
        key = "".join(sorted(palavra))

        if key not in anagrama:
            anagrama[key] = [palavra]
        
        else:
            anagrama[key].append(palavra)

    return list(anagrama.values())
