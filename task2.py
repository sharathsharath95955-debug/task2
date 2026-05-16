import webbrowser
import datetime
import pyttsx3
import os

engine = pyttsx3.init()

def speak(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

speak("Hello! I am your assistant.")

while True:
    command = input("Enter command: ").lower()

    if command == "open browser":
        webbrowser.open("https://google.com")
        speak("Opening browser")

    elif command == "time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak("Current time is " + current_time)

    elif command == "play music":
        music_path = "C:/Users/YourName/Music/song.mp3" 
        os.startfile(music_path)
        speak("Playing music")

    elif command == "hello":
        speak("Hello, how can I help you")

    elif command == "exit":
        speak("Goodbye")
        break

    else:
        speak("Command not found")