import re


def split_sentences(text):
    sentences = re.split(r'(?<=[.?!])\s+', text.strip())
    sentences = [s for s in sentences if s]
    
    for sentence in sentences:
        print(sentence)
    print(f"Предложений в тексте: {len(sentences)}")


if __name__ == '__main__':
    sample_text = "He jests at scars. That never felt a wound!   Hello, friend!   Are you OK?"
    split_sentences(sample_text)

