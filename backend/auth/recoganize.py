import time
import cv2
import pyautogui as p
from backend.command import speak

def AuthenticateFace():
    flag = 0                  
    already_spoken = False     

    # Load LBPH Model
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read('backend/auth/trainer/trainer.yml')

    # Load Haarcascade
    faceCascade = cv2.CascadeClassifier('backend/auth/haarcascade_frontalface_default.xml')

    # ID Names (Index 0 must match ID 0 in your trainer.yml)
    names = ["shivani", "Shruti"]   
    
    speak("Please look into the camera.")
    time.sleep(1)

    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cam.set(3, 640)
    cam.set(4, 480)

    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    timeout = 15  # Slightly increased timeout
    start_time = time.time()

    while True:
        if time.time() - start_time > timeout:
            if not already_spoken:
                speak("Authentication timeout.")
            break

        ret, img = cam.read()
        if not ret:
            break

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Improvement: Normalize lighting to improve accuracy
        gray = cv2.equalizeHist(gray)

        faces = faceCascade.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH))
        )

        for (x, y, w, h) in faces:
            # Predict returns [ID, Confidence Distance]
            id, conf = recognizer.predict(gray[y:y+h, x:x+w])

            # --- LBPH LOGIC: LOWER CONFIDENCE = BETTER MATCH ---
            # 0 is a perfect match. 
            # 45-60 is usually a good threshold for "Known"
            # Above 70-80 is usually "Unknown"
            
            if conf < 85:  # Adjust this number (lower = stricter)
                try:
                    final_name = names[id]
                except IndexError:
                    final_name = "User"

                flag = 1
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(img, f"{final_name}", (x, y - 5), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                
                speak(f"Access granted. Welcome {final_name}.")
                break

            else:
                # If distance is high, it's an unknown person
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.putText(img, "Unknown", (x, y - 5), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                
                if not already_spoken:
                    speak(f"Access denied. Unknown person detected.")
                    already_spoken = True
                break
                
                # We don't speak "Unknown" immediately to avoid spamming 
                # while the camera is still trying to focus.

        cv2.imshow("Face Authentication", img)

        if flag == 1:
            # Brief pause to show the green box before closing
            cv2.waitKey(1000) 
            break

        if cv2.waitKey(10) & 0xff == 27: # Press 'ESC' to exit
            break

    cam.release()
    cv2.destroyAllWindows()
    return flag
