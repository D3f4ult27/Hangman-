import random

words=["cyber","python","password","data","phishing"]

secret_word = random.choice(words)

guessed_letters = []

tries = 6

display = ["_"] * len(secret_word)


while tries > 0 and "_" in display:
    print("word:"," ".join(display))
    print("Guessed letters:", guessed_letters)
    print("tries left:", tries)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("invalid letter")
        continue

    if guess in guessed_letters:
        print("you have already guess the letter")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print (" correct ")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
                continue
    else:
        print(" wrong guess ")
        tries -= 1    

if "_" not in display:
    print("\n You win \n the word was: ", secret_word)
else:
    print("\n Game over \n the word was:", secret_word)




