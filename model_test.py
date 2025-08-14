import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np
import time

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.keras")

with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder = pickle.load(encoder_file)

CONFIDENCE_THRESHOLD = 0.6


def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    seq = tokenizer.texts_to_sequences([user_input])
    padded = pad_sequences(seq, maxlen=20, truncating='post')

    pred = model.predict(padded)[0]
    confidence = np.max(pred)
    predicted_index = np.argmax(pred)

    if confidence < CONFIDENCE_THRESHOLD:
        return "Sorry, I didn't get that. Can you try again?"

    tag = label_encoder.inverse_transform([predicted_index])[0]

    for intent in data['intents']:
        if intent['tag'] == tag:
            return np.random.choice(intent['responses'])

    return "Sorry, I don't have a response for that."


if __name__ == "__main__":
    print("Echo is ready! Type 'quit' or 'exit' to stop.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['quit', 'exit']:
            print("Goodbye!")
            break

        response = chatbot_response(user_input)
        for char in response:
            print(char, end='', flush=True)
            time.sleep(0.02)
        print()
