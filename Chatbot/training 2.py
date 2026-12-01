import pickle
import random
import json
import numpy as num
import nltk
from tkinter import *
import pyttsx4
from nltk.stem import WordNetLemmatizer

from Chatbot.chat1 import model

lemmatizer = WordNetLemmatizer()
info = json.loads(open('intents.json').read())

words = pickle.load(open('words1.pk1', 'rb'))
classes = pickle.load(open('classes1.pk1', 'rb'))

def clean_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    for word in sentence_words:
        lemmatizer.lemmatize(word)

    return sentence_words


def bag_of_words(sentence, words):
    sentence_words = clean_sentence(sentence)
    bag = [0] * len(words)
    for number_words in sentence_words:
        for x, word in enumerate(words):
            if word == number_words:
                bag[x] = 1
    return num.array(bag)


def prediction(sentence):
    collection = bag_of_words(sentence,words)
    results = model.predict(num.array([collection]))[0]
    threshold = 0.35
    results = [[i, process] for i, process in enumerate(results) if process > threshold]
    return_list = []
    for process in results:
        return_list.append({'intent': classes[process[0]], 'probability': str(process[1])})

    return return_list

def responses(intents_list):
    tag = intents_list[0]['intent']
    list_intents = info['details']
    for selection in list_intents:
        if selection["tag"] == tag:
            result = random.choice(selection['responses'])
            break
    print(result)
    return result

#GUI

def botreply():
    question=questionField.get()
    bot=responses(prediction(question))
    textarea.insert(END,"You: "+question+ '\n\n')
    textarea.insert(END,"Bot: "+bot+ '\n\n')
    pyttsx4.speak(bot)
    questionField.delete(0,END)


root =Tk()

root.geometry('600x800')
root.title("Master car lover")
root.config(bg='blue')


logoPic=PhotoImage(file='supercar.png')
logoPicLabel=Label(root,image=logoPic, bg='blue')
logoPicLabel.pack(pady=5)

centerFrame=Frame(root)
centerFrame.pack()

scrollbar=Scrollbar(centerFrame)
scrollbar.pack(side='right',fill="y")

textarea=Text(centerFrame, font=('aptos',22),height=12,yscrollcommand=scrollbar.set)
textarea.pack(side='left')
scrollbar.config(command=textarea.yview)

questionField=Entry(root,font=('Times new roman', 20, 'bold'))
questionField.pack(pady=15,fill='x')

sendButton=Button(root,text="Ask",command=botreply)
sendButton.pack()

def enter(event):
    sendButton.invoke()

root.bind('<Return>',enter)
root.mainloop()