# morse_translator.py
# Author: Mahvil
# Description: Translate text to Morse code and vice versa.

MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..',
    '9': '----.',
    ',': '--..--', '.': '.-.-.-', '?': '..--..',
    '/': '-..-.', '-': '-....-', '(':'-.--.',
    ')': '-.--.-', ' ': '/'
}

REVERSE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}


def text_to_morse(text: str) -> str:
    """Convert text string to morse code."""
    result = []
    for ch in text.upper():
        if ch in MORSE_CODE_DICT:
            result.append(MORSE_CODE_DICT[ch])
        else:
            result.append('?')  # unknown char
    return ' '.join(result)


def morse_to_text(morse: str) -> str:
    """Convert morse code string to text."""
    words = morse.split(' ')
    result = []
    for code in words:
        if code in REVERSE_DICT:
            result.append(REVERSE_DICT[code])
        else:
            result.append('?')
    return ''.join(result)


def main():
    print("📡 Morse Code Translator")
    choice = input("Type (1) Text → Morse, or (2) Morse → Text: ").strip()
    if choice == '1':
        text = input("Enter text: ")
        print("Morse code:")
        print(text_to_morse(text))
    elif choice == '2':
        morse = input("Enter morse (use spaces between codes, slash for spaces): ")
        print("Text:")
        print(morse_to_text(morse))
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
