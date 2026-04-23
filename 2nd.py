# task2_methods.py - String methods: clean and transform input

user_input = "   Hello, Python!   "

print("Original:", repr(user_input))
print("Stripped:", repr(user_input.strip()))
print("Uppercase:", user_input.strip().upper())
print("Lowercase:", user_input.strip().lower())
print("Title case:", user_input.strip().title())

# Cleaning and counting
sentence = "Python is fun. Python is powerful."
print("\nCount of 'Python':", sentence.count("Python"))
print("Replaced 'fun' with 'awesome':", sentence.replace("fun", "awesome"))

# Check if string contains only letters/numbers
print("Is 'Python123' alphanumeric?", "Python123".isalnum())