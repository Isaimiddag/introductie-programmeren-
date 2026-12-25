def select_multiples(words: list[str], n: int) -> list[str]:
    lijst = []
    for word in words:
        if word % 3 == 0:
            lijst.append(word)
    return lijst
print(select_multiples(["hallo", "ppa", "voetba", "ha"]))