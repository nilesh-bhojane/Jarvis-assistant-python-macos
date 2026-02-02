import speech_recognition as sr
import pyttsx3
import os 
import wikipedia
from reportlab.pdfgen import canvas

# ---------- Voice ----------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ---------- Listener (macOS stable) ----------
r = sr.Recognizer()
mic = sr.Microphone()

def listen():
    with mic as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.8)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="en-IN")
        print("Heard:", text)
        return text.lower()
    except:
        return ""

# ---------- Context ----------
last_action = None

# ---------- Actions ----------
def open_google():
    os.system("open https://www.google.com")
    speak("Opening Google")

def open_youtube():
    os.system("open https://www.youtube.com")
    speak("Opening YouTube")

def create_pdf():
    c = canvas.Canvas("jarvis_created.pdf")
    c.drawString(100, 750, "PDF created by Jarvis")
    c.save()
    speak("PDF created")

# ---------- Offline Brain ----------
def offline_answer(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except:
        return "Sorry, I could not find an answer for that."

# ---------- Main Loop ----------
print("Jarvis running. Say 'hey jarvis'.")

while True:
    text = listen()

    if "hey jarvis" in text:
        speak("Hello, How can I help you ? !")
        command = listen()

        if "google" in command:
            open_google()
            last_action = open_google

        elif "youtube" in command:
            open_youtube()
            last_action = open_youtube

        elif "pdf" in command:
            create_pdf()
            last_action = create_pdf

        elif "repeat" in command or "do it again" in command:
            if last_action:
                speak("Repeating")
                last_action()
            else:
                speak("Nothing to repeat")

        elif "stop" in command or "exit" in command:
            speak("Goodbye")
            break

        else:
            speak("Let me think")
            answer = offline_answer(command)
            print("Answer:", answer)
            speak(answer)
