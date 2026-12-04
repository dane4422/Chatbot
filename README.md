# Neural Network Response Chatbot
Rover is a car dealership chatbot built in Python. It uses a small neural network to work out what the user means, picks a matching reply and reads it aloud in a Tkinter desktop app.

You type a message, Rover sorts it into an intent (a greeting, a question about the cars, a purchase and so on), and then it replies with one of that intent's responses.

Chatbot GUI code

# ✨ Features
- **Intent classification** with a Keras feed-forward neural network

- **NLP preprocessing** with NLTK: tokenization and WordNet lemmatization

- **Bag-of-words** encoding of what the user types

- **Confidence threshold** (0.35) so that weak guesses are filtered out

- **Desktop GUI** made with Tkinter: a scrolling chat window, an input field, an "Ask" button and Enter-to-send

- **Text-to-speech** replies through pyttsx4

- **Editable knowledge base**: add new topics by editing intents.json and retraining

# Project Structure

```
Chatbot/
├── chat1.py           # Preprocesses the data, then builds, trains and saves the model
├── training 2.py      # Prediction functions + Tkinter GUI (run this to chat)
├── intents.json       # Tags, patterns and responses the bot learns from
├── chatbot1.keras     # Saved trained model
├── words1.pk1         # Pickled vocabulary (lemmatized words)
├── classes1.pk1       # Pickled list of intent tags
└── supercar.png       # Logo shown in the GUI
```

# 🧠 How It Works

### 1. The intents file (`intents.json`)

Each intent has a **tag**, some example **patterns** that a user might type and a list of **responses**:

```json
{"details": [
  {"tag": "greetings",
   "patterns": ["hello", "hey", "hi", "good day", "Greetings", "what's up?", "how is it going?"],
   "responses": ["Hello!", "Hey!", "wassup!"],
   "context_set": ""
  },
  {"tag": "name",
   "patterns": ["what is your name", "who are you", "what should i call you"],
   "responses": ["My name is Rover", "I'm Rover", "Rover"],
   "context_set": ""
  }
]}
```

The current intents are `greetings`, `goodbye`, `name`, `job`, `continue`, `cars`, `chevrolet`, `ferrari`, `porsche`, `business` and `Yes`. Together they cover a short sales conversation about the Chevrolet Corvette, the Porsche 718 Cayman and the Ferrari F8.

### 2. Preprocessing (`chat1.py`)

1. Every pattern is **tokenized** into individual words with `nltk.word_tokenize`.
2. All the words go into a `words` list. Each tokenized pattern is stored in `documents` together with its tag, and every unique tag is added to `classes`.
3. Punctuation in `ignore_words` (`? , . !`) is removed and every word is **lemmatized** into its base form.
4. `words` and `classes` are saved with `pickle` so that the chat script can use them later.

### 3. Building the training data

Every document becomes a training pair:

- **Bag of words (input):** each word in the vocabulary gets a `1` if it appears in the pattern and a `0` if it doesn't.
- **Output row (label):** a one-hot vector as long as the number of tags. The `1` is placed at the index of the pattern's tag.

For example, if the classes are `['greeting', 'goodbye', 'name', 'job']`, an output row of `[0, 0, 0, 1]` means the pattern belongs to `job`.

The pairs are split into `train_x` (bags) and `train_y` (output rows) and turned into NumPy arrays.

### 4. The neural network

```python
model = keras.models.Sequential([
    keras.layers.Dense(128, input_shape=(shape,), activation='relu'),
    keras.layers.Dropout(0.5),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dropout(0.5),
    keras.layers.Dense(output_layer, activation='softmax')
])

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
model.fit(train_x, train_y, epochs=50, batch_size=5)
model.save('chatbot1.keras')
```

| Layer | Units | Activation | Purpose |
|---|---|---|---|
| Dense | 128 | ReLU | Input layer; its size matches the vocabulary |
| Dropout | 50% | n/a | Reduces overfitting |
| Dense | 64 | ReLU | Hidden layer |
| Dropout | 50% | n/a | Reduces overfitting |
| Dense | number of tags | Softmax | Gives a probability for each intent |

Training runs for **50 epochs**. An epoch is one complete pass through the training data, and accuracy and loss are reported for each one.

### 5. Getting a response (`training 2.py`)

| Function | What it does |
|---|---|
| `clean_sentence(sentence)` | Tokenizes and lemmatizes the user's message |
| `bag_of_words(sentence, words)` | Turns the cleaned message into a NumPy bag-of-words array |
| `prediction(sentence)` | Runs the model and keeps intents with a probability above **0.35**, returning each tag with its probability |
| `responses(intents_list)` | Finds the predicted tag in `intents.json` and returns a random response from it |
| `botreply()` | Connects the GUI to the model: it reads the input, shows the exchange and speaks the reply |

### 6. The GUI

The Tkinter window (600×800, titled **"Master car lover"**) contains:

- A `supercar.png` logo banner
- A scrolling chat area that shows `You:` and `Bot:` messages
- An input field and an **Ask** button (pressing **Enter** also sends)
- Spoken replies from `pyttsx4`

## 🛠️ Built With

- [Python](https://www.python.org/)
- [TensorFlow / Keras](https://www.tensorflow.org/): neural network
- [NLTK](https://www.nltk.org/): tokenization and lemmatization
- [NumPy](https://numpy.org/): array handling
- [Tkinter](https://docs.python.org/3/library/tkinter.html): GUI
- [pyttsx4](https://pypi.org/project/pyttsx4/): text-to-speech
