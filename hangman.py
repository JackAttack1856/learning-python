import random
animals = [
    "Lion",
    "Tiger",
    "Elephant",
    "Panda",
    "Kangaroo",
    "Zebra",
    "Giraffe",
    "Penguin",
    "Dolphin",
    "Octopus",
    "Alpaca",
    "Beaver",
    "Cheetah",
    "Opossum",
    "Rhinoceros",
    "Wolverine",
    "Toucan",
    "Salamander",
    "Platypus",
    "Armadillo"
]
         

def init():
    strikes = 0
    word = random.choice(animals)
    word_length = len(word)
    blanks_init = ("_" * word_length)
    lowercase_word = word.lower()
    word_as_list = list(lowercase_word)
    blanks_as_list = list(blanks_init)
    print("Welcome to Hangman! Here is your word: ")
    print ("_" * word_length)
    game_active = True
    return blanks_as_list, word_as_list, lowercase_word, game_active, strikes, word

def guessing(blanks_as_list, word_as_list, lowercase_word, game_active, strikes):
        guess = input("Guess a letter: ").lower()
        status = ''.join(blanks_as_list)
        for letter in range(int(len(blanks_as_list))):
            if word_as_list[letter] == guess:
                blanks_as_list[letter] = guess
        if guess not in  lowercase_word:
             strikes += 1
        status = ''.join(blanks_as_list)
        print(status) 
        print(f"Strikes: {str(strikes)}")

        return guess, status, strikes
     

def onboarding():
     yay_or_nay = input("Would you like to play Hangman? y/n: ").lower()
     if yay_or_nay == "y":
        blanks_as_list, word_as_list, lowercase_word, game_active, strikes, word = init()
        while game_active == True:
            guess, status, strikes = guessing(blanks_as_list=blanks_as_list, word_as_list=word_as_list, lowercase_word=lowercase_word, game_active=game_active, strikes=strikes)
            status_string = str(status)
            if status_string == lowercase_word:
                print("Congrats! You Won!")
                game_active = False
                onboarding()
            elif strikes == 7:
                 print(f"Sorry! You lost! The word was {word}")
                 game_active = False
                 onboarding()
     elif yay_or_nay == "n":
          print("Goodbye!")

onboarding()


# blanks_as_list, word_as_list = init()    

# while game_active = True:
    # guessing()














