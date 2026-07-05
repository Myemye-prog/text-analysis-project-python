def count_character(text):
    count = 0
    for i in text:
        if i == " ":
            continue
        else:
            count += 1
    print(f"Total Characters: {count}")


def count_words(text):
    words = text.split(" ")
    count = 0
    for i in words:
        count += 1
    print(f"Total number of words are {count}")


def find_word(text):
    word = input("Which word you are looking for: ")

    if word in text:
        print(f'"{word}" is present in the paragraph.')
    else:
        print(f'"{word}" is not present in the paragraph.')


def count_word_frequency(text):
    word = input("Which word you are looking for appearance: ")

    words = text.split(" ")
    count = 0

    for i in words:
        if i == word:
            count += 1

    print(f'The word "{word}" appears {count} time(s).')


def replace_word(text):
    old_word = input("Enter the word you want to replace: ")
    new_word = input("Enter the new word: ")

    if old_word in text:
        text = text.replace(old_word, new_word)
        print("Replaced Successfully...")
        print(text)
    else:
        print("The given word is not present in paragraph")


def remove_word(text):
    word = input("Enter the word you want to remove: ")

    if word in text:
        text = text.replace(word, "")
        print("Removed Successfully...")
        print(text)
    else:
        print("The given word is not present in paragraph")


def longest_word(text):
    words = text.split(" ")

    longestWord = words[0]

    for i in words:
        if len(i) > len(longestWord):
            longestWord = i

    print("Longest Word:", longestWord)


def shortest_word(text):
    words = text.split(" ")

    shortestWord = words[0]

    for i in words:
        if len(i) < len(shortestWord):
            shortestWord = i

    print("Shortest Word:", shortestWord)


def remove_punctuation(text):
    new_text = ""
    punctuation = "!@#$%^&*()_-+={[}]}|\\:;'\"<,>.?/"

    for i in text:
        if i in punctuation:
            continue
        else:
            new_text += i

    print(new_text)


def count_vowels(text):
    count = 0
    vowels = "AEIOUaeiou"

    for i in text:
        if i in vowels:
            count += 1

    print(f"Total vowels: {count}")


def count_consonants(text):
    count = 0
    vowels = "AEIOUaeiou"

    for i in text:
        if i.isalpha():
            if i not in vowels:
                count += 1

    print(f"Total consonants: {count}")


def reverse_text(text):
    reverseText = ""

    for i in range(len(text) - 1, -1, -1):
        reverseText += text[i]

    print(reverseText)


def reverse_words(text):
    words = text.split(" ")

    reverseWord = []

    for i in range(len(words) - 1, -1, -1):
        reverseWord.append(words[i])

    print(reverseWord)


def upper_case(text):
    print(text.upper())


def lower_case(text):
    print(text.lower())


def title_case(text):
    print(text.title())


def print_every_word(text):
    words = text.split(" ")

    for i in words:
        print(i)


def duplicate_word(text):
    words = text.split(" ")
    duplicate = []

    for i in words:
        if i in duplicate:
            continue
        else:
            duplicate.append(i)

    print(duplicate)


def paragraph_statistics(text):

    # Characters
    characters = 0

    for ch in text:
        if ch != " ":
            characters += 1

    # Words
    words = text.split()
    total_words = len(words)

    # Vowels & Consonants
    vowels = 0
    consonants = 0

    vowel_letters = "AEIOUaeiou"

    for ch in text:
        if ch.isalpha():
            if ch in vowel_letters:
                vowels += 1
            else:
                consonants += 1

    # Longest Word
    longest_word = words[0]

    for word in words:
        if len(word) > len(longest_word):
            longest_word = word

    # Shortest Word
    shortest_word = words[0]

    for word in words:
        if len(word) < len(shortest_word):
            shortest_word = word

    # Duplicate Words
    printed = []
    duplicate_words = []

    for word in words:

        if word in printed:
            continue

        count = words.count(word)

        if count > 1:
            duplicate_words.append(f"{word} ({count})")

        printed.append(word)

    # Average Word Length
    total_letters = 0

    for word in words:
        total_letters += len(word)

    average_length = total_letters / total_words

    print("\n========== PARAGRAPH STATISTICS ==========")
    print("Characters           :", characters)
    print("Words                :", total_words)
    print("Vowels               :", vowels)
    print("Consonants           :", consonants)
    print("Longest Word         :", longest_word)
    print("Shortest Word        :", shortest_word)

    if duplicate_words:
        print("Duplicate Words      :", ", ".join(duplicate_words))
    else:
        print("Duplicate Words      : None")

    print("Average Word Length  :", round(average_length, 2))

def exit_application():
    print("\n=====================================")
    print(" Thank You for Using Text Utility ")
    print(" Visit Again 😊")
    print("=====================================")

while True:

    print("\n========== CURRENT TEXT ==========")
    
    print("===================================")

    print("\n========== TEXT UTILITY PROJECT ==========")
    print("1. Count Characters")
    print("2. Count Words")
    print("3. Find Word")
    print("4. Count Word Frequency")
    print("5. Replace Word")
    print("6. Remove Word")
    print("7. Longest Word")
    print("8. Shortest Word")
    print("9. Remove Punctuation")
    print("10. Count Vowels")
    print("11. Count Consonants")
    print("12. Reverse Text")
    print("13. Reverse Words")
    print("14. Convert to Uppercase")
    print("15. Convert to Lowercase")
    print("16. Convert to Title Case")
    print("17. Print Every Word")
    print("18. Remove Duplicate Words")
    print("19. Paragraph Statistics")
    print("20. Exit")
    print("==========================================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        count_character(input("Enter your paragraph "))

    elif choice == "2":
        count_words(input("Enter your paragraph "))

    elif choice == "3":
        find_word(input("Enter your paragraph "))

    elif choice == "4":
        count_word_frequency(input("Enter your paragraph "))

    elif choice == "5":
        replace_word(input("Enter your paragraph "))

    elif choice == "6":
        remove_word(input("Enter your paragraph "))

    elif choice == "7":
        longest_word(input("Enter your paragraph "))

    elif choice == "8":
        shortest_word(input("Enter your paragraph "))

    elif choice == "9":
        remove_punctuation(input("Enter your paragraph "))

    elif choice == "10":
        count_vowels(input("Enter your paragraph "))

    elif choice == "11":
        count_consonants(input("Enter your paragraph "))

    elif choice == "12":
        reverse_text(input("Enter your paragraph "))

    elif choice == "13":
        reverse_words(input("Enter your paragraph "))

    elif choice == "14":
        upper_case(input("Enter your paragraph "))

    elif choice == "15":
        lower_case(input("Enter your paragraph "))

    elif choice == "16":
        title_case(input("Enter your paragraph "))

    elif choice == "17":
        print_every_word(input("Enter your paragraph "))

    elif choice == "18":
        duplicate_word(input("Enter your paragraph "))

    elif choice == "19":
        paragraph_statistics(input("Enter your paragraph "))

    elif choice == "20":
        exit_application()
        break

    else:
        print("❌ Invalid Choice! Please enter a number between 1 and 20.")