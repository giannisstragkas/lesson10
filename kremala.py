from random import randrange
words_list = ['digress', 'liability', 'announcements', 'lot', 'gravity', 'space', 'occupation', 'soldier', 'session', 'precedent', 'guitar', 'cooperate', 'boy', 'dialect', 'minimize']
tries = 10
hidden_word = words_list[randrange(len(words_list))]

letters_set = set()
while True:

    while True:
        user = input("\nGive a letter: ").lower()
        if not user.isalpha():
            print("Only characters")
        elif len(user) != 1:
            print("Only one character")
        else:
            break

    if user in letters_set:
        tries -= 1
        print(f"You have already typed letter {user}")
        print(f"You have {tries} tries left")
    elif user not in hidden_word:
        tries -= 1
        print(f"You have {tries} tries left")



    letters_set.add(user)
    print(f"Letter {user} exists {hidden_word.count(user)} in hidden_word")



    found = True
    for char in hidden_word:
        if char in letters_set:
            print(char, end='')
        else:
            print('-', end='')
            found = False
    print()
    if found:
        print(f"Well done! The word was: {hidden_word}")
        break
    if tries == 0:
        print(f"BRAVO MALAKAA EXASES. The word was: {hidden_word}")
        break
