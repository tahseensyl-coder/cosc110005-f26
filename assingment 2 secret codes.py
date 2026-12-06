# Name: Md Tahseenur Rahman
# Course: COSC 1100
# Assignment 2: Secret Codes 

ENGLISH = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
AL_BHED = "YPLTARVKEZGMSHUBXNCIDJFQOWypltarvkezgmshubxncidjfqow"


def encode(message, key=1):
    # Encode the message 'key' number of times
    current_text = message

    for _ in range(key):
        encrypted_string = ""

        for letter in current_text:
            match_found = False

            # Find matching letter in English alphabet
            for index in range(len(ENGLISH)):
                if letter == ENGLISH[index]:
                    encrypted_string += AL_BHED[index]
                    match_found = True
                    break

            # Keep punctuation, spaces, or numbers as they are
            if not match_found:
                encrypted_string += letter

        current_text = encrypted_string

    return current_text


def decode(message, key=1):
    # Decode the message 'key' number of times
    current_text = message

    for _ in range(key):
        decrypted_string = ""

        for letter in current_text:
            match_found = False

            # Find matching letter in Al Bhed alphabet
            for index in range(len(AL_BHED)):
                if letter == AL_BHED[index]:
                    decrypted_string += ENGLISH[index]
                    match_found = True
                    break

            # Keep punctuation, spaces, or numbers as they are
            if not match_found:
                decrypted_string += letter

        current_text = decrypted_string

    return current_text


def main():
    while True:
        print("\n--- Secret Code Menu ---")
        print("1. Encode text")
        print("2. Decode text")
        print("3. Exit")
        choice = input("Enter your choice (1, 2, or 3): ")

        if choice == "1":
            text = input("Enter text to encode: ")
            result = encode(text)
            print("Encoded text:", result)
        elif choice == "2":
            text = input("Enter text to decode: ")
            result = decode(text)
            print("Decoded text:", result)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()