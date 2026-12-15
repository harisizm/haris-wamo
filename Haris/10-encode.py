# Problem (custom, Easy): Reverse and Encode Vowels
# Reverse the string, then replace each vowel with the next vowel in the
# cycle a -> e -> i -> o -> u -> a. Other characters stay the same.
# Example: "education" -> reversed "noitacude" -> encoded "nuotecadi"
#
# Approach: text[::-1] reverses the string. Then build the answer one
# character at a time; next_vowel.get(char, char) returns the next vowel,
# or the same char if it is not a vowel.
# Time O(n), Space O(n)
# Check: code matches the statement.

text = "education"
text = text[::-1]

next_vowel = {
    'a': 'e',
    'e': 'i',
    'i': 'o',
    'o': 'u',
    'u': 'a'
}

encoded = ""

for char in text:
    encoded += next_vowel.get(char, char)

assert encoded == "nuotecadi"
print(encoded)
