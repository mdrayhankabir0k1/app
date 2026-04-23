# task3_conditionals.py - Conditional practice: simple text decisions

word = input("Enter a word: ").strip()

if len(word) > 10:
    print("This is a long word!")
elif len(word) > 5:
    print("This is a medium word.")
else:
    print("This is a short word.")

# Check first letter
if word and word[0].isupper():
    print("The word starts with a capital letter.")
else:
    print("The word starts with a lowercase letter or is empty.")