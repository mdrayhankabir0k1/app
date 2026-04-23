# task5_while_loops.py - While loop practice: repeated input check

while True:
    password = input("Enter a password (at least 8 characters): ").strip()
    
    if len(password) >= 8:
        print("Password accepted!")
        break
    else:
        print("Password is too short. Try again.")