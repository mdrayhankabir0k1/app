# task6_mixed_practice.py - Mixed practice: strings + conditions + loops

text = input("Enter a sentence: ").strip()

# Count words
words = text.split()
print("Number of words:", len(words))

# Count uppercase and lowercase letters
upper_count = 0
lower_count = 0
for char in text:
    if char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)

# Check if sentence ends with punctuation
if text and text[-1] in ".!?": 
    print("The sentence ends with proper punctuation.")
else:
    print("Consider adding punctuation at the end.")