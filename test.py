print("===== STRING ANALYZER =====")


text = input("Enter a string to analyze: ")

vowels = 0
consonants = 0
digits = 0
spaces = 0
special = 0

for ch in text:
 if ch.lower() in 'aeiou':
  vowels += 1
 elif ch.isalpha():
  consonants += 1
 elif ch.isdigit():
  digits += 1
 elif ch.isspace():
  spaces += 1
 else:
  special += 1

print("\n--- Result from FOR loop analysis ---")
print(f"Vowels: {vowels}")
print(f"Consonants: {consonants}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")
print(f"Special characters: {special}")