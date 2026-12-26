
# Sentence Analysis Using Functions and Dictionaries

def analyse_sentence(sentence):

    words = sentence.lower().split()

    total_words = len(words)

    if total_words > 0:
        longest_word = max(words, key=len)
    else:
        longest_word = "None"

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    print("Total Number of Words:", total_words)
    print("Longest Word:", longest_word)
    print("Word Frequency:")

    for word, count in word_count.items():
        print(word, ":", count)


sentence = input("Enter a sentence: ")
analyse_sentence(sentence)
