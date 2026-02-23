import random
stages = [  # Final state: head, torso, both arms, and both legs
            """
               +---+

               |   |
               O   |
              /|\  |
              / \  |
                   |
                   |
            =========
            """,
            # Head, torso, both arms, and one leg
            """
               +---+
               |   |
               O   |
              /|\  |
              /    |
                   |
                   |
            =========
            """,
            # Head, torso, and both arms
            """
               +---+
               |   |
               O   |
              /|\  |
                   |
                   |
                   |
            =========
            """,
            # Head, torso, and one arm
            """
               +---+

               |   |
               O   |
              /|   |
                   |
                   |
                   |
            =========
            """,
            # Head and torso
            """
               +---+

               |   |
               O   |
                   |
               |   |
                   |
                   |
                   |
            =========
            """,
            # Head
            """
               +---+
               |   |
               O   |
                   |
                   |
                   |
                   |
            =========
            """,
            # Initial empty state
            """
               +---+

               |   |
                   |
                   |
                   |
                   |
                   |
            =========
            """
]

word_list = ["aardwark", "baboon", "camel"]

lives = 6

#choose a word randomly from the word list
chosen_word = random.choice(word_list)
print(chosen_word)

#placeholder string empty that is filled with _ according to the letters in chosen_word
placeholder = ""
for letter in chosen_word:
    placeholder += "_"
print(placeholder)

#ask user to guess a letter again and again until the games is over
game_over = False
correct_letters = []

while not game_over:
    print(f"****************************************{lives}/6 LIVES LEFT*******************************************")
    guess = input("Give me a letter: ").lower()

    if guess in correct_letters:
        print(f"You have already guessed {guess}")
#display to show the correct guess letter in correct spaces
    display = ""    

#check if the guess letter is one of the letter in chosen_word and Print right where it is
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess) #if letter is correct add it to corret letters list

        elif letter in correct_letters: #if the letter added is in the correct letters list also add it to display
            display += letter

        else:
            display += "_" #adding _ where the correct letter is not guessed 

    print(display)

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed {guess} which is wrong. You lost a life.")
        if lives == 0:
            game_over = True  
            print(f"Game Over. The word was: {chosen_word}")

    if "_" not in display:
        game_over = True
        print("You Win!")

    print(stages[lives])