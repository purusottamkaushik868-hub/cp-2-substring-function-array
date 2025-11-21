A = input().strip()
words = A.split()           # Split string into list of words
reversed_words = words[::-1]  # Reverse the list of words
result = ' '.join(reversed_words)  # Join them back with spaces
print(result)
