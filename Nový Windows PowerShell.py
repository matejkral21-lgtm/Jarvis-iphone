import speech_recognition as sr
import pyttsx3
import tkinter as tk
from tkinter import messagebox
import subprocess
import threading

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

# Initialize speech recognizer
r = sr.Recognizer()

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice commands."""
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print(f"Recognized: {command}")
        process_command(command)
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
    except sr.RequestError:
        speak("Could not request results. Check your internet connection.")

def process_command(command):
    """Process voice commands."""
    if "hello" in command:
        speak("Hello! How can I assist you?")
    elif "open notepad" in command:
        subprocess.Popen("notepad.exe")
        speak("Opening Notepad.")
    elif "open chrome" in command:
        subprocess.Popen("chrome.exe")
        speak("Opening Chrome.")
    elif "what is the time" in command:
        import datetime
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The current time is {current_time}.")
    elif "goodbye" in command:
        speak("Goodbye!")
        exit()
    else:
        speak("I don't understand that command.")

def start_listening():
    """Start listening in a separate thread."""
    threading.Thread(target=listen).start()

# GUI Setup
root = tk.Tk()
root.title("JARVIS Assistant")
root.geometry("400x300")

label = tk.Label(root, text="Click the button to activate JARVIS", font=("Arial", 14))
label.pack(pady=20)

def on_button_click():
    start_listening()

button = tk.Button(root, text="Activate JARVIS", font=("Arial", 12), command=on_button_click)
button.pack(pady=10)

# Run the GUI
root.mainloop()
