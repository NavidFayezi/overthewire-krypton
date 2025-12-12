"""
This module finds the key for a Vigenere cipher using frequency analysis.

The ciphertext is read from a file and split into streams based on the known key length.
For each stream, the most frequent character is assumed to be the encryption of 'E'
(the most common letter in English). The key is then calculated by determining the 
shift needed to map each most-frequent character back to 'E'.
"""

KEY_LENGTH = 9
Alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def max_occurring_char_dict(input_string):
    char_counts = {}
    for char in input_string:
        char_counts[char] = char_counts.get(char, 0) + 1

    max_char = max(char_counts, key=char_counts.get)
    return max_char


with open("ciphertext.txt", "r") as fo:
    streams = ["" for i in range(KEY_LENGTH)]
    for line in fo:
        line = line.strip()
        line = line.replace(" ", "")
        line_length = len(line)
        for i in range(line_length):
            streams[i % KEY_LENGTH] += line[i]

    key = ""
    for set in streams:
        guess_e = max_occurring_char_dict(set)
        index_e = Alphabet.index("E")
        index_ciphertext = Alphabet.index(guess_e)
        key += Alphabet[(index_ciphertext - index_e) % 26]
    print(key)
