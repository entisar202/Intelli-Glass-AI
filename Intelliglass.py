class EytaAI:
    def init(self):
        self.speech = SpeechEngine()
        self.voice = VoiceRecognizer()
        self.ai = AIEngine()
        self.emergency = EmergencySystem()
        self.vision = VisionSystem()
        self.language = LanguageProcessor()
        self.running = True

    def handle_command(self, command):
        command = self.language.process(command)

        if "exit" in command or "stop" in command:
            self.speech.speak("Shutting down Eyta AI. Stay safe.")
            self.running = False

        elif "emergency" in command or "help me" in command:
            response = self.emergency.trigger()
            self.speech.speak(response)

        elif "what do you see" in command or "scan" in command:
            result = self.vision.detect_objects()
            self.speech.speak(result)

        elif command.strip() != "":
            response = self.ai.get_response(command)
            self.speech.speak(response)

    def run(self):
        self.speech.speak("Eyta AI system is now active.")

        while self.running:
            command = self.voice.listen()
            if command:
                self.handle_command(command)

# ============================================
# ENTRY POINT
# ============================================

if name == "main":
    app = EytaAI()
    app.run()