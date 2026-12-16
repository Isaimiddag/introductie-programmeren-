# # #1
# # def absolute_difference(a : int, b: int) -> int:
# #     difference = abs(a - b)
# #     return difference
# # #2
# # def is_even(n: int) ->bool:
# #     if n % 2 == 0:
# #         return True
# #     else:
# #         return False
# #  #3      
# # def discount(age: int) -> bool:
# #     if age < 12: 
# #         return True
# #     elif age >= 65:
# #         return True
# #     else:
# #         return False
# # #4   
# # def sum(n: int) -> int:
# #     total = 0
# #     for i in range(1, n + 1):
# #         total += i
# #     return total

# # #5
# # def count_words(words: list[str], target: str) -> int:
# #     count = 0 
# #     for word in words:
# #         if word == target:
# #             count += 1
# #     return count
# # #6
# # def maximum(numbers: list[int]) -> int:
# #     huidige_max = numbers[0]
# #     for number in numbers:
# #         if number > huidige_max:
# #             huidige_max = number
# #     return huidige_max
    
# # #7
# # def even_numbers(numbers: list[int]) -> list[int]:
# #     even_numbers = []
# #     for number in numbers: 
# #         if number % 2 == 0:
# #             even_numbers.append(number)
# #     return even_numbers
# # #8
# # def meal(time: str) -> str:
# #     uur, minuten = time.split(":")
# #     uur = int(uur)
# #     minuten = int(minuten)
# #     tijd = uur * 60 + minuten
# #     if tijd >= 420 and tijd <= 480:
# #         return "breakfast"
# #     elif tijd >= 720 and tijd <= 780:
# #         return "lunch"
# #     elif tijd >= 1080 and tijd <= 1140:
# #         return "dinner"
# #     else:
# #         return "unknown"

# #1
# def count_a(text: str) -> int:
#     count = 0
#     for char in text: 
#         if char == "a":
#             count += 1
#     return count
# #2
# def average(numbers: list[int]) -> float:
#     totaal = sum(numbers)
#     aantal = len(numbers)
#     average = totaal / aantal
#     return round(average, 2)
# #3
# def index_max(numbers: list[int]) -> int:
#     huidige_max = numbers[0]
#     for number in numbers:
#         if number > huidige_max:
#             huidige_max = number
#     return numbers.index(huidige_max)
# #4
# def long_words(words: list[str]) -> list[str]:
#     new_list = []
#     for word in words:
#         if len(word) > 4:
#             new_list.append(word)
#     return new_list
# #5
# def passed(grades: list[float]) -> bool:
#     for grade in grades:
#         if grade < 4:
#             return False
#     if sum(grades) / len(grades) >= 5.5:
#         return True
#     return False
# #6
# def count_words(sentence: str) -> str:
#     spaties = 0 
#     for word in sentence:
#         if word == " ":
#             spaties += 1
#     aantal_woorden = spaties + 1
#     return aantal_woorden
# #7
# def sum_to_n_while(n: int) -> int:
#     total = 0
#     i = 1
#     while i <= n:
#         total += i
#         i +=1
#     return total
# #8
# def is_palindrome(word: str) -> bool:
#     if word == word[::-1]:
#         return True
#     return False
        
# # 9
# def second_largest(numbers: list[int]) -> int:
#     numbers.sort()
#     return numbers[-2]
# #10
# def discounted_price(price: float, age: int) -> float:
#     if age < 12: 
#         price = price * 0.8
#     elif age >= 65:
#         price = price * 0.9
#     else:
#         price = price
        
#     return price
# #1
# def first_a(text: str) -> int:
#     return text.index("a")
# #2
# def sum_even(n: int) ->int:
#     total = 0
#     even = []
#     for n in range(0, n+1):
#         if n % 2 == 0:
#             even.append(n)
#     return sum(even)
# #3
# def index_of_min(numbers: list[int]) -> int:
#     huidige_min = numbers[0]
#     for number in numbers:
#         if number < huidige_min:
#             huidige_min = number
#     return nuumbers.index(huidige_min)
# #4
# def count_max(numbers: list[int]) -> int:
#     count = 0
#     maximum = max(numbers)
#     for number in numbers:
#         if number == maximum:
#             count +=1
#     return count
# #5
# def countdown(n:int) -> list[int]:
#     result = []
#     while n >= 1:
#         result.append(n)
#         n -= 1
#     return result

# #6
# def middle(numbers: list[int]) -> int:
#     aantal = len(numbers)
#     mid = aantal // 2
#     return numbers[mid]
# #9
# def reverse_list(numbers: list[int]) -> list[int]:
#     result = [] 
#     i = len(numbers) -1
#     while i >= 0:
#         result.append(numbers[i])
#         i -+ 1
#     return result

# def encrypt(s: str) -> str:
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     resultaat = ""
#     for letter in s:
#         for i in range(len(alfabet)):
#             if letter == alfabet[i]:
#                 positie = i
#                 nieuwe_postie = 25 - i
#                 nieuwe_letter = alfabet[nieuwe_postie]
#                 resultaat += nieuwe_letter
#     return resultaat
    
# def vowely_words(words: list[str]) -> list[str]:
#     resultaat = []
#     klinkers = "aeiou"

#     for woord in words:
#         aantal_klinkers = 0

#         for letter in woord:
#             if letter.lower() in klinkers:
#                 aantal_klinkers += 1

#         if aantal_klinkers >= 2:
#             resultaat.append(woord)

# #1
# def shortest_word_length(s: str) -> int:
#     huidig_woord = 0
#     kortste_woord = 0
#     aantal_woorden = 0
#     for letter in s:
#         if letter != " ":
#             huidig_woord += 1
#         else:
#             if aantal_woorden == 0 or huidig_woord < kortste_woord:
#                 kortste_woord = huidig_woord
#             aantal_woorden += 1
#             huidig_woord = 0
#     if aantal_woorden == 0 or huidig_woord < kortste_woord:
#         kortste_woord = huidig_woord

#     return kortste_woord
# #2
# def shift_forward(s: str) ->str :
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     resultaat = ""
#     for letter in s:
#         for i in range(len(alfabet)):
#             if letter == alfabet[i]:
#                 positie = i
#                 nieuwe_positie = (positie + 1) % 26 
#                 nieuwe_letter = alfabet[nieuwe_positie]
#                 resultaat += nieuwe_letter
#     return resultaat
    
# #3
# def three_vowel_words(words: list[str]) -> list[str]:
#     lijst = []
#     klinkers = "aeiouAEIOU"
#     for word in words: 
#         aantal_klinkers = 0
#         for letter in word:
#             if letter in klinkers:
#                 aantal_klinkers += 1
                
#         if aantal_klinkers == 3:
#             lijst.append(word)
#     return lijst
    
    
# #4
# def longer_than_average(words: list[str]) -> list[str]:
#     lijst = []
#     totaal_letters = 0
#     aantal_woorden = 0
#     for word in words:
#         aantal_letters = 0
        
#         for letter in word:
#             if letter.isalpha():
#                 aantal_letters += 1
#         totaal_letters += aantal_letters
#         aantal_woorden += 1
#     gemiddelde = totaal_letters / aantal_woorden
    
#     lijst = []
#     for word in words:
#         aantal_letter = 0

#         for letter in word:
#             if letter.isalpha():
#                 aantal_letter += 1

#         if aantal_letter > gemiddelde:
#             lijst.append(word)

#     return lijst

# #5
# # (aantal klinkers × 2) + aantal medeklinkers
# def word_score(word: str) ->int:
#     klinkers = "aeiouAEIOU"
#     aantal_klinkers = 0 
#     medeklinkers = 0
#     for letter in word:
#         if letter in klinkers:
#             aantal_klinkers += 1
#         else:
#             medeklinkers +=1
        
#     score = (aantal_klinkers *2) + medeklinkers
#     return score
# #6
# def same_letter(a: str, b:str) -> bool:
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     for letter in alfabet:
#         count_a = 0
#         count_b = 0
#         for teken in a:
#             if teken == letter:
#                 count_a += 1
#         for teken in b:
#             if teken == letter:
#                 count_b += 1
#         if count_a != count_b:
#             return False
#         else:
#             return True
                
# #1
# def count_long_words(words: list[str], minimum: int) -> int:
#     """
#     >>> count_long_words(["kat", "hallo", "ik", "poep"], 5)
#     1
#     >>> count_long_words(["HALLO", "ik", "hoi"], 2)
#     3
#     >>> count_long_words(["poep", "bal", "vless"], 8)
#     0
#     """
#     aantal_woorden = 0
#     for word in words:
#         if len(word) >= minimum:
#             aantal_woorden +=1 
#     return aantal_woorden
# #2            
# def replace_vowels(word: str) -> str:
#     """
#     >>> replace_vowels("Hallo")
#     'H*ll*'
#     >>> replace_vowels("ho")
#     'h*'
#     >>> replace_vowels("a")
#     '*'
#     >>> replace_vowels("b")
#     'b'
#     """
#     new_word = ""
#     klinkers = "aeiouAEIOU"
#     for letter in word:
#         if letter in klinkers:
#             letter = "*"
#         else:
#             letter = letter
#         new_word += letter
            
#     return new_word
# #3
# def average_word_length(words: list[str]) -> float:
#     aantal_woorden = len(words)
#     aantal_letters = 0 
#     for word in words:
#         for letter in word:
#             if letter.isalpha():
#                 aantal_letters +=1
    
#     score = aantal_letters / aantal_woorden
#     return score
    
# #4
# def longest_consonant_word(words: list[str]) -> str:
#     klinkers = "aeiouAEIOU"
#     langste = ""
#     for word in words:
#         bevat_klinker = False
#         for letter in word:
#             if letter in klinkers:
#                 bevat_klinker = True
#         if not bevat_klinker: 
#             if len(word) > len(langste):
#                     langste = word
                    
#     return langste
# #5
# def word_count(sentence: str) -> int:
#     aantal_spaties = 0
#     for char in sentence:
#         if char == " ":
#             aantal_spaties += 1
#     aantal_woorden = aantal_spaties + 1
#     return aantal_woorden
    
# #6
# def shift_by_one(word: str) -> str:
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     resultaat = ""
#     for letter in word:
#         for i in range(len(alfabet)):
#             if letter == alfabet[i]:
#                 positie = i
#                 nieuwe_positie = (positie + 1) % 26 
#                 nieuwe_letter = alfabet[nieuwe_positie]
#                 resultaat += nieuwe_letter
#     return resultaat
# #7
# def two_vowel(words: list[str]) -> list[str]:
#     klinkers= "aeiouAEIOU"
#     new_list = []
#     for word in words:
#         aantal_klinkers = 0
#         for letter in word:
#             if letter in klinkers:
#                 aantal_klinkers +=1
#         if aantal_klinkers == 2:
#             new_list.append(word)
#     return new_list
# #9
# POINTS = [1,2,3,4,5]
# LETTERS = "abcde"
# def compute_word_score(word: str) -> int:
#     score = 0
#     for letter in word:
#         if letter == "a":
#             score +=1
#         elif letter == "b":
#             score += 2
#         elif letter == "c":
#             score += 3
#         elif letter == "d":
#             score+= 4
#         elif letter =="e":
#             score += 5
#         else:
#             score += 0
#     return score

# #10
# def same_letters(a:str, b:str) -> bool:
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     for letter in alfabet:
#         aantal_a = 0
#         aantal_b = 0
#         for teken in a:
#             if teken == letter:
#                 aantal_a +=1
#         for teken in b:
#             if teken == letter:
#                 aantal_b +=1
# #         if aantal_a != aantal_b:
# #             return False
# #         else:
# #             return True

# def count_short_words(words: list[str], maximum: int) -> int:
#     """
#     >>> count_short_words(["hallo", "ik", "jo"], 1)
#     0
#     >>> count_short_words(["Ha", "hoi"] ,5)
#     2
#     >>> count_short_words(["ik"], 4)
#     1
#     """
#     aantal_woorden = 0
#     for word in words: 
#         if len(word) <= maximum:
#             aantal_woorden +=1
#     return aantal_woorden

# def remove_vowels(word: str) -> str:
#     """
#     >>> remove_vowels("hallo")
#     'hll'
#     >>> remove_vowels("ho")
#     'h'
#     >>> remove_vowels("ik")
#     'k'
#     """
#     klinkers = "aeiouAEIOU"
#     new_word = ""
#     for letter in word:
#         if letter not in klinkers:
#             new_word += letter
#     return new_word


# def totaal_letters(words: list[str]) -> int:
#     """
#     >>> total_letters(["hoi", "doei"])
#     7
#     >>> totaal_letters(["ik"])
#     2
#     >>> totaal_letters(["kat", "pap"])
#     6
#     """
#     totaal = 0
#     for word in words:
#         for letter in word:
#             if letter.isalpha():
#                 totaal += 1
#     return totaal
    
# def shortest_vowel_word(words: list[str]) -> str:
#     klinkers = "aeiouAEIOU"
#     shortest = ""
#     woorden_klinker = []
#     for word in words:
#         for letter in word:
#             if letter in klinkers:
#                 woorden_klinker.append(word)
#     for word in woorden_klinker:
#         woorden_klinker[0] = shortest
#         if len(word) < len(shortest):
#             shortest = word
#     return shortest

# def space_count(sentence: str) -> int:
#     aantal_spaties = 0
#     for char in sentence:
#         if char == " ":
#             aantal_spaties += 1
#     return aantal_spaties

# def shift_by_two(word: str) -> str:
#     alfabet = "abcdefghijklmnopqrstuvwxyz"
#     new_word = ""
#     for letter in word:
#         for i in range(len(alfabet)):
#             if i == letter:
#                 new_letter = (i + 2) % 26
#                 new_word.append(new_letter)
#     return new_word
    
# def three_consonant_words(words: list[str]) -> list[str]:
#     klinkers = "aeiouAEIOU"
#     aantal_medeklinkers = 0
#     new_list = []
#     for word in words:
#         aantal_medeklinkers = 0
#         for letter in word:
#             if letter not in klinkers:
#                 aantal_medeklinkers += 1
#         if aantal_medeklinkers == 3:
#             new_list.append(word)
        
#     return new_list

            
 
# def count_uppercase(word:str) -> int:
#     count = 0
#     uppercases = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#     for letter in word:
#         if letter in uppercases:
#             count += 1
#     return count

# def words_with_four_letters(words: list[str]) -> list[str]:
#     result = []
#     for word in words:
#         aantal_letters = 0
#         for letter in word:
#             aantal_letters +=1
#         if aantal_letters == 4:
#             result.append(word)
#     return result
# print(words_with_four_letters(["hallo", "boom", "auto" ]))

# def shortest_word(words: list[str]) -> str:
#     kortste = words[0]
#     for word in words:
#         if len(word) < len(kortste):
#             kortste = word
#         if len(word) < len(kortste):
#             kortste = word
#     return kortste

# def one_vowel_words(words: list[str]) -> list:
#     klinkers = "aeiou"
#     result = []
#     for word in words:
#         aantal_klinkers = 0 
#         for letter in word:
#             if letter in klinkers:
#                 aantal_klinkers +=1
#         if aantal_klinkers == 1:
#             result.append(word)
#     return result
        

            
       
# def tweede_letter(woord):
#     return woord[1]

# def laatste_letter(woord):
#     return woord[-1]
    
# def derde_getal(getallen):
#     return getallen[2]

# def print_getallen():
#     for i in range(5):
#         print(i)
        
# def som_tot_vijf(getal):
#     som = 0
#     for i in range(5):
#         som += i
#     return som
        

# def tel_letters(woord):
#     return len(woord)

# def alle_letters(woord):
#     lijst = []
#     for i in range(len(woord)):
#         lijst.append(woord[i])

# def posities(woord):
#     lijst = []
#     for i in range(len(woord)):
#         lijst.append(i)
#     return lijst
        
# def letters_met_index(woord):
#     for i in range(len(woord)):
#         print(i, woord[i])

# def klinkers(woord):
#     lijst = []
#     klinkers = "aeiou"
#     for letter in (woord):
#         if letter in klinkers: 
#             lijst.append(letter)
#     return lijst
        
# def posities_van_a(woord):
#     lijst = []
#     for i in range(len(woord)):
#         if woord[i] == "a":
#             lijst.append(i)
#     return lijst
# print(posities_van_a("halloa"))

# def posities_van_klinkers(woord):
#     lijst = []
#     klinkers = "aeiou"
#     for i in range(len(woord)):
#         if woord[i] in klinkers:
#             lijst.append(i)
#     return lijst


# def hoofdletters_posities(woorden):
#     lijst = []
    
#     for i in range(len(woorden)):
#         if woorden[i][0].isupper():
#             lijst.append(i)
#     return lijst
# print(hoofdletters_posities(["Hallo", "hoi", "Hha", "pp", "Poeo"]))
    

# def eerste_letter(woorden: list) -> list[str]:
#     lijst = []
#     for letter in woorden:
#         lijst.append(letter[0])
#     return lijst

# print(eerste_letter(["fiets", "auto", "trein"]))

# def posities_van_e(woord: str) -> list[str]:
#     lijst = []
#     for i in range(len(woord)):
#         if woord[i] == "e":
#             lijst.append(i)
#     return lijst
# print(posities_van_e("element"))

# def woorden_met_hoofdletter(woorden: list) -> list[str]:
#     lijst = []
#     for i in range(len(woorden)):
#         if woorden[i][0].isupper():
#             lijst.append(i)
#     return lijst
# print(woorden_met_hoofdletter(["Amsterdam", "fiets", "Utrecht", "boot"]))
    
    
# def alle_klinkers(woord):
#     lijst = []
#     klinkers = "aeiou"
#     for letter in woord:
#         if letter in klinkers:
#             lijst.append(letter)
#     return lijst
# print(alle_klinkers("programmeren"))

# def combineer(namen, leeftijden): 
#     lijst = []
#     for i in range(len(namen, leeftijden)):
#         lijst.append(namen[i] , leeftijden[i])
#     return lijst
# print(combineer(
# ["Jan", "Piet", "Klaas"],
# [20, 25, 18]
# ))
#1
# def lange_woorden(woorden):
#     lijst = []
#     for i in range(len(woorden)):
#         if len(woorden[i]) >= 5:
#             lijst.append(i)
#     return lijst
# #2
# def woorden_met_beginletter(woorden, letter):
#     lijst = []
#     for woord in woorden:
#         if woord[0] == letter:
#             lijst.append(woord)
#     return lijst
# #3
# def dubbele_letters(woord): 
#     lijst = []
#     for letter in woord:
#         for letter in range(len(woord)):
#             if woord[letter] == woord[letter +1]:
#                 lijst.append(letter[i])
#     return lijst

# #4
# def woorden_met_klinker(woorden):
#     lijst = []
#     klinkers = "aeiou"
#     for woord in woorden:
#         for letter in woord:
#             if letter in klinkers and woord not in lijst:
#                 huidig = woord
#                 lijst.append(woord)
                
#     return lijst
# print(woorden_met_klinker(["rhythm", "fiets", "auto", "sky"]))

# #5
# def rapport(namen, cijfers):
#     lijst = []
#     for naam in namen:
#         lijst.append(naam)
#     for cijfer in cijfers:
#         lijst.append(cijfer)
#     return lijst
# print(rapport(["Jan", "Piet", "Klaas"],[7.5, 4.5, 8.0]))

# #6
# def lokale_pieken(getallen):
#     lijst = []
#     for i in range(len(getallen)):
#         if getallen[i] > getallen[i-1] and getallen[i] > getallen[i+1]:
#             lijst.append(i)
#     return lijst
# print(lokale_pieken([1, 5, 2, 8, 3]))

# #7 
# def herhaal(woord, aantallen):
#     string = ""
#     for i in range(len(woord)):
#         for i in range(len(aantallen)):
#             new_string = woord[i] * aantallen[i]
#             string += new_string
#         break
#     return string
# print(herhaal("abc", [2, 1, 3]))

# #8
# def hoofdletter_posities(woorden):
#     lijst = []
#     for woord in woorden:
#         huidig_woord = ""
#         if woord[0] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
#             huidig_woord = woord
#             if len(huidig_woord) > 5:
#                 lijst.append(huidig_woord)
#     return lijst
# print(hoofdletter_posities(["Amsterdam", "fiets", "Utrecht", "Kat"]))
       
# #9
# def tussen_a(woord):
#     lijst = []
#     for i in range(len(woord)):
#         if woord[i] == woord[i-1] and woord[i] == woord[i+1] and woord[i] is not woord[-1] or woord[0]:
#             lijst.append(woord[i])
#     return lijst
# print(tussen_a("baard"))

# #10
# def select_containing(words, letters):
#     for word in words:
#         for char in word:
#             if char in letters: 
   
   
#1             
# def lowercase_words(words: list[str]) -> list[str]:
#     lijst = []
#     for word in words:
#             if word[0].islower():
#                 lijst.append(word)
#     return lijst
# print(lowercase_words(["Appel", "banaan"]))
# #2
# def even_positions(numbers: list[int]) -> list[int]:
#     lijst = []
#     for i in range(len(numbers)):
#         if numbers[i] % 2 == 0:
#             lijst.append((i))
#     return lijst
# print(even_positions([1,2,3,4,8,2,1]))
    
# #3
# def remove_digits(s: str) -> str:
#     string = ""
#     for char in s:
#         if char.isdigit():
#             string += char
            
#     return string
# print(remove_digits("hallo121"))

# #4 
# def count_long_words(sentence: str) -> int:
#     count_letter = 0
#     aantal_woorden = 0
#     for word in sentence:
#         huidig_woord
#         for letter in word:
#             count_letter += 1
#             if letter == " ":
#                 hallo
#     if count_letter >= 5:
#         aantal_woorden +=1
#     return aantal_woorden


# #5
# def multiply_values(values: list[int], factors: list[int]) -> list[int]:
#     lijst = []
#     for i in range(len(values)):
#         antwoord = values[i] * factors[i]
#         lijst.append(antwoord)
#     return lijst
# print(multiply_values([2,4,5,7], [2,2,2,1]))

# #6
# def shorten_words(sentence: str) -> str:
#     string = ""
#     new_word = ""
#     for word in sentence:
#         if len(word) > 4:
#             new_word = word[-1] + word[0]
#             string += new_word
#         string += new_word
#     return string
# print(shorten_words("ik studeer kunstmatige intelligentie"))
        
        
# def count_words(s: str) -> int:
#     count = 0 
#     aantal_woorden = 0
#     huidig_woord = "" 
#     for letter in s:
#         if letter != " ":
#             count += 1
#             huidig_woord += letter
#         else:
#             if len(huidig_woord) >= 5:
#                 aantal_woorden += 1
#             huidig_woord = ""
#     return aantal_woorden
# print(count_words("hallo allemaal ik ben isai"))    

# #oefentoets
# #1
# def split_long_words(words: list[str], n: int) -> list[list[str]]:
#     lang = []
#     rest = []
#     for word in words:
#         if len(word) > n:
#             lang.append(word)
#         else:
#             rest.append(word)
#     return lang, rest
# print(split_long_words(
# ['fiets', 'kat', 'universiteit', 'boek'],
#     4
# ))

# #2
# def valley_positions(values: list[int]) -> list[int]:
#     lijst = []
#     for i in range(1, len(values) -1):
#         if values[i] < values[i+1] and values[i] < values[i-1]:
#             lijst.append((i))
#     laatste = values[-1]
#     if laatste < values[-2]:
#         lijst.append(laatste)
#     eerste = values[0]
#     if eerste < values[1]:
#         lijst.append(eerste)
#     return lijst
# print(valley_positions([10, 3, 8, 2, 9]))
        


# # #oefentoets
# # #1
# # def hoofdletters(woorden):
# #     lijst = []
# #     for i in range(len(woorden)):
# #         if woorden[i][0].isupper():
# #             lijst.append(i)
# #     return lijst 
# # print(hoofdletters(["Amsterdam", "fiets", "Utrecht", "boot"]))
        
# # #2
# # def studenten_en_cijfers(namen, cijfers):
# #     lijst = []
# #     for i in range(len(namen)):
# #         lijst.append(namen[i] + ":" + str(cijfers[i]))
# #     return lijst
# # print(studenten_en_cijfers(["Jan", "Piet", "Klaas"],[7.5, 4.5, 8.0]))

# # #3
# # def dubbele_letters(woord):
# #     lijst = []
# #     for i in range(len(woord)-1):
# #         if woord[i] == woord[i+1]:
# #             lijst.append(i)
# #     return lijst
# # print(dubbele_letters("kaassouffle"))

# # #4
# # def bevat_alle_letters(words, letters):
# #     lijst = []
# #     for word in words:
# #         alles_aanwezig = True
# #         for letter in letters:
# #             if letter not in word:
# #                 alles_aanwezig = False
# #         if alles_aanwezig:
# #             lijst.append(word)
# #     return lijst
# # print(bevat_alle_letters(["appel", "vla", "kaas", "fiets"], "la"))

# # #5
# # def pieken(getallen):
# #     lijst =[]
# #     for i in range(1, len(getallen)-1):
# #         if getallen[i] > getallen[i+1] and getallen[i] > getallen[i-1]:
# # #             lijst.append(i)
# # #     return lijst
# # print(pieken([1, 5, 2, 8, 3]))
        
# # #6
# # def herhaal(woord, aantallen):
# #     string = ""
# #     for i in range(len(woord)):
# #         string += woord[i] * aantallen[i]
# #     return string

# # #7 
# # def klinkers_na_medeklinker(woord):
# #     klinkers = "aeiouAEIOU"
# #     lijst = []
# #     for i in range(1, len(woord)):
# #         if woord[i] in klinkers and woord[i-1] not in klinkers:
# #             lijst.append(i)
# #     return lijst
# # print(klinkers_na_medeklinker("fiets"))
        
# # #8
# # def woorden_tussen_5_en_8(woorden):
# #     lijst = []
# #     for i in range(len(woorden)):
# #         if len(woorden[i]) >= 5 and len(woorden[i]) <= 8:
# #                 lijst.append(i)
# #     return lijst
# # print(woorden_tussen_5_en_8(["kat", "fiets", "programmeren", "auto", "treinen"]))

# #oefentoets
# #1
# def split_uppercase(words):
#     lijst_hoofd = []
#     lijst_overig = []
#     for word in words:
#         if word[0].isupper():
#             lijst_hoofd.append(word)
#         else:
#             lijst_overig.append(word)
#     return lijst_hoofd, lijst_overig
# print(split_uppercase(["Amsterdam", "fiets", "Utrecht", "boot"]))
    
# #2
# def positions_of_char(s, char):
#     lijst =[]
#     for i in range(len(s)):
#         if char == s[i]:
#             lijst.append((i))
#     return lijst
# print(positions_of_char("aardappel", "a"))

# #3
# def local_peaks(values):
#     lijst = []
#     for i in range(1, len(values) -1):
#         if values[i] > values[i+1] and values[i] > values[i-1]:
#             lijst.append(i)
#     return lijst
# print(local_peaks([1, 5, 2, 8, 3]))

# #4
# def repeat_chars(s, counts):
#     string = ""
#     for i in range(len(s)):
#         string += s[i] * counts[i]
#     return string
# print(repeat_chars("abc", [2, 1, 3]))

# #5
# def reverse_long_words(words):
#     lijst = []
#     for word in words:
#         if len(word) >= 5:
#             word = word[::-1]
#             lijst.append(word)
#         else:
#             lijst.append(word)
#     return lijst
# print(reverse_long_words(["fiets", "kat", "programmeren"]))

# #6
# def select_containing(words, letters):
#     lijst = []
#     for word in words:
#         alles_aanwezig = True
#         for letter in letters:
#             if letter not in word:
#                 alles_aanwezig = False
#         if alles_aanwezig:
#             lijst.append(word)
#     return lijst
# print(select_containing(["appel", "vla", "kaas", "fiets"],"la"))
        
# #7
# def valleys(values):
#     lijst = []
#     for i in range(1, len(values) -1 ):
#         if values[i] < values[i+1] and values[i] < values[i-1]:
#             lijst.append(i)
#     return lijst
# print(valleys([5, 1, 4, 2, 8]))

# #8
# def capatalize_positions(words):
#     lijst = []
#     for i in range(len(words)):
#         if words[i][0].isupper() and len(words[i])> 5:
#             lijst.append(i)
#     return lijst
# print(capatalize_positions(["Amsterdam", "Kat", "Utrecht", "boom"]))

# #9
# def double_letters(word):
#     lijst = []
#     for i in range(len(word)-1):
#         if word[i] == word[i+1]:
#             lijst.append(i)
#     return lijst
# print(double_letters("kaassouffle"))

# #10
# def words_with_exactly_two_vowels(words):
#     klinkers = "aeiouAEIOU"
#     lijst = []
#     for word in words:
#         count = 0
#         for letter in word:
#             if letter in klinkers:
#                 count += 1
#         if count == 2:
#             lijst.append(word)
#     return lijst
# print(words_with_exactly_two_vowels(["fiets", "kat", "boom", "trein"]))
            
                
# def group_by_length(words: list[str]) -> list[list[str]]:
#     lang = []
#     kort = []
#     for word in words:
#         if len(word) >= 5:
#             lang.append(word)
#         else:
#             kort.append(word)
#     return [kort, lang]
# print(group_by_length(['kat', 'fiets', 'boom', 'aardbei']))

# def valley_positions(values: list[int]) -> list[int]:
#     if len(values) == 1:
#         return [0]
#     lijst = []
#     for i in range(1, len(values) -1):
#         if values[i] < values[i-1] and values[i] < values[i+1]:
#             lijst.append((i))
            
#     laatste = values[-1]
#     if laatste < values[-2]:
#         lijst.append(-1)
        
#     eerste = values[0]
#     if eerste < values[1]:
#         lijst.append(0)
#     return lijst
# print(valley_positions([10, 4, 9, 2, 7]))

# def expand_numbers(numbers: list[int]) -> str:
#     string = ""
#     for i in range(len(numbers)):
#         string += str(numbers[i]) * numbers[i]
#     return string
# print(expand_numbers([8, 1, 0, 2]))      
 
# def remove_consecutive_duplicates(s: str) ->str:
#     if s == "":
#         return ""
#     string = ""
#     for i in range(len(s)-1):
#         if s[i] != s[i+1]:
#             string += s[i] 
#     laatste = s[-1]
#     string += laatste
    
#     return string
# print(remove_consecutive_duplicates('aaabbbcca'))

# def words_with_exactly(words, letter, n):
#     lijst = []
    
#     for word in words:
#         count = 0 
#         for char in word:
#             if char == letter:
#                 count += 1
#         if count == n:
#             lijst.append(word)
#     return lijst
# print(words_with_exactly(['appel', 'peer', 'banaan', 'druif'], 'e', 2))
        
# #bonus 1
# def mirror_digits(values: list[int]) -> list[int]:
#     lijst = []
#     for value in values:
#         if value > 0:
#             value = str(value)[::-1]
#             new_value = value
#             lijst.append(new_value)
#     return lijst
# print(mirror_digits([21, 704, 8]))

# #bonus 2
# def common_letters(a, b):
#     string = ""
#     for letter in a:
#         if letter in b and  letter not in string:
#             string += letter
#     return string
# print(common_letters("appel", "lepel"))

# def ends_with_same(words):
#     lijst = []
#     for word in words:
        
#         if word[0] == word[-1]:
#             lijst.append(word)
#     return lijst
# print(ends_with_same(['lepel', 'kat', 'kok', 'boom']))
      
# def peak_positions(values):
#     lijst = []
#     for i in range(1, len(values) -1):
#         if values[i] > values[i+1] and values[i] > values[i-1]:
#             lijst.append(i)
#     if values[0] > values[1]:
#         lijst.append(0)
#     if values[-1] > values[-2]:
#         lijst.append(len(values)-1)
#     return lijst
# print(peak_positions([12, 8, 5, 10, 11]))

# def build_stairs(numbers):
#     string = ""
#     for number in numbers:
#         for i in range(number):
#             string += str(number)
#     return string
# print(build_stairs([1, 3, 2]))
        
# def keep_first_occurence(s: str) -> str:
#     string = ""
#     for letter in s:
#         if letter not in string:
#             string += letter
#     return string
# print(keep_first_occurence('bananen'))
                
# def words_longer_than(words, n):
#     lijst = []
#     for word in words:
#         if len(word) > n:
#             lijst.append(word)
#     return lijst
# print(words_longer_than(['kat', 'fiets', 'aardbei', 'boom'],7))

# def reverse_word(words):
#     lijst = []
#     for word in words:
#         reversed_word = ""
#         for i in range(len(word)-1,-1,-1,):
#             reversed_word += word[i]
#         lijst.append(reversed_word)
#     return lijst
    
# print(reverse_word(['kat', 'boom']))
        
        
        
        
############        oefententamen            ##########
# Schrijf hier je code voor deel 1.
# Als je tussentoets al gehaald hebt: dit deel NIET maken!
# def select_not_lower(strs: list[str]) -> list[object]:
#     """
#     >>> select_not_lower([])
#     [[],]
#     select_not_lower(["hallo", "Hoi"])
#     [['Hoi'],1]
#     >>> select_not_lower(["HOI", "papa", "mama"])
#     [['HOI'], 2]
#     >>> select_not_lower(["ha", "papa", "mama"])
#     [[],3]
#     """
#     gekozen = []
#     aantal_overgeslagen = 0
#     for word in strs:
#         if word.islower():
#             aantal_overgeslagen += 1
#         else: 
#             gekozen.append(word)
#     return [gekozen, aantal_overgeslagen]
# print(select_not_lower(["ha", "papa", "mama"]))

# def zip_strings(strs: list[str]) -> str:
#     """
#     >>> zip_strings(["a", "p"])
#     'ap'
#     >>> zip_strings([])
#     ''
#     >>> zip_strings(["ad", "pe", "p"])
#     'appde'
#     >>> zip_strings(["abc", "def"])
#     'adbecf'
#     """
#     string = ""
    

#     string = ""
#     langste = 0

#     for word in strs:
#         if len(word) > langste:
#             langste = len(word)

#     for i in range(langste):
#         for word in strs:
#             if i < len(word):
#                 string += word[i]

#     return string

# print(zip_strings(["ad", "pe", "p"]))

# def remove_prefix(s: str, prefix: str) -> str:
#     """
#     >>> remove_prefix("toedeloe", "toe")
#     'deloe'
#     >>> remove_prefix("hallo", "h")
#     'allo'
#     >>> remove_prefix("hoi", "")
#     'hoi'
#     >>>remove_prefix("hoi", "ho")
#     'i'
#      """
 
    
# def most_vowely_word(sentence: str) -> str:
#     """
#     >>> most_vowely_word("ik ben isai")
#     'isai'
#     >>> most_vowely_word("ik ben")
#     'ben'
#     >>> most_vowely_word("")
#     ''
#     >>> most_vowely_word("halloo ik")
#     'halloo'
#     """
#     klinkers = "aeiouAEIOU"
#     huidig_woord = ""
#     beste_woord = ""
#     aantal_klinkers = 0
#     hoogste_aantal = -1

#     for letter in sentence + " ":
#         if letter != " ":
#             huidig_woord += letter

#             if letter in klinkers:
#                 aantal_klinkers += 1

#         else:
#             if aantal_klinkers > hoogste_aantal:
#                 hoogste_aantal = aantal_klinkers
#                 beste_woord = huidig_woord

#             huidig_woord = ""
#             aantal_klinkers = 0

#     return beste_woord
# print(most_vowely_word("halloo ik"))
                
# def select_palindromes(srts:list[str]) -> list[str]:
#     """
#     >>> select_palindromes(["hallo", "hoi"])
#     []
#     >>> select_palindromes(["hallo", "ioi"])
#     ['ioi']
#     >>> select_palindromes(["hap", "lepel"])
#     ['lepel']
#     >>> select_palindromes(["lepel", "pap"])
#     ['lepel', 'pap']
    
#     """
#     result = []
#     for word in srts:
#         if word == word[::-1]:
#             result.append(word)
        
#     return result
# # print(select_palindromes(["lepel", "pa"]))

# def select_not_lower(strs):
#     gekozen = []
#     aantal_overgeslagen = 0
#     for word in strs:
#         if word.islower():
#             aantal_overgeslagen += 1
#         else:
#             gekozen.append(word)
#     return [gekozen, aantal_overgeslagen]
# print(select_not_lower(["Roep", "maar", "HALLo"]))

# def zip_strings(strs):
#     string = ""
#     for i in range(len(strs[0])):
#         for word in strs:
#             string += word[i]
#     return string
    
# print(zip_strings(["abc", "def", "ghi"]))


# def most_vowely_word(sentence):
#     klinkers = "aeiouAEIOU"
#     beste_woord = ""
#     meeste_klinkers = 0
#     woord = ""
#     for letter in sentence + " ":
#         if letter == " ":
#             aantal = 0
#             for char in woord:
#                 if char in klinkers:
#                     aantal += 1
#             if aantal > meeste_klinkers:
#                 meeste_klinkers = aantal
#                 beste_woord = woord
#             woord = ""
#         else:
#             woord += letter
#     return beste_woord   
# print(most_vowely_word("de groene kamer"))

# def select_palindromes(strs):
#     lijst = []
#     for word in strs:
#         if word[::-1] == word:
#             lijst.append(word)
#     return lijst
# print(select_palindromes(["hallo", "pap", "mam", "hoi"]))

# def zip_strings(strs):
#     string = ""
#     for i in range(len(strs[0])):
#         for word in strs:
#             string += word[i]
#     return string
# print(zip_strings(["abc", "def", "ghi"]))
   
   
# def count_equal_letters(words):
#     count = 0
#     for woord in words:
#         for i in range(len(woord)-1):
#             if woord[i] == woord[i+1]:
#                 count += 1
#     return count
# print(count_equal_letters(["hallo", "boom"]))
            
            
# def double_words(sentence):
#     for i in range(len(sentence)-1):
#         if sentence[i] == sentence[i+1]:
#             return True
# print(double_words("ik ik ga naar huis"))

# #1
# # split_by_length(words: list[str]) -> list[list[str]]
# # Voorbeeld: ['huis', 'kat', 'school', 'a'] geeft 
# # [['huis', 'school'], ['kat', 'a']]
# def split_by_length(words: list[str]) -> list[list[str]]:
#     groter_dan_4 = []
#     rest = []
#     for word in words:
#         if len(word) > 4:
#             groter_dan_4.append(word)
#         else:
#             rest.append(word)
#     return [groter_dan_4, rest]
# print(split_by_length(['huis', 'kat', 'school', 'a']))

# # valley_positions(values: list[int]) -> list[int]
# # Voorbeeld: [5, 1, 4, 0, 3] geeft [1, 3]
# def valley_positions(values: list[int]) -> list[int]:
#     dalen = []
#     for i in range(1, len(values) -1):
#         if values[i] < values[i+1] and values[i] < values[i-1]:
#             dalen.append(i)
#     if values[0] < values[1]:
#         dalen.append(0)
#     if values[-1] < values[-2]:
#         dalen.append(len(values)-1)
#     return dalen
# print(valley_positions([5, 1, 4, 0, 3]))

# # repeat_words(s: str, counts: list[int]) -> str
# # Voorbeeld: 'aap noot mies' met counts [2, 0] geeft 'aap aap'
    
# # def repeat_words(s: str, counts: list[int]) -> str:
# #     result = ""
# #     for i in range(len(s)):
# #         deze opdracht snap ik niet
# # print(repeat_words('aap noot mies', [2, 0]))

# # reverse_short_words(sentence: str, n: int) -> str
# # Voorbeeld: 'dit is een lange zin.' met n 3 geeft 'tid si een lange niz.'
# def reverse_short_words(sentence: str, n: int) -> str:
#     result = ""
#     huidig_woord = ""
#     for letter in sentence:
#         if letter != " " and letter != ".":
#             huidig_woord += letter
#         else:
#             if len(huidig_woord) < n:
#                 result += huidig_woord[::-1]
#             else:
#                 result += huidig_woord
#             result += letter
#             huidig_woord = ""

#     return result
# print(reverse_short_words(('dit is een lange zin.'), 3))

# # select_without(words: list[str], letters: str) -> list[str]
# # Voorbeeld: ['kaas', 'appel', 'vla'] met letters 'k' geeft ['appel', 'vla']
# def select_without(words: list[str], letters: str) -> list[str]:
#     lijst = []
#     for word in words:
#         bevat_letter = False
#         for letter in letters:
#             if letter in word:
#                 bevat_letter = True
#         if not bevat_letter:
#             lijst.append(word)
          
#     return lijst
# print(select_without(['kaas', 'appel', 'vla'], "k"))


# Wat is de invoer?
# Wat is de uitvoer?
# Loop ik over woorden, letters of indexen?
# Heb ik een lijst, string of teller nodig?
# Kan ik het voorbeeld handmatig uitvoeren?
# Kan ik het algoritme eerst in gewone Nederlandse zinnen opschrijven?      
# def count_words_with_letter(words, letter):
    
#     lijst = []
#     for word in words:
#         for char in word:
#             if char == letter and word not in lijst:
#                 lijst.append(word)
#     count = len(lijst)
                
#     return count
# print(count_words_with_letter(["kaas", "appel", "vla"], "a"))

# def long_words(words: list[str], n: int) -> list[str]:
#     lijst = []
# #     for word in words:
# #         count = 0
# #         for letter in word:
# #             count += 1
# #             if count >= n and word not in lijst:
# #                 lijst.append(word)
# #     return lijst
# # print(long_words(["kaas", "ei", "appel", "vis", "isai"], 4))
            
# # def count_vowels(text: str) -> int:
# #     count = 0
# #     klinkers = "aeiouAEIOU"
# #     for letter in text:
# #         if letter in klinkers:
# #             count += 1
# #     return count
# # print(count_vowels("Hallo ik ben isai"))
    
# # def remove_duplicates(text: str) -> str:
# #     string = ""
# #     for i in range(len(text) -1):
# #         if text[i] != text[i +1 ]:
# #             string += text[i]
# #     return string
# # print(remove_duplicates("HAAAAllOo"))

# # def first_letter(text):
# #     string = ""
# #     string += text[0]
# #     for i in range(len(text)):
# #         if text[i] == " ":
# #             string += text[i+1]
# #     return string
# # print(first_letter("kunstmatige intelligentie universiteit"))


# # def reverse_words(text: str) -> str:
# #     string = ""
# #     woord = ""
# #     for letter in text:
# #         if letter == " " or letter == ".":
# #             string += woord[::-1]
# #             string += letter
# #             woord = ""
# #         else: 
# #             woord += letter
# #     string += woord[::-1]
# #     return string
# # print(reverse_words("hallo wereld"))


# # def longest_word(text):
# #     langste_woord = ""
# #     beste_tot_nu = 0
# #     huidig_woord = ""
# #     for letter in text:
# #         if letter != " ":
# #             huidig_woord += letter
# #         else:
# #             if len(huidig_woord) > beste_tot_nu:
# #                 langste_woord = huidig_woord
# #                 beste_tot_nu = len(langste_woord)
# #             huidig_woord = ""
# #     if len(huidig_woord) > beste_tot_nu:
# #         langste_woord = huidig_woord
# #     return langste_woord
# # print(longest_word("Hallo ik ben voetbal"))
                
#             ###oefentoets###

# def split_by_digit(words: list[str]) -> list[list[str]]:
#     lijst1 = []
#     lijst2 = []
#     for word in words:
#         if word != "" and word[len(word) - 1].isdigit():
#             lijst1.append(word)
#         else:
#             lijst2.append(word)

#     return [lijst1, lijst2]

# print(split_by_digit(["Hallo1", "hallo", "123", "poep", ""]))


# def record_positions(values: list[int]) -> list[int]:
#     posities = []
    
#     if len(values) == 0:
#         return posities
        
#     grootste = values[0]
#     posities.append(0)
#     for i in range(1, len(values)):
#         if values[i] > grootste:
#             posities.append(i)
#             grootste = values[i]
#     return posities

# print(record_positions([4, 7, 5, 6, 8]))


# def alternate_strings(s1: str, s2: str) -> str:
#     string = ""

#     for i in range(len(s1)):
#         string += s1[i]
#         if i < len(s2):
#             string += s2[i]
#     for i in range(len(s1), len(s2)):
#         string += s2[i]

#     return string
# print(alternate_strings("abcd", "xy"))


# def rotate_long_words(sentence: str, n: int) -> str:
#     string = ""
#     huidig_woord = ""
#     eerste_letter = ""
#     rest = ""
#     for letter in sentence:
#         if letter != " " and letter != ".":
#             if huidig_woord == "":
#                 eerste_letter = letter
#             else:
#                 rest += letter

#             huidig_woord += letter

#         else:
#             if len(huidig_woord) > n:
#                 string += rest + eerste_letter
#             else:
#                 string += huidig_woord

#             string += letter

#             huidig_woord = ""
#             eerste_letter = ""
#             rest = ""
#     return string

# print(rotate_long_words("python is leuk.", 3))
# print(rotate_long_words("appel peer banaan.", 4))



# def select_unique_words(words: list[str]) -> list[str]:
#     lijst = []
#     for word in words:
#         geldig = True
#         for i in range(len(word)):
#             for j in range(i):
#                 if word[i] == word[j]:
#                     geldig = False
#         if geldig:
#             lijst.append(word)

#     return lijst

# print(select_unique_words(["appel", "fiets", "kat", "maan"]))

# def most_vowely_word(sentence): 
#     best_word = "" 
#     best_count = -1 
#     current_word = ""

#     for char in sentence + " ":
#         if char != " ":
#             current_word += char
#         else:
#             count = 0

#             for letter in current_word.lower():
#                 if letter in "aeiou":
#                     count += 1

#             if count > best_count:
#                 best_count = count
#                 best_word = current_word

#             current_word = ""

#     return best_word
# print(most_vowely_word("de groene fie"))

def switch_case(s):
    string = ""
    for letter in s:
        if letter.isupper():
            string+= letter.lower()
        else:
            string += letter.upper()
    return string
print(switch_case("HallO Ik ben ISAI!!!"))

def remove_numbers(s):
    lijst = []
    alfabet = "abcdefghijklmnopqrstuvwxyz"
    for char in s:
        if char in alfabet:
            lijst.append(char)
    return lijst

print(remove_numbers(['1. these', '2. stories', '3. wear']))
            
def namen(s):
    lijst = []
    for woord in s:
        if woord[0].isupper():
            lijst.append(woord.lower())
    return lijst 
print(namen(['Felix', 'rubric', 'Mo', 'Kim', 'Felicity', 'onder', 'kind', 'Ferdinand']) 
)
def replace_specials(s):
    string = ""
    for char in s:
        if char.isalpha() or char.isdigit():
            string += char
        else:
            string += "_"
    return string
print(replace_specials('hello, world!'))

def volgorde(lst):
    lijst = []
    lijst.append(lst[0])
    for i in range(len(lst)):
        if lst[i] > lst[i-1]:
            lijst.append(lst[i])
    return lijst
print(volgorde( [1, 5, 4, 4, 1])) 

            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            