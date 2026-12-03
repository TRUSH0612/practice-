def make_abbreviation(text):
    words = text.split()
    abbr = "".join(word[0].upper() for word in words if len(word) >= 3)
    return abbr


if __name__ == '__main__':
    text1 = "New York City"
    text2 = "Yanka Kupala State University of Grodno"
    
    print(f"Ввод: {text1}\nВывод: {make_abbreviation(text1)}\n")
    print(f"Ввод: {text2}\nВывод: {make_abbreviation(text2)}")

