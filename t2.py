dictionary = {}

while True:
    print("***Dictionary Menu***")
    print("1.ADD word with meaning")
    print("2.Search a word")
    print("3.Change the meaning of a word")
    print("4.Delete a word")
    print("5.exit")
    
    choice = input("Enter a number for a function 1 to 5: ")
    
    if choice == '1':
        word = input("Enter a word: ")
        meaning = input("Enter the meaning of a word: ")
        dictionary[word] = meaning
        print(f"'{word}' added successfully.")

    elif choice == '2':
        print("1.Search a word by name:")
        print("2.Search a word by meaning:")
        choice1 = input("Enter a number: ")

        if choice1 == '1':
            word = input("Enter a word: ")
            if word in dictionary:
                print(f"'{word}' = '{dictionary[word]}'")
            else:
                print("Word not found.")

        elif choice1 == '2':
            meaning = input("Enter a meaning: ")
            found = False
            for w, m in dictionary.items():
                if m == meaning:
                    print(f"'{w}' = '{m}'")
                    found = True
            if not found:
                print("Word not found.")
        else:
            print("Invalid option.")

    elif choice == '3':
        print("1.Change the meaning of a word by name:")
        print("2.Change the meaning of a word by meaning:")
        choice1 = input("Enter a number: ")

        if choice1 == '1':
            word = input("Enter a word: ")
            if word in dictionary:
                new_meaning = input("Enter the new meaning of the word: ")
                dictionary[word] = new_meaning
                print(f"'{word}' successfully updated with new meaning.")
            else:
                print("Word not found.")

        elif choice1 == '2':
            meaning = input("Enter the existing meaning: ")
            found = False
            for word, m in dictionary.items():
                if m == meaning:
                    new_meaning = input("Enter the new meaning: ")
                    dictionary[word] = new_meaning
                    print(f"'{word}' successfully updated with new meaning.")
                    found = True
                    break
            if not found:
                print("Meaning not found.")
        else:
            print("Invalid option.")

    elif choice == '4':
        print("1.Delete a word by name:")
        print("2.Delete a word by meaning:")
        choice1 = input("Enter a number: ")

        if choice1 == '1':
            word = input("Enter a word: ")
            if word in dictionary:
                del dictionary[word]
                print(f"'{word}' successfully deleted.")
            else:
                print("Word not found.")

        elif choice1 == '2':
            meaning = input("Enter a meaning: ")
            found = False
            for word, m in list(dictionary.items()):
                if m == meaning:
                    del dictionary[word]
                    print(f"'{word}' with meaning '{meaning}' successfully deleted.")
                    found = True
                    break
            if not found:
                print("Meaning not found.")
        else:
            print("Invalid option.")

    elif choice == '5':
        print("Thank you for using our Dictionary.")
        break

    else:
        print("Invalid number.")
