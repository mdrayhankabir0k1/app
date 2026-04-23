# task7_debugging.py - Debugging practice: find and fix small errors

# Fixed version (original had several common mistakes)

message = "Debugging is important"

# 1. Fixed: missing quotes and wrong variable name
print("Original message:", message)

# 2. Fixed: proper string method call
print("Uppercase:", message.upper())

# 3. Fixed: correct loop syntax
for char in message:
    if char.isupper():
        print(f"Uppercase character found: {char}")

# 4. Fixed: correct comparison
length = len(message)
if length > 10:
    print(f"The message has {length} characters (it's long)")
else:
    print(f"The message has {length} characters")