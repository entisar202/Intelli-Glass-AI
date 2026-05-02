import cv2
import pytesseract
import pyttsx3
import speech_recognition as sr
import numpy as np
import threading
import time

# 🔧 Set your Tesseract path (IMPORTANT)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class IntelliGlassAI:
    def init(self):
        # Initialize TTS
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)

        # Voice recognizer
        self.recognizer = sr.Recognizer()

        # Camera
        self.cap = cv2.VideoCapture(0)

        # Emergency contact (simulation)
        self.emergency_contact = "+251900000000"

        self.running = True

    # 🔊 SPEAK
    def speak(self, text):
        print("🔊:", text)
        self.engine.say(text)
        self.engine.runAndWait()

    # 📸 OCR FUNCTION
    def read_text_from_camera(self):
        self.speak("Scanning text")
        ret, frame = self.cap.read()

        if not ret:
            self.speak("Camera error")
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)

        if text.strip() == "":
            self.speak("No text detected")
        else:
            self.speak("Detected text is")
            self.speak(text)

    # 🔺 SYMBOL DETECTION (basic)
    def detect_symbols(self):
        self.speak("Detecting symbols")
        ret, frame = self.cap.read()

        if not ret:
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)

        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            approx = cv2.approxPolyDP(cnt, 0.04 * cv2.arcLength(cnt, True), True)

            if len(approx) == 3:
                self.speak("Triangle detected")
                return
            elif len(approx) == 4:
                self.speak("Rectangle detected")
                return
            elif len(approx) > 8:
                self.speak("Circle detected")
                return

        self.speak("No clear symbol found")

    # ⚠️ EMERGENCY FUNCTION
    def send_emergency(self):
        self.speak("Emergency mode activated")
        print(f"📞 Sending alert to {self.emergency_contact}")
        # You can integrate SMS API like Twilio here

    # 🎤 VOICE COMMANDS
    def listen_commands(self):
        with sr.Microphone() as source:
            print("🎤 Listening...")
            audio = self.recognizer.listen(source)

        try:
            command = self.recognizer.recognize_google(audio).lower()
            print("🧠 Command:", command)
            return command
        except:
            return ""

    # 🧠 MAIN LOOP
    def run(self):
        self.speak("Intelli Glass AI started")

        while self.running:
            command = self.listen_commands()

            if "read text" in command:
                self.read_text_from_camera()

            elif "detect symbol" in command:
                self.detect_symbols()

            elif "emergency" in command or "help" in command:
                self.send_emergency()

            elif "stop" in command or "exit" in command:
                self.speak("Shutting down")
                self.running = False

            else:
                self.speak("Command not recognized")

        self.cap.release()
        cv2.destroyAllWindows()


# 🚀 RUN APP
if name == "main":
    app = IntelliGlassAI()
    app.run()