#Task3
import random
import string

def generate_password(length):
    all_characters = string.ascii_letters + string.digits + string.punctuation
    generated_password = ""
    for character_index in range(length):
        random_character = random.choice(all_characters)
        generated_password += random_character
    return generated_password

def main():
    while True:
        try:
            user_input = input("Enter the password length: ")
            password_length = int(user_input)

            if password_length <= 0:
                print("Password length must be greater than 0.")
                continue

            generated = generate_password(password_length)
            print("Your Generated Password is:", generated)

            ask_again = input("Do you want to generate another password? (y/n): ")
            ask_again = ask_again.lower()

            if ask_again != "y":
                print("Thanks for using the Password Generator. Goodbye!")
                break

        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    main()
