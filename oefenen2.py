def select_multiples(words: list[str], n: int) -> list[str]:
    lijst = []
    if words == []:
        return []
    for word in words:
        if len(word) % n == 0:
            lijst.append(word)
    return lijst
print(select_multiples(["kat", "fiets", "banaan", "", "huis"], 3))


# def longer_positions(first: list[str], second: list[str]) -> list[int]:
#     lijst = []
#     for i in range(len(first)):
#         if len(first[i]) > len(second[i]):
#             lijst.append(i)
#         if second[i] == "":
#             lijst.append(i)
#     return lijst
# print(longer_positions(["appel", "ik", "fiets", "", "boom"],["peer", "jij", "fiets"]))


def hide_words(sentence: str, n: int) -> str:
    string = ""
    huidig_woord = ""
    for letter in sentence:
        if letter.isalpha() != " " and letter != ".":
            huidig_woord += letter
            if len(huidig_woord) == n:
                huidig_woord == "*" * n
                string += huidig_woord
            else:
                string += huidig_woord
                huidig_woord = ""
    return string
print(hide_words("een kat loopt door het bos.", 3))

        