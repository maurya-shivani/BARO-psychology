import datetime
import json
import os
from bs4 import BeautifulSoup
import eel
import time
import webbrowser
import pygame
import requests
import wikipedia
from backend.command import speak, takecommand
from backend.config import *
from backend.helper import markdown_to_text
import pyautogui
import pywhatkit as kit
from google import genai
from google.genai import types
from backend.emotion_detection import emotion_detection
from backend.prompt import build_prompt



# Initialize pygame on background music mixer
pygame.mixer.init()

# Define the function to play sound
@eel.expose
def play_assistant_sound():
    sound_file = r"frontend\assets\audio\start_sound.mp3"
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()
    

# Greeting Function
def greetMe():
    hours = int(datetime.datetime.now().hour)
    if hours >= 0 and hours < 12:
        speak("Good Morning Sir")
    elif hours >= 12 and hours < 17:
        speak("Good Afternoon Sir")
    else:
        speak("Good Evening Sir")
    speak("I am Baro, How can I help you today?")

# Search on google
def searchGoogle(query):
    if "google" in query:
        speak("Searching from google......")
        import wikipedia as googleScrap
        query = query.replace(ASSISTANT_NAME, "")
        query = query.replace("google search", "")
        query = query.replace("on google", "")
        query = query.strip()
        speak("This is what I found on Google for " + query)
        try:
            kit.search(query)
            result = googleScrap.summary(query, 1)
            speak(result)    
        except:
            speak("No speakable output available")
   

# Search on YouTube
def searchYoutube(query):
    if "youtube" in query:
        speak("Searching from Youtube......")
        query = query.replace(ASSISTANT_NAME, "")
        query = query.replace("search youtube", "")
        query = query.replace("on youtube", "")
        # speak("This is what I found on YouTube for " + query)
        web ="https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        kit.playonyt(query)
        speak("Done, sir")
    

# Search on Wikipedia
def searchWikipedia(query):
    if "wikipedia" in query:
        speak("Searching from wikipedia......")
        query = query.replace(ASSISTANT_NAME, "")
        query = query.replace("search wikipedia", "")
        query = query.replace("on wikipedia", "")
        try:
            result = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia ..")    
            print(result)
            speak(result)
        except:
            speak("Sorry, I couldn't find any information on Wikipedia for " + query)



# News Function

def latestnews(category="technology"):


    speak("Here are the latest news headlines:")

    params = {
        "apiKey": api_key,
        "language": "en",        
        "category": category,     
        "keywords": "India"
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if "news" in data:
        for i, article in enumerate(data["news"][:5], start=1):  # Top 5 news
            print(f"{i}. {article['title']}")
            speak(f"{i}. {article['title']}")
            # print(f"   -> {article.get('description','No description')}")
            # print(f"   URL: {article['url']}\n")
    else:
        print("No news found or API error:", data)



# Chatbot Function

global   emotion 
# emotion = emotion_detection()

def chatBot(query):
    try:
        query = query.replace(ASSISTANT_NAME, "").replace("Search", "").strip()

        
        emotion_advice = {
            "happy": "It's great to see you positive. Keep this energy.",
            "sad": "It's okay to feel low sometimes. Take a deep breath.",
            "neutral": "I'm listening. Tell me more."
        }


        if not query:
            speak("Please say something")
            return

        prompt = build_prompt(query, emotion)

        client = genai.Client(api_key=GEMINI_KEY)

        config = types.GenerateContentConfig(
            system_instruction="You are an emotionally intelligent virtual assistant.",
            max_output_tokens=700,
            temperature=0.4
        )

        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt,
            config=config
        )

        if response and response.text:
            ai_text = markdown_to_text(response.text)
            advice = emotion_advice.get(emotion, "")
            speak(f"{ai_text} {advice}")
        else:
            speak("I didn't understand that.")

    except Exception as e:
        print("ChatBot Error:", e)
        speak("Something went wrong.")




