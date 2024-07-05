def calculate_values_word(word: str, values: dict):
    value_word = 0
    for i in range(len(word)):
        if word[i] in values:
            value_word += values[word[i]]
        else:
            value_word += values.get(word[i].upper())
    return value_word

word = input('Dime una palabra: ')
values = {
    'A' : 1,
    'B' : 2,
    'C' : 3,
    'D' : 4,
    'E' : 5,
    'F' : 6,
    'G' : 7,
    'H' : 8,
    'I' : 9,
    'J' : 10,
    'K' : 11,
    'L' : 12,
    'M' : 13,
    'N' : 14,
    'Ñ' : 15,
    'O' : 16,
    'P' : 17,
    'Q' : 18,
    'R' : 19,
    'S' : 20,
    'T' : 21,
    'U' : 22,
    'V' : 23,
    'W' : 24,
    'X' : 25,
    'Y' : 26,
    'Z' : 27
}

answer = calculate_values_word(word,values)

while answer < 100:
    word = input('La palabra no alcanza los 100 puntos. Dime otra palabra: ')
    answer = calculate_values_word(word,values)


'''
Segunda forma


value_word_2 = 0
word = word.upper()

for i in range(len(word)):
    value_word_2 += values[word[i]]
'''

