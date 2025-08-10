import random
from termcolor import colored


path="D:/M.I.A Training/Python/words.txt"
with open(path, 'r') as file:
    content = file.read().splitlines()

chances = 0
max_chances = 5
true_check = 0

true_check = False



random_word = random.choice(content)
splitted_random_word = ([*random_word])


while chances < max_chances and not true_check:
    user_input = input("Guess: ")
    splitted_input = ([*user_input])

    true_check_counter = 0

    if len(splitted_input) > 5 or len(splitted_input) < 5:
        print("Enter a word with only 5 letters")
    else:
        for i in range(len(splitted_input)):

            if i != len(splitted_input) - 1:

                if splitted_input[i] == splitted_random_word[i]:
                    print(colored(splitted_input[i], 'green'), end=" ")
                    true_check_counter += 1

                elif splitted_input[i] in splitted_random_word:
                    print(colored(splitted_input[i], 'yellow'), end=" ")

                else:
                    print(colored(splitted_input[i]), end=" ")
            else:
                if splitted_input[i] == splitted_random_word[i]:
                    print(colored(splitted_input[i], 'green'))

                elif splitted_input[i] in splitted_random_word:
                    print(colored(splitted_input[i], 'yellow'))

                else:
                    print(colored(splitted_input[i]))
        if true_check_counter < 4:
            pass
        else:
            true_check = True
                
    chances += 1


if true_check:
    print("You guessed the word!")
else:
    print("The answer is:", random_word)