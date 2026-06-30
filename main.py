import speech_recognition as sr
import pyautogui
import pyttsx3
import webbrowser
import datetime
import time
import musicLibrary
import news
import ai
import os
import weather

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# Initialize Speech Recognition
r = sr.Recognizer()

speak("Initializing Jarvis")

while True:

    with sr.Microphone() as source:
        print("\nListening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You said:", command)

        # Stop Jarvis
        if ("stop jarvis" in command or
            "exit jarvis" in command or
            "shutdown jarvis" in command):

            speak("Shutting down Jarvis. Goodbye Ashok.")
            break

        # Wake Word Detection
        if "jarvis" in command:

            # Open Websites
            if "open google" in command:
                speak("Opening Google")
                webbrowser.open("https://www.google.com")

            elif "open youtube" in command:
                speak("Opening YouTube")
                webbrowser.open("https://www.youtube.com")

            elif "open facebook" in command:
                speak("Opening Facebook")
                webbrowser.open("https://www.facebook.com")

            elif "open linkedin" in command:
                speak("Opening LinkedIn")
                webbrowser.open("https://www.linkedin.com")

            elif "open github" in command:
                speak("Opening GitHub")
                webbrowser.open("https://github.com")

            # Time
            elif "time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speak(f"The time is {current_time}")

            # Date
            elif "date" in command:
                current_date = datetime.datetime.now().strftime("%d %B %Y")
                speak(f"Today's date is {current_date}")

            # Music Commands
            elif "play" in command:

                song = command.replace("jarvis play", "").strip()

                if song in musicLibrary.music:
                    speak(f"Playing {song}")
                    webbrowser.open(musicLibrary.music[song])

                else:
                    speak("Song not found in library")

            # Python Info
            elif "what is python" in command:
                speak(
                    "Python is a high level programming language used for software development, automation, artificial intelligence and data science."
                )

            # News
            elif "news" in command:
                speak("Here are today's top headlines")

                headlines = news.get_news()

                for headline in headlines:
                    print(headline)
                    speak(headline)
                    time.sleep(1)
                    
            elif "open notepad" in command:
                speak("Opening Notepad")
                os.system("notepad")

            elif "open calculator" in command:
                speak("Opening Calculator")
                os.system("calc")

            elif "open paint" in command:
                speak("Opening Paint")
                os.system("mspaint")
            elif "take screenshot" in command:

                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

                filename = f"screenshot_{timestamp}.png"

                screenshot = pyautogui.screenshot()

                screenshot.save(filename)

                speak("Screenshot taken successfully")
            elif "weather" in command:

                report = weather.get_weather("Hyderabad")

                speak(report)
            elif "open visual studio code" in command or "open vs code" in command:
                speak("Opening Visual Studio Code")

                os.startfile(
                    r"C:\Users\Nadiminti Ashok\AppData\Local\Programs\Microsoft VS Code\Code.exe"
                )
            elif "open chrome" in command:
                speak("Opening Chrome")

                os.startfile(
                    r"C:\Program Files\Google\Chrome\Application\chrome.exe"
                )
            else:
                try:
                    speak("Thinking")

                    question = command.replace("jarvis", "").strip()

                    answer = ai.ask_ai(question)

                    print(answer)

                    speak(answer)

                except Exception as e:
                    print(e)
                    speak("Sorry, I cannot connect to the AI service right now.")

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError:
        print("Speech recognition service unavailable")

    except Exception as e:
        print("Error:", e)