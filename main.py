import sys


def encode_text(text, shift):
    text = text.upper()

    letters_only = []
    for char in text:
        if 'A' <= char <= 'Z':
            new_char = chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
            letters_only.append(new_char)

    return ''.join(letters_only)


def format_blocks(text):
    blocks = [text[i:i+5] for i in range(0, len(text), 5)]

    for i in range(0, len(blocks), 10):
        print(' '.join(blocks[i:i+10]))


def main():
    shift = int(sys.argv[1]) % 26

    message = ''
    for line in sys.stdin:
        message += line

    encoded = encode_text(message, shift)
    format_blocks(encoded)


if __name__ == "__main__":
    main()
