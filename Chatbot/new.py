import random
import json
import pickle
import numpy as np
from tensorflow import keras
import nltk
nltk.download('punkt')
nltk.download('wordnet')
from nltk.stem import WordNetLemmatizer
lemmatizer=WordNetLemmatizer()


info = json.loads(open('intents.json').read())

words = []
classes = []
documents = []
ignore_words =['?',",",".","!"]

for intent in info['intents']:
    for pattern in intent['patterns']:
        word_list=nltk.word_tokenize(pattern)
        words.extend(word_list)
        documents.append((word_list, intent['tag']))
        if intent['tag'] not in classes:
            classes.append(intent['tag'])


words = [lemmatizer.lemmatize(word) for word in words if word not in ignore_words]
words = sorted(set(words))
classes = sorted(set(classes))

#pickle.dump(words, open('words1.pk1','wb'))
#pickle.dump(classes, open('classes1.pk1','wb'))

training =[]

output_empty=[0]* len(classes)

for document in documents:
    bag =[]
    word_patterns = document[0]
    word_patterns = [lemmatizer.lemmatize(word.lower()) for word in word_patterns]
    for word in words:
        if word in word_patterns:
            bag.append(1)
        else :
            bag.append(0)

    output_row = list(output_empty)
    output_row[classes.index(document[1])] = 1
    training.append([bag, output_row])


print(words)
print(classes)
print(documents)
print(training)

random.shuffle(training)

train_x= [x[0] for x in training]
train_y= [y[1] for y in training]

train_x=np.array(train_x)
train_y=np.array(train_y)

model = keras.models.Sequential([
    keras.layers.Dense(128, input_shape=(len(train_x[0]),), activation='relu'),
    keras.layers.Dropout(0.5),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dropout(0.5),
    keras.layers.Dense(len(train_y[0]), activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
model.fit(train_x, train_y, epochs= 20, batch_size=5)
model.save('chatbot1.keras')
print("it is done")
print(training)
print(train_x)
print(train_y)
print(output_empty)
print(bag)

