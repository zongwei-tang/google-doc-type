import pyautogui, sys
import time
import random
import subprocess
import locale
import platform
import pdfplumber
from docx import Document

pyautogui.FAILSAFE = True

TEXT = ''

KEY_DELAY_RANGE = (0.01, 0.05)

# Short pause after every sentence
SHORT_SENTENCE_PAUSE_RANGE = (0.4, 1.0)

LONG_PAUSE_SENTENCES_RANGE = (1, 2)
LONG_PAUSE_SECONDS = 10

# Small pause after comma-like punctuation
COMMA_PAUSE_RANGE = (0.05, 0.18)

# Pause after pressing Enter or Tab
NEWLINE_PAUSE_RANGE = (0.25, 0.7)

def extract_text_docx(path):
    doc = Document(path)
    lines = []
    for p in doc.paragraphs:
        indent = p.paragraph_format.left_indent
        prefix = "\t" if indent and indent > 0 else ""
        if p.text:
            lines.append(prefix + p.text)
    return "\n".join(lines)

def paste_unicode(char):
    system = platform.system()
    if system == 'Darwin':
        proc = subprocess.Popen(['pbcopy'], stdin=subprocess.PIPE)
        proc.communicate(char.encode('utf-8'))
        pyautogui.hotkey('command', 'v')
    elif system == 'Windows':
        proc = subprocess.Popen(['clip'], stdin=subprocess.PIPE)
        proc.communicate(char.encode('utf-16'))
        pyautogui.hotkey('ctrl', 'v')
    else:
        proc = subprocess.Popen(['xclip', '-selection', 'clipboard'], stdin=subprocess.PIPE)
        proc.communicate(char.encode('utf-8'))
        pyautogui.hotkey('ctrl', 'v')

def is_sentence_end(text, index):
    char = text[index]

    if char not in ".!?":
        return False

    if index == len(text) - 1:
        return True

    next_char = text[index + 1]
    return next_char in [" ", "\n"]


def type_like_person(text):
    print("Open your Google Doc in the browser.")
    print("Click inside the document where you want typing to start.")
    print("Typing starts in 8 seconds...")
    time.sleep(8)
    sentence_count = 0
    next_long_pause_at = random.randint(*LONG_PAUSE_SENTENCES_RANGE)

    for i, char in enumerate(text):
        if char == "\n":
            pyautogui.press("enter")
            time.sleep(random.uniform(*NEWLINE_PAUSE_RANGE))
            continue

        if char == "\t":
            pyautogui.press("tab")
            time.sleep(random.uniform(*KEY_DELAY_RANGE))
            continue

        if ord(char) > 127:
            paste_unicode(char)
        else:
            pyautogui.write(char)

        time.sleep(random.uniform(*KEY_DELAY_RANGE))

        if char in ",;:":
            time.sleep(random.uniform(*COMMA_PAUSE_RANGE))

        if is_sentence_end(text, i):
            sentence_count += 1

            if sentence_count >= next_long_pause_at:
                time.sleep(LONG_PAUSE_SECONDS)
                next_long_pause_at = sentence_count + random.randint(*LONG_PAUSE_SENTENCES_RANGE)
            else:
                time.sleep(random.uniform(*SHORT_SENTENCE_PAUSE_RANGE))

def main():
    try:
        print("Hello from google-doc-type!")
        a = input('Do u have a docx or pdf or txt file in the parent folder? If so, docx: 1, pdf: 2, txt: 3, no: 0.')
        match a:
            case '0':
                if TEXT: 
                    type_like_person(TEXT)
                elif len(sys.argv) > 1:
                    type_like_person(sys.argv[1])
                else: 
                    exit('You dont embed your text in code, and do not add text in cli parameter.')
            case '2':
                file_name = input('your pdf name: ')
                with pdfplumber.open(file_name) as pdf:
                    full_text = ''
                    for i in pdf.pages:
                        full_text += (i.extract_text() or '') + '\n'
                type_like_person(full_text)
            case '1':
                file_name = input('your docx name: ')
                type_like_person(extract_text_docx(file_name))
            case '3':
                file_name = input('your txt name: ')
                try:
                    with open(file_name, 'r', encoding='utf-8') as f:
                        full_text = f.read()
                except UnicodeDecodeError:
                    with open(file_name, 'r', encoding=locale.getpreferredencoding()) as f:
                        full_text = f.read()
                type_like_person(full_text)
            case _: 
                exit(1)
        print("Done.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()