import string
from random import choice, randint, shuffle

def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    letter = [choice(letters) for _ in range(randint(8, 10))]
    number = [choice(numbers) for _ in range(randint(2, 4))]
    symbol = [choice(symbols) for _ in range(randint(2, 4))]

    password_list = letter + number + symbol
    shuffle(password_list)
    return "".join(password_list)
