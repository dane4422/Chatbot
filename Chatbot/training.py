import pickle
import random
import json
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer

from Chatbot.chat1 import model

lemmatizer = WordNetLemmatizer()
info = json.loads(open('intents.json').read())

words = pickle.load(open('words.pk1', 'rb'))
classes = pickle.load(open('classes.pk1', 'rb'))

def clean_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    for word in sentence_words:
        word = lemmatizer.lemmatize(word)
    return sentence_words


def bag_of_words(sentence, words):
    sentence_words = clean_sentence(sentence)
    bag = [0] * len(words)
    for number_words in sentence_words:
        for x, word in enumerate(words):
            if word == number_words:
                bag[x] = 1
    return np.array(bag)


def prediction(sentence, model):
    collection = bag_of_words(sentence,words)
    collection = collection.reshape(1, -1)
    results = model.predict(collection)[0]
    threshold = 0.25
    results = [[i, r] for i, r in enumerate(results) if r > threshold]

    results.sort(key=lambda x: x[1], reverse=True)
    return_list = []
    for r in results:
        return_list.append({'intent': classes[r[0]], 'probability': str(r[1])})
    return return_list

def responses(intents_list):
    tag = intents_list[0]['intent']
    list_intents = info['intents']
    for i in list_intents:
        if i["tag"] == tag:
            result = random.choice(i['responses'])
            break
    return result

while True:
    message = input("User:")
    predict = prediction(message)
    res = responses(predict)
    print(res)
    if message =='quit':
        break