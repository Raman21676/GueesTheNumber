import random

game_hint = r'''
Words to help you:
Pico    =>  One digit is correct but in the wrong position.
Fermi   =>  One digit is correct and in the right position.
Bagels  =>  No digits is correct.
'''
game_title = r'''
 _____ _   _ _____ _____ _____   _____ _   _  _____   _   _ _   ____  _________ ___________ 
|  __ \ | | |  ___/  ___/  ___| |_   _| | | ||  ___| | \ | | | | |  \/  || ___ \  ___| ___ \
| |  \/ | | | |__ \ `--.\ `--.    | | | |_| || |__   |  \| | | | | .  . || |_/ / |__ | |_/ /
| | __| | | |  __| `--. \`--. \   | | |  _  ||  __|  | . ` | | | | |\/| || ___ \  __||    / 
| |_\ \ |_| | |___/\__/ /\__/ /   | | | | | || |___  | |\  | |_| | |  | || |_/ / |___| |\ \ 
 \____/\___/\____/\____/\____/    \_/ \_| |_/\____/  \_| \_/\___/\_|  |_/\____/\____/\_| \_|
                                                                                            
                                                                                            
'''
total_attempt = 10

def secret_number():
    num_set = [ '1', '2', '3', '4', '5', '6', '7', '8', '9']
    random.shuffle(num_set)
    num = ([num_set.pop(), num_set.pop(), num_set.pop()])
    return ''.join(num)

def check_guess_number(guess_number, secret_num, check_user_name):
    if guess_number == secret_num:
        return f'You got it! {check_user_name}'
    clues = []
    for i in range(len(guess_number)):
        if guess_number[i] == secret_num[i]:
            clues.append('Fermi')
        elif guess_number[i] in secret_num:
            clues.append('Pico')
    if len(clues) == 0:
        return 'Bagels'
    clues.sort()
    return ''.join(clues)

def main():
    secret_number_in_main = secret_number()
    print("Enter your name:")
    user_name = input('> ')
    print(f'Welcome {user_name} to Guess The Number Game!')
    while True:
        current_attempt = 1
        while current_attempt <= total_attempt:
            print(f'Guess #{current_attempt}: ')
            guess_by_user = input('> ')

            if not len(guess_by_user) == 3 or not guess_by_user.isdigit():
                print("You input is invalid.")
            else:
                guess_by_user = str(guess_by_user)
                clues = check_guess_number(guess_number=guess_by_user, secret_num=secret_number_in_main, check_user_name=user_name)
                print(clues)
                current_attempt += 1

                if guess_by_user == secret_number_in_main:
                    break
        else:
            print("You ran out of all attempts.")
            print(f"The correct number is {secret_number_in_main}")

        print("Do you want to play again? (yes or no)")
        if not input('> ').lower().startswith('y'):
            break
    print(f'Thanks for playing! {user_name}')