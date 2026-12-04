import random

def guess():
    select = input("""I would like to take a:
        1. Number Guess
        2. Word Guess
        3. Quit
                   """) #user input error handling will be implemented later
    no_of_try = 0
    
    if select == '3':
        exit()
    elif select == '1':
        print("Guess a number between 0 and 100>>>")
        number = random.randint(0, 100)
        while no_of_try != 5:
            choice = int(input('I guess: ')) #error handling will be implemented later
            no_of_try += 1
            if choice == number:
                print("You got it!!!")
                break
            elif choice > number:
                print("Guess a little lower!")
            elif choice < number:
                print('Guess a little higher')
                if (number - choice) >= 1 and (number - choice) <= 3 :
                    print("You are very close!!!")
        else:
            print(f"You are out of tries.\nBetter luck next time!\nThen answer is {number}")
    elif select == '2':
        print("Guess a word>>>")
        words = ['money', 'bike', 'water', 'boy', 'girl', 'sun', 'moon', 'space', 'brush', 'computer']
        word = random.choice(words)
        while no_of_try != 5:
            choice = input('I guess: ') #error handling will be implemented later
            no_of_try += 1
            if choice == word:
                print('You got it!!!')
                break
            elif set(choice) == set(word):
                    print('You found all the letters, but just in the wrong positions!\n')
            elif choice != word:
                percentage = 0
                letters_found = 0
                letters = []
                duplicate = []
                for letter in choice:
                    occurence = 0
                    if letter in word:
                        occurence = word.count(letter)
                        print(f'Letter {letter} occurred {occurence} times in the word.')
                        if letter not in duplicate:
                            letters_found += 1
                            letters.append(letter)
                            duplicate.append(letter)
                    percentage = (letters_found/len(word)) * 100
                print(f"You are {percentage}% there! Keep going")
        else:
            print(f"\n\nYou are out of tries.\nBetter luck next time!\nThen answer is {word}")

#try/except error handling will be implemented later

while True:
    guess()
    
