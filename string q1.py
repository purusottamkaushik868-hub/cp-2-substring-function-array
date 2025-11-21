T = int(input())  # number of strings

for _ in range(T):
    S = input().strip()
    vowels = 0
    consonants = 0
    for ch in S:
        if ch.isalpha():  # check only letters
            if ch.lower() in 'aeiou':
                vowels += 1
            else:
                consonants += 1
    print(f"{vowels}{consonants}")
