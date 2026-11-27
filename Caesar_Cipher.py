def caesar_cipher(text: str, shift: int, mode: str) -> str:
    if mode == "decrypt":
        shift = -shift

    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)

    return "".join(result)


def main():
    print("=== Caesar Cipher ===")
    while True:
        mode = input("Choose mode (encrypt / decrypt / exit): ").strip().lower()
        if mode == "exit":
            break
        if mode not in ("encrypt", "decrypt"):
            print("Invalid option. Please enter 'encrypt', 'decrypt', or 'exit'.\n")
            continue

        message = input("Enter your message: ")
        try:
            shift = int(input("Enter shift value (integer): "))
        except ValueError:
            print("Shift must be an integer.\n")
            continue

        output = caesar_cipher(message, shift, mode)
        print(f"Result ({mode}ed): {output}\n")


if __name__ == "__main__":
    main()
