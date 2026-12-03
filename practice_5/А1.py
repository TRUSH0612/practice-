def shorten_text(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        if right == -1:
            break
        text = text.replace(text[left:right + 1], '')
    return ' '.join(text.split()).replace(' .', '.')


if __name__ == '__main__':
    sample_text = "Падал прошлогодний снег."
    print("Исходный текст:", sample_text)
    print("Укороченный текст:", shorten_text(sample_text))