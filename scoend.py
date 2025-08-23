import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.say("hey rifat i am you python friend")
engine.runAndWait()