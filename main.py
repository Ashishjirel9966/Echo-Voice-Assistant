import datetime
import sys
import time
import pyttsx3
import speech_recognition as sr
import webbrowser
import pyautogui
import os
import pywhatkit as kit
import pygetwindow as gw
from pywinauto import Application
import json
import pickle
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np
import time
import webbrowser
import urllib.parse
import psutil

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.keras")

with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder = pickle.load(encoder_file)

CONFIDENCE_THRESHOLD = 0.6



def initialize_engine():
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate-50)
    volume = engine.getProperty('volume')
    engine.setProperty('volume', volume+0.25)
    return engine

def speak(text):
    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()

def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening.......", end="", flush=True)
        r.pause_threshold=1.0
        r.phrase_threshold=0.3
        r.sample_rate = 48000
        r.dynamic_energy_threshold=True
        r.operation_timeout=5
        r.non_speaking_duration=0.5
        r.dynamic_energy_adjustment=2
        r.energy_threshold=4000
        r.phrase_time_limit = 10
        # print(sr.Microphone.list_microphone_names())
        audio = r.listen(source)
    try:
        print("\r" ,end="", flush=True)
        print("Recognizing......", end="", flush=True)
        query = r.recognize_google(audio, language='en-in')
        print("\r" ,end="", flush=True)
        print(f"User said : {query}\n")
    except Exception as e:
        print("Say that again please")
        return "None"
    return query



def cal_day():
    day = datetime.datetime.today().weekday() + 1
    day_dict={
        1:"Sunday",
        2:"Monday",
        3:"Tuesday",
        4:"Wednesday",
        5:"Thursday",
        6:"Friday",
        7:"Saturday"
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(day_of_week)
    return day_of_week

def greeting():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I:%M:%p")
    day = cal_day()
    speak("I am Echo . the voice assistant")
    if (hour >= 0) and (hour <= 12) and ('AM' in t):
        speak(f"Good morning, it's {day} and the time is {t}")
    elif (hour >= 12) and (hour <= 16) and ('PM' in t):
        speak(f"Good afternoon, it's {day} and the time is {t}")
    else:
        speak(f"Good evening, it's {day} and the time is {t}")


def social_media(command):
    if 'facebook' in command:
        speak("opening your facebook")
        webbrowser.open("https://www.facebook.com/")
    elif 'whatsapp' in command:
        speak("opening your whatsapp")
        webbrowser.open("https://web.whatsapp.com/")
    elif 'discord' in command:
        speak("opening your discord server")
        webbrowser.open("https://discord.com/")
    elif 'instagram' in command:
        speak("opening your instagram")
        webbrowser.open("https://www.instagram.com/")
    else:
        speak("No result found")

def schedule():
    day = cal_day().lower()
    speak("Boss today's schedule is ")
    week={
    "monday": "Boss, from 9:00 to 9:50 you have Algorithms class, from 10:00 to 11:50 you have System Design class, from 12:00 to 2:00 you have a break, and today you have Programming Lab from 2:00 onwards.",
    "tuesday": "Boss, from 9:00 to 9:50 you have Web Development class, from 10:00 to 10:50 you have a break, from 11:00 to 12:50 you have Database Systems class, from 1:00 to 2:00 you have a break, and today you have Open Source Projects lab from 2:00 onwards.",
    "wednesday": "Boss, today you have a full day of classes. From 9:00 to 10:50 you have Machine Learning class, from 11:00 to 11:50 you have Operating Systems class, from 12:00 to 12:50 you have Ethics in Technology class, from 1:00 to 2:00 you have a break, and today you have Software Engineering workshop from 2:00 onwards.",
    "thursday": "Boss, today you have a full day of classes. From 9:00 to 10:50 you have Computer Networks class, from 11:00 to 12:50 you have Cloud Computing class, from 1:00 to 2:00 you have a break, and today you have Cybersecurity lab from 2:00 onwards.",
    "friday": "Boss, today you have a full day of classes. From 9:00 to 9:50 you have Artificial Intelligence class, from 10:00 to 10:50 you have Advanced Programming class, from 11:00 to 12:50 you have UI/UX Design class, from 1:00 to 2:00 you have a break, and today you have Capstone Project work from 2:00 onwards.",
    "saturday": "Boss, today you have a more relaxed day. From 9:00 to 11:50 you have team meetings for your Capstone Project, from 12:00 to 12:50 you have Innovation and Entrepreneurship class, from 1:00 to 2:00 you have a break, and today you have extra time to work on personal development and coding practice from 2:00 onwards.",
    "sunday": "Boss, today is a holiday, but keep an eye on upcoming deadlines and use this time to catch up on any reading or project work."
    }
    if day in week.keys():
        speak(week[day])

def openApp(command):
    if "calculator" in command:
        speak("opening calculator")
        os.startfile('C:\\Windows\\System32\\calc.exe')
    elif "notepad" in command:
        speak("opening notepad")
        os.startfile('C:\\Windows\\System32\\notepad.exe')
    elif "paint" in command:
        speak("opening paint")
        os.startfile('C:\\Windows\\System32\\mspaint.exe')
    elif "play" in command:
        song = command.replace("play", "").strip()
        speak(f"Playing {song} on YouTube")
        kit.playonyt(song)

def closeApp(command):
    if "calculator" in command:
        speak("closing calculator")
        os.system("taskkill /f /im calc.exe")
    elif "notepad" in command:
        speak("closing notepad")
        os.system('taskkill /f /im notepad.exe')
    elif "paint" in command:
        speak("closing paint")
        os.system('taskkill /f /im mspaint.exe')
    elif "youtube" in command or "music" in command:
        speak("Closing YouTube")
        os.system("taskkill /f /im chrome.exe")


def close_youtube_tab():
    windows = [w for w in gw.getWindowsWithTitle('YouTube')]
    if not windows:
        speak("I can't find any YouTube tab open.")
        return

    yt_win = windows[0]

    app = Application(backend="uia").connect(handle=yt_win._hWnd)
    window = app.window(handle=yt_win._hWnd)
    window.set_focus()
    time.sleep(0.3)

    pyautogui.hotkey('ctrl', 'w')
    speak("Closed the YouTube tab playing music.")

def browsing(query):
    if 'google' in query:
        speak("Boss, what should i search on google..")
        s = command().lower()
        webbrowser.open(f"{s}")

def search_chatgpt():
    speak("What should I ask ChatGPT?")
    user_query = command().lower()
    encoded_query = urllib.parse.quote(user_query)
    chatgpt_url = f"https://chat.openai.com/?q={encoded_query}"
    webbrowser.open(chatgpt_url)

def condition():
    # CPU usage
    cpu_usage = psutil.cpu_percent()
    speak(f"The CPU is currently at {cpu_usage} percent.")

    # Battery info
    battery = psutil.sensors_battery()
    percentage = battery.percent
    speak(f"Our system battery is at {percentage} percent.")

    # Charging status
    if percentage >= 80:
        speak("We have plenty of charge to keep going without worries.")
    elif 40 <= percentage < 80:
        speak("We might want to plug in soon to keep our power stable.")
    elif percentage < 40:
        speak("Warning, power is running low! Please connect to a charger soon, or it may shutdown.")


if __name__ == "__main__":
    greeting()
    while True:
        query = command().lower()
        # query  = input("Enter your command-> ")
        if ('facebook' in query) or ('discord' in query) or ('whatsapp' in query) or ('instagram' in query):
            social_media(query)
        elif ("university time table" in query) or ("schedule" in query):
            schedule()
        elif ("volume up" in query) or ("increase volume" in query):
            pyautogui.press("volumeup")
            speak("Volume increased")
        elif ("volume down" in query) or ("decrease volume" in query):
            pyautogui.press("volumedown")
            speak("Volume decrease")
        elif ("volume mute" in query) or ("mute the sound" in query):
            pyautogui.press("volumemute")
            speak("Volume muted")
        elif ("open calculator" in query) or ("open notepad" in query) or ("open paint" in query):
            openApp(query)
        elif ("close calculator" in query) or ("close notepad" in query) or ("close paint" in query):
            closeApp(query)
        elif ("play" in query):
            openApp(query)
        elif "close youtube" in query or "stop music" in query or "close music" in query:
            close_youtube_tab()
        elif ("what" in query) or ("who" in query) or ("how" in query) or ("hi" in query) or ("thanks" in query) or ("hello" in query) or ("joke" in query):
            padded_sequences = pad_sequences(tokenizer.texts_to_sequences([query]), maxlen=20, truncating='post')
            result = model.predict(padded_sequences)[0]
            confidence = np.max(result)
            predicted_index = np.argmax(result)

            CONFIDENCE_THRESHOLD = 0.6

            if confidence >= CONFIDENCE_THRESHOLD:
                tag = label_encoder.inverse_transform([predicted_index])[0]
                responses = next((intent['responses'] for intent in data['intents'] if intent['tag'] == tag), None)
                if responses:
                    speak(np.random.choice(responses))
                else:
                    speak("Sorry, I don't have a response for that.")
            else:
                  speak("Sorry, I didn't quite catch that. Could you please rephrase?")

        elif "open gpt" in query:
             search_chatgpt()
        elif ("open google" in query):
            browsing(query)

        elif ("system condition" in query) or ("condition of the system" in query):
            speak("checking the system condition")
            condition()
        elif query in ["exit", "quit", "stop"]:
            speak("Goodbye, Boss! Have a great day.")
            sys.exit()

        else:
            speak("Sorry, I don't know how to help with that yet.")
