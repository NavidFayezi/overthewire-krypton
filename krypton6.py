"""This module finds the most frequent substrings of
specified length; calculating the distance of a reoccurring substring
helps with determining the key length of a Vigenere cipher."""

for j in range(3, 10):
    SUBSTRING_LENGTH = j

    with open("ciphertext.txt", "r") as fo:
        global_mod = {}
        for line in fo:
            line = line.strip()
            line = line.replace(" ", "")
            line_length = len(line)
            for i in range(line_length - SUBSTRING_LENGTH):
                if line[i : i + SUBSTRING_LENGTH] in global_mod:
                    global_mod[line[i : i + SUBSTRING_LENGTH]] += 1
                else:
                    global_mod[line[i : i + SUBSTRING_LENGTH]] = 1

        max = (None, 0)
        for i in global_mod:
            if global_mod[i] > max[1]:
                max = (i, global_mod[i])

        print(max)
