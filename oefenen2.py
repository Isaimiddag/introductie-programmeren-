def select_multiples(words: list[str], n: int) -> list[str]:
    lijst = []
    if words == []:
        return []
    if word == " ":
        return ""
    for word in words:
        if len(word) % n == 0:
            lijst.append(word)
    return lijst
print(select_multiples(["kat", "fiets", "banaan", "", "huis"], 3))
