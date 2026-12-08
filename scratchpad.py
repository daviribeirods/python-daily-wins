#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'possibleChanges' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING_ARRAY usernames as parameter.
#

def possibleChanges(usernames: list):

    list_of_possibilities = []

    for username in usernames:

        # Transforma o username em string
        list_of_characters = list(username)

        # Pega a primeira letra
        first_letter = list_of_characters.pop(0)

        #Se for a letra a, é impossivel, ja dá o veredito
        if first_letter == 'a':
            list_of_possibilities.append('NO')
            continue

        flag = 0

        # Se não for a letra a, então faz um loop. Se o valor ASCII da letra for menor que a primeira
        # Retorna que é possível, senão, no final do loop, retorna que não é possível
        for character in list_of_characters:

            if flag == 1:
                continue

            if ord(character) < ord(first_letter):
                list_of_possibilities.append('YES')
                flag = 1

        if flag == 0:
            list_of_possibilities.append('NO')

    return list_of_possibilities

if __name__ == '__main__':
    
    poss = possibleChanges(
        ['azaa',
         'bar',
         'baz'
        ])
    print(poss)
