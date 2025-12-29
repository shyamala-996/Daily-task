# Check whether a character is a vowel or consonant

def check(char):
    vowels = 'aeiouAEIOU'
    if len(char) != 1 or not char.isalpha():
        return "Invalid input. Please enter a single alphabetic character."
    if char in vowels:
        return f"{char} is a vowel."
    else:
        return f"{char} is a consonant."

a = input("Enter a character: ")
print(check(a))
