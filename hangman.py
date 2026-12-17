import random
hangman_stages = ['''
    +---+
    |   |
    O   |
   /|\  |
   / \  |
        |
===========
''','''
    +---+
    |   |
    O   |
   /|\  |
   /    |
        |
===========
''','''
    +---+
    |   |
    O   |
   /|\  |
        |
        |
===========
''','''
    +---+
    |   |
    O   |
   /|   |
        |
        |
===========
''','''
    +---+
    |   |
    O   |
    |   |
        |
        |
===========
''','''
    +---+
    |   |
    O   |
        |
        |
        |
===========
''','''
    +---+
    |   |
        |
        |
        |
        |
===========
''']
words_list = ["mumbai", "london", "tokyo", "paris", "newyork", "delhi", "sydney", "rome", "dubai", "toronto",
    "aarav", "sanya", "rahul", "priya", "arjun", "meera", "kabir", "ananya", "rohan", "diya",
    "red", "blue", "green", "yellow", "purple", "orange", "pink", "black", "white", "brown",
    "apple", "mango", "banana", "grapes", "orangefruit", "pineapple", "papaya", "strawberry", "watermelon", "guava",
    "potato", "tomato", "onion", "carrot", "cabbage", "spinach", "cauliflower", "peas", "brinjal", "broccoli",
    "lion", "tiger", "elephant", "giraffe", "zebra", "horse", "dog", "cat", "monkey", "bear",
    "peacock", "parrot", "sparrow", "eagle", "pigeon", "crow", "owl", "flamingo", "duck", "swan",
    "india", "canada", "brazil", "germany", "australia", "china", "japan", "france", "italy", "nepal",
    "rose", "lotus", "lily", "sunflower", "jasmine", "tulip", "daisy", "orchid", "marigold", "hibiscus",
    "river", "mountain", "ocean", "desert", "forest", "island", "rainbow", "cloud", "star", "planet"]
lifes = 6
choosen_word = random.choice(words_list)
#print(choosen_word)
display = []
for i in range(len(choosen_word)):
    display += '_'
print(display)
game_over = False
while not game_over:
    guessed_letter = input("Guess a letter : ").lower()
    for position in range(len(choosen_word)):
        letter = choosen_word[position]
        if letter == guessed_letter:
            display[position] = guessed_letter
    print(display)
    if guessed_letter not in choosen_word:
        lifes -= 1
        if lifes == 0:
            game_over = True
            print("You Lose!!!")
    if '_' not in display:
        game_over = True
        print("You Win...")
    print(hangman_stages[lifes])