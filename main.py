import os
import eel
from backend.auth import recoganize
from backend.feature import *
from backend.command import *



def start():
    
    eel.init("frontend") 
    #  play_background_music()
    
    play_assistant_sound()
    @eel.expose
    def init():
        eel.hideLoader()
        speak("Welcome to BARO")
        speak("Ready for face authentication")
        flag = recoganize.AuthenticateFace()
        if flag ==1:
            eel.hideFaceAuth()
            eel.hideFaceAuthSuccess()
            eel.hideStart()
            play_assistant_sound()
        else:
            speak("please try again")
            exit()
            
            
        
    os.system('start msedge.exe --app="http://127.0.0.1:8000/index.html"')
    
    
    
    eel.start("index.html", mode=None, host="localhost", block=True) 

