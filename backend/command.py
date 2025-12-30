import datetime
import webbrowser
import pyttsx3
import speech_recognition as sr
import eel
import mtranslate


def to_hinglish(text):
    """
    Convert English → Hindi → Hinglish (Roman Hindi)
    """
    try:
        hindi = mtranslate.translate(text, "hi", "en")
        hinglish = mtranslate.translate(hindi, "en", "hi")
        return hinglish
    except:
        return text


def speak(text): 
    text = str(text) 
    text = to_hinglish(text)

    engine = pyttsx3.init('sapi5') 
    voices = engine.getProperty('voices') 
    engine.setProperty('voice', voices[2].id) 
    engine.setProperty('rate', 174) 
    eel.DisplayMessage(text) 
    engine.say(text) 
    eel.receiverText(text) 
    engine.runAndWait()


def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("I'm listening...")
        eel.DisplayMessage("I'm listening...")
        r.pause_threshold = 1
        r.energy_threshold = 3500
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source,0,4)

    try:
        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        eel.DisplayMessage(query)      
    except Exception as e:
        print("Error:", str(e))
        speak("Sorry, I did not catch that. Could you please repeat?")
        return ""   

    return query.lower()



@eel.expose
def takeAllCommands(message=1):

    if message == 1:
        query = takecommand()  
        print(query)
        eel.senderText(query)
    else:
        query = message  
        print(f"Message received: {query}")
        eel.senderText(query)


    try:
        if  "wake up" in query or "unlock" in query:
            from backend.feature import greetMe
            greetMe()
            from backend.emotion_detection import emotion_detection
            emotion_detection()


            while True:
                query= takecommand().lower()
                if "go to sleep" in query or "sleep mode" in query:
                    speak("Ok sir, You can call me anytime.")
                    break

                # Basic Conversation
                elif "hello" in query or "hii" in query:
                    speak("Hello sir, How are you?")
                elif "thank you" in query:
                    speak("You are welcome sir")
                elif "who are you" in query or "who r u" in query:
                    speak("I am your personal assistant Baro. I am here to make your life easier.")
                elif "what can you do" in query:
                    speak("I suggest you to give me commands, so that I can assist you better.")
                elif "who made you" in query:
                    speak("I was created by a team of developers , who are passionate about, artificial intelligence and voice assistants.")
                elif "what is your name" in query:
                    speak("My name is Baro, ")
                elif "full form of baro" in query:
                    speak("BARO stands for 'Brain Assistant Resource Operator'")
                elif "good work" in query:
                    speak("It's my pleasure to assist you, sir ")

                # Searching from internet
                elif "google" in query:
                    from backend.feature import searchGoogle
                    searchGoogle(query)
                elif "youtube" in query:
                    from backend.feature import searchYoutube
                    searchYoutube(query)
                elif "wikipedia" in query:          
                    from backend.feature import  searchWikipedia
                    searchWikipedia(query)

                # News function
                elif "news" in query:
                    from backend.feature import latestnews
                    latestnews(query)

                elif "stop" in query or "lock" in query or "chup" in query:
                    speak("Ok sir, have a nice day, You can call me anytime. ")
                    break
            
                else:
                    from backend.feature import chatBot
                    chatBot(query)
                    # speak("I didn't understand that. Could you please repeat?")


    except Exception as e:
        print(f"An error occurred: {e}")
        speak("I'm Not Sure What to do. Please try again.")
    
    
    eel.ShowHood()

