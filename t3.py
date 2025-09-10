dictionary = {}

while True:
    print("\n*** Dictionary Menu ***")
    print("1. ADD word with meaning")
    print("2. Search a word")
    print("3. Change the meaning of a word")
    print("4. Delete a word")
    print("5. Exit")
    
    choice = input("Enter a number for a function (1 to 5): ")

    if choice == '1':
        word = input("Enter a word: ")
        meaning = input("Enter the meaning of the word: ")
        dictionary[word] = meaning
        print(f"'{word}' added successfully.")

    elif choice == '2':
        print("1. Search a word by name")
        print("2. Search a word by meaning")
        choice1 = input("Enter your choice (1 or 2): ")

        if choice1 == '1':
            word = input("Enter a word: ")
            if word in dictionary:
                print(f"'{word}' = '{dictionary[word]}'")
            else:
                print("Word not found.")

        elif choice1 == '2':
            meaning = input("Enter a meaning: ")
            found = False
            for key, value in dictionary.items():
                if value == meaning:
                    print(f"'{key}' = '{meaning}'")
                    found = True
            if not found:
                
                print("No word with that meaning found.")

        else:
            print("Invalid search option.")

    elif choice == '3':
        print("1. Change the meaning by word")
        choice1 = input("Enter your choice (1): ")

        if choice1 == '1':
            word = input("Enter the word to change meaning: ")
            if word in dictionary:
                new_meaning = input("Enter the new meaning: ")
                dictionary[word] = new_meaning
                print(f"Meaning of '{word}' changed successfully.")
            else:
                print("Word not found.")
        else:
            print("Invalid option.")

    elif choice == '4':
        print("1. Delete a word by name")
        choice1 = input("Enter your choice (1): ")

        if choice1 == '1':
            word = input("Enter the word to delete: ")
            if word in dictionary:
                del dictionary[word]
                print(f"'{word}' deleted successfully.")
            else:
                print("Word not found.")
        else:
            print("Invalid option.")

    elif choice == '5':
        print("Thank you for using our Dictionary.")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 5.")
