import string
import getpass

def check_password():
    password = getpass.getpass("Enter your password: ")
    strength = 0
    remarks = ''
    lower_count = upper_count = num_count = wspace_count = special_count = 0

    for char in list(password):
        if char in string.ascii_lowercase:
            lower_count += 1
        
        elif char in string.ascii_uppercase:
            upper_count += 1
        elif char in string.digits:
            num_count += 1
        elif char in string.digits:
            wspace_count += 1
        elif char == '':
            wspace_count += 1
        else:
            special_count += 1

    if lower_count >= 1:
        strength += 1
    if upper_count >= 1:
        strength += 1
    if num_count >= 1:
        strength += 1
    if wspace_count >= 1:
        strength += 1
    if special_count >= 1:
        strength += 1

    if strength == 1:
        remarks = 'Password is very weak'
    elif strength == 2:
        remarks = 'Password is weak'
    elif strength == 3:
        remarks = 'Password is moderate'
    elif strength == 4:
        remarks = 'Password is strong'
    elif strength == 5:
        remarks = 'Password is very strong'

    print('Your password has:')
    print(f'- Lowercase letters: {lower_count}')
    print(f'- Uppercase letters: {upper_count}')
    print(f'- Digits: {num_count}')
    print(f'- Whitespace characters: {wspace_count}')
    print(f'- Special characters: {special_count}')

    print(f"You password strength is: {strength}")
    print (f"Hints: {remarks}")

def ask_password(another_password=False):
    valid = False
    if another_password:
        choice = input('Do you want to check another password? (y/n): ')
    else:
        choice = input('do you want to check your password strength? (y/n): ')

    while not valid:
        if choice == 'y':
            return True
        elif choice == 'n':
            return False
        else:
            choice = input('Invalid input. Please enter "y" for yes or "n" for no: ')

if __name__ == "__main__":
    print('+++ welcome to the password strength checker +++')
    ask_pw = ask_password()
    while ask_pw:
        check_password()
        ask_pw = ask_password(True)

    print("Thank you for using the password strength checker!")
