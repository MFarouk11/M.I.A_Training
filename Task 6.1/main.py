import random


path="D:/M.I.A Training/Python/words.txt"
with open(path, 'r') as file:
    content = file.read().splitlines()

random_word = random.choice(content)
#print(random_word) 


print("Welcome to the game!")
print("You have to guess the word in 6 tries.")



user_input=input("Enter your word: ")

for i in range(5):
    if user_input == random_word:
        print("You guessed the word!")
        break
    else:
        print("Try again!")
        user_input = input("Enter your word: ")

print("The answer is:", random_word)