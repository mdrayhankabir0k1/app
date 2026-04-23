# task8_mini_task.py - Mini task: build a small text-processing program

def process_text(text):
    """Process the input text and return statistics"""
    words = text.split()
    word_count = len(words)
    
    # Count total characters (including spaces)
    char_count = len(text)
    
    # Count only alphabetic characters
    letter_count = sum(1 for c in text if c.isalpha())
    
    # Find the longest word
    if words:
        longest = max(words, key=len)
    else:
        longest = ""
    
    print(f"Text: {text}")
    print(f"Number of words: {word_count}")
    print(f"Total characters: {char_count}")
    print(f"Letters only: {letter_count}")
    print(f"Longest word: '{longest}' ({len(longest)} characters)")
    
    # Simple sentiment check (very basic)
    positive_words = ["good", "great", "excellent", "happy", "love"]
    if any(word.lower() in positive_words for word in words):
        print("This text seems positive! 😊")
    else:
        print("Neutral text.")

# Main program
user_text = input("Enter some text to analyze: ").strip()
process_text(user_text)