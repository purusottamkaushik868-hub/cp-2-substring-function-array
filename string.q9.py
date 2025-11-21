A = input().strip()
words = A.split()                        # Split into words
reversed_words = [word[::-1] for word in words]  # Reverse each word
result = ' '.join(reversed_words)        # Join them back with spaces
print(result)
