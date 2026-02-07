import nltk
from nltk.stem import LancasterStemmer
import numpy as np

stemmer = LancasterStemmer()

def clean_up_sentence(sentence):
    """Tokenize and stem the sentence."""
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [stemmer.stem(word.lower()) for word in sentence_words]
    return sentence_words

def bow(sentence, words, show_details=True):
    """Convert sentence to bag of words array."""
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for s in sentence_words:
        for i, w in enumerate(words):
            if w == s:
                bag[i] = 1
    return np.array(bag)