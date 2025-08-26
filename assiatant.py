# importing require modules
import os
import datetime
import pyttsx3
import webbrowser
import pyaudio
import speech_recognition as sr


# create engine for text to speech
engine = pyttsx3.init()
engine.setProperty("rate", 175)

# speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# taking command
def take_command() -> str:
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("listining....")
        audio = listener.listen(source)


        try:
            audio =listener.recognize_google(audio)
            command=command.lower()
            print("you said:",command)
            return command
        except:
            return ""


            
    

# run assistant
def run_assistant():
    command = take_command()
    # if command has time word
    if 'time' in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The correct time {time}")

    elif 'open notepad' in command:
        speak("opening notepad")
        os.system('notepad')

    # open youtube
    elif 'open youtube' in command:
        speak("opening youtube")
        webbrowser.open("https//youtube.com")

    # search in google anu query
    elif 'hey siri' in command:
        query = command.replace("hey siri", "").strip()
        if query:
            uri = f"https://www.google.com/search?={query}"
            speak(f"searchin for {query}")
            webbrowser.open(uri)
        else:
            speak("I am here to assit you")

    
    
    
    

    # stop assistant
    elif 'bye' in command or 'stop' in command:
        speak("okay,bye bye, see u soon")
        exit()

    else:
        speak("I am here to assit you, ask something like open youtube, open notepad and time")


# main function
if __name__ == "__main__":
    speak("Hey hi, jeevamadhuri, I am here to assit you, ask something like open youtube,open notepad and time")
    while True:
        run_assistant()



