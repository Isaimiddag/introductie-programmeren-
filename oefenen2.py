def select_multiples(words: list[str], n: int) -> list[str]:
    lijst = []
   
       
    for word in words:
        if len(word) > 0 and len(word) % n == 0:
            lijst.append(word)
    return lijst
print(select_multiples(["kat", "fiets", "banaan", "", "huis"], 3))


def longer_positions(first: list[str], second: list[str]) -> list[int]:
    lijst = []
    for i in range(len(first)):
        if i < len(second):
            lengte = len(second[i])
        else:
            lengte = 0
        if len(first[i]) > lengte:
            lijst.append(i)
    return lijst

print(longer_positions(["appel", "ik", "fiets", "", "boom"], ["peer", "jij", "fiets"]))

def hide_words(sentence: str, n: int) -> str:
    string = ""
    huidig_woord = ""
    sterren = ""
    for letter in sentence:
        if letter != " " and letter != ".":
            huidig_woord += letter
            sterren += "*"
        else:
            if len(huidig_woord) == n:
                string += sterren
            else:
                string += huidig_woord
            string += letter
            huidig_woord = ""
            sterren = ""
    return string
print(hide_words("een kat loopt door het bos.", 3))


def remove_long_words(sentence: str, n: int) -> str:
    string = ""
    huidig_woord = ""
    for letter in sentence:
        if letter != " " and letter != ".":
            huidig_woord += letter
        else:
            if len(huidig_woord) > n:
                huidig_woord = "-"
                string += huidig_woord
                string += letter
            else:
                string += huidig_woord
                string += letter
            huidig_woord = ""
    return string
print(remove_long_words("de kinderen spelen buiten.", 5))

# dag 5
def length_groups(words: list[str], n: int) -> list[int]:
    gelijk = 0
    kleiner = 0
    groter = 0
    
    if len(words) == 0:
        return []
        
    for word in words:
        if len(word) == n:
            gelijk += 1
        elif len(word) < n:
            kleiner += 1
        elif len(word) > n:
            groter += 1
    return [kleiner, gelijk, groter]
print(length_groups(["kat", "fiets", "ik", "boom", "", "zon"], 3))

def biggest_drop(values: list[int]) -> list[int]:
    biggest_drop = 0
    index = 0
    if len(values) == 0 or len(values) ==1:
        return [-1, 0]
    for i in range(len(values)-1):
        waarde = values[i] - values[i+1] 
        if waarde >= biggest_drop:
            biggest_drop = waarde 
            index = i
    return [index, biggest_drop]
print(biggest_drop([12, 7, 9, 3, 8, 2, 5]))
            
def best_round(changes: list[int]) -> list[int]:
    actuele_stand = 0
    hoogste_stand = 0
    ronde = 0

    for i in range(len(changes)):
        actuele_stand += changes[i]

        if actuele_stand > hoogste_stand:
            hoogste_stand = actuele_stand
            ronde = i + 1

    return [hoogste_stand, ronde]
          
def shortest_valid(sentence: str, n: int) -> list[object]:
    index = 0
    aantal_woorden = 0
    huidig_woord = ""
    record = ""
    record_index = -1

    for letter in sentence:
        if letter != " " and letter != ".":
            huidig_woord += letter
        else:
            if len(huidig_woord) >= n:
                aantal_woorden += 1
                if record == "" or len(huidig_woord) < len(record):
                    record = huidig_woord
                    record_index = index
            index += 1
            huidig_woord = ""
    return [record, record_index, aantal_woorden]
print(shortest_valid("de kleine kat loopt door het bos.", 4)
)

# dag 6
def capitals_per_word(words: list[str]) -> list[int]:
    lijst  = []
    if words == []:
        return []
    for word in words:
        teller = 0
        for letter in word:
            if letter.isupper():
                teller += 1
        lijst.append(teller)
    return lijst
print(capitals_per_word(["Hallo", "UvA", "PYTHON", "fiets", ""]))

def matching_pairs(words: list[str]) -> list[list[int]]:
    lijst = []

    for i in range(len(words)):
        for j in range(len(words)):
            if i != j:
                if len(words[i]) > 0 and len(words[j]) > 0:
                    if words[i][-1] == words[j][0]:
                        lijst.append([i, j])

    return lijst

def limited_frequency(text: str, n: int) -> str:
    string = ""
    for letter in text:
        teller = 0
        for andere_letter in text:
            if letter == andere_letter:
                teller += 1
        if teller <= n:
            string += letter

    return string
                

def longest_runs(words: list[str]) -> list[int]:
    lijst = []
    for word in words:
        teller = 0
        record = 0
        for j in range(len(word)):
            if j == 0:
                teller = 1
            elif word[j] == word[j-1]:
                teller += 1
            else:
                teller = 1

            if teller > record:
                record = teller
        lijst.append(record)

    return lijst
    
    
def digits_per_word(words: list[str]) -> list[int]:
    lijst = []
    for word in words:
        teller = 0
        for char in word:
            if char.isdigit():
                teller += 1
        lijst.append(teller)
    return lijst 
print(digits_per_word(["ab12", "123", "fiets", "a1b2c3", ""]))

def unique_letters(text: str) -> str:
    string = ""
    for letter in text: 
        teller = 0 
        for andere_letter in text:
            if letter == andere_letter:
                teller += 1
        if teller <= 1:
            string += letter
    return string
print(unique_letters("programmeren"))
                
def longest_increasing_runs(rows: list[list[int]]) -> list[int]:
    lijst = []
    for row in rows:
        teller = 0
        record = 0
        for i in range(len(row)):
            if i == 0:
                teller = 1
            elif row[i] > row[i - 1]:
                teller += 1
            else:
                teller = 1

            if teller > record:
                record = teller
        lijst.append(record)

    return lijst    
print(longest_increasing_runs([[1,2,4,5,6,7,8,7,6,5,4,3], [1,2,3], [1,2,1], []]))


#dag 7
def move_digits(text: str) -> str:
    string = ""
    for char in text:
        if char.isdigit():
            string = char + string 
        else:
            string += char
    return string
print(move_digits("a1bc2d3e"))

def separate_duplicates(text: str, separator: str) -> str:
    string = ""
    for i in range(len(text)):
        if i > 0 and text[i-1] == text[i]:
            string += separator
        string += text[i]
        
    return string
print(separate_duplicates("aaabbcccc", "*"))
      
            
def build_message(a: str, b: str, instructions: str) -> str:
    string = ""
    for i in range(len(instructions)):
        if (instructions[i] == "A" or instructions[i] == "X") and i < len(a):
            string += a[i]

        if (instructions[i] == "B" or instructions[i] == "X") and i < len(b):
            string += b[i]
    return string
print(build_message("abcdef", "1234", "AXBXBA"))
            
def mask_longest_runs(words: list[str]) -> list[str]:
    lijst = []
    for word in words:
        teller = 0
        record = 0
        string = ""
        reeks = ""
        # Fase 1: bepaal de maximale lengte
        for i in range(len(word)):
            if i == 0:
                teller = 1
            elif word[i] == word[i-1]:
                teller += 1
            else:
                teller = 1

            if teller > record:
                record = teller

        # Fase 2: bouw de nieuwe string
        for i in range(len(word)):
            if i == 0 or word[i] == word[i-1]:
                reeks += word[i]
            else:
                if len(reeks) == record:
                    string += "*"
                else:
                    string += reeks

                reeks = word[i]
        # Verwerk de laatste reeks
        if reeks != "":
            if len(reeks) == record:
                string += "*"
            else:
                string += reeks
        lijst.append(string)
    return lijst


def mark_changes(text: str, separator: str) -> str:
    string = ""
    for i in range(len(text)):
        
        if i > 0 and text[i-1] != text[i]:
            string += separator
            string += text[i]
        else:
            string += text[i]
    return string
print(mark_changes("aaabbc", "-"))

def select_characters(a: str, b: str, choices: list[int]) -> str:
    string = ""
    for i in range(len(choices)):
        if (choices[i] == 2 or choices[i] == 3) and i < len(b):
            string += b[i]
        if (choices[i] == 1 or choices[i] == 3) and i < len(a):
            string += a[i]
        if choices[i] == 0:
            string += ""
    return string
print(select_characters("ab", "1234", [3, 3, 3, 3]))

def longest_run_text(words: list[str]) -> list[str]:
    lijst = []

    for word in words:
        record = ""
        huidige_reeks = ""
        for i in range(len(word)):
            if i == 0:
                huidige_reeks = word[i]
            elif word[i] == word[i-1]:
                huidige_reeks += word[i]
            else:
                huidige_reeks = word[i]
            if len(huidige_reeks) > len(record):
                record = huidige_reeks
        lijst.append(record)
    return lijst
print(longest_run_text(["aaabbc", "appel", "aabb", "fiets", ""]))


# woord = ""
# zin = "De kat slaapt."
# for letter in zin: 
#     if letter != " " and letter != ".":
#         woord += letter
#     else:
#         print(woord)
     
def middle_letters(sentence: str) -> str:
    string = ""
    tijdelijke = ""

    for i in range(len(sentence)):
        if sentence[i] != " " and sentence[i] != ".":
            tijdelijke += sentence[i]

        else:
            if len(tijdelijke) % 2 == 1:
                midden = len(tijdelijke) // 2
                string += tijdelijke[midden]

            tijdelijke = ""

    return string
print(middle_letters("Hallo ik ben isai en ike vind voetbal tof."))


def two_capital_positions(sentence: str) -> list[int]:
    lijst = []
    teller = 0
    index = 0
    for letter in sentence:
        if letter != " " and letter != ".":
            if letter.isupper():
                teller += 1
            
        else:
            if teller == 2:
                lijst.append(index)
                
            index += 1
            teller = 0
          
    return lijst 
print(two_capital_positions("HAllo ik Ben IsaI."))
            
def sandwich_positions(text: str) -> list[int]:
    lijst = []
    for i in range(len(text) -3):
        if text[i] == text[i+3] and text[i + 1] == text[i + 2] and text[i] != text[i + 1]:
            lijst.append(i)
    return lijst
print(sandwich_positions("aaaa"))
            
def almost_palindrome(word: str) -> bool:
    teller = 0
    for i in range(len(word) // 2):
        if word[i] != word[len(word)-1-i]:
            teller += 1
    if teller == 1:
        return True 
    else:
        return False
print(almost_palindrome("abca"))

# dag 11
def sign_changes(values: list[int]) -> list[int]:
    lijst = []
    for i in range(len(values)-1):
        if values[i] > 0 and values[i+1] < 0 or values[i] < 0 and values[i+1] > 0:
            lijst.append(i+1)
        
            
    return lijst 
print(sign_changes([4, -2, -7, 3, 0, -5, 8]))


def isolated_parity(values: list[int]) -> list[int]:
    lijst = []
    if values[0] % 2 == 0 and values[1] % 2 != 0 or values[0] % 2 != 0 and values[1] % 2 == 0 :
        lijst.append(0)
    for i in range(1,len(values)-1):
        if values[i] % 2 == 0 and values[i-1] % 2 != 0 and values[i+1] % 2 != 0:
            lijst.append(i)
        elif values[i] % 2 != 0 and values[i-1] % 2 == 0 and values[i+1] % 2 == 0:
            lijst.append(i)
    if values[-1] % 2 == 0 and values[-2] % 2 != 0 or values[-1] % 2 != 0 and values[-2] % 2 == 0 :
        lijst.append(len(values)-1)
    return lijst 
print(isolated_parity([2, 5, 8, 10, 3, 6]))

def unstable_measurements(values: list[int], n: int) -> list[object]:
    lijst = []
    teller = 0
    for i in range(1, len(values)-1):
        if values[i] - values[i+1] > n and values[i] - values[i-1] > n:
            lijst.append(i)
        else:
            teller += 1
    return [lijst, teller]
print(unstable_measurements([2, 9, 3, 5, 12, 4], 5))
            
def longer_than_neighbours(sentence: str) -> list[int]:
    lijst = []
    huidig_woord = ""
    woord_index = 0

    links = 0
    midden = 0
    for letter in sentence:
        if letter != "." and letter != " ":
            huidig_woord += letter
        else:
            rechts = len(huidig_woord)
            if woord_index >= 2:
                if midden > links and midden > rechts:
                    lijst.append(woord_index - 1)
            links = midden
            midden = rechts
            woord_index += 1
            huidig_woord = ""

    return lijst


















































































































































