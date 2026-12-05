import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import datetime
import pywhatkit as kit

# Initialize the recognizer and the text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    with sr.Microphone() as source:
        print("sun raha hu...")
        audio = recognizer.listen(source)
        command = ""
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
        except sr.UnknownValueError:
            print("samaj me nhai aaya")
        return command.lower()

def process_command(command):
    if 'wikipedia' in command:
        speak("Searching Wikipedia...")
        command = command.replace("wikipedia", "")
        result = wikipedia.summary(command, sentences=2)
        speak(result)
    
    elif 'open youtube' in command:
        webbrowser.open("https://www.youtube.com")
    
    elif 'open google' in command:
        webbrowser.open("https://www.google.com")
    
    elif 'date' in command:
        speak("19 April 2024")
    
    elif 'tum mujhe jante ho' in command:
        speak(f"yes you are my master how create me and show this world thank you master")

    elif 'time kya hai' in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time}")
    elif 'tapman' in command:
        speak("37 degree celsius")

    elif 'how r u' in command:
        speak(f"I am amazing lord shivaaa is great")    

    elif 'exit' in command:
        speak("jai shri ram ")
        exit()

if __name__ == "__main__":
    speak("hi Tarun what help you need")
    while True:
        command = take_command()
        process_command(command)