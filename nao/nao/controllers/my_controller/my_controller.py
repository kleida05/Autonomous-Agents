import pyttsx3
import speech_recognition as sr
import pygame
from controller import Robot, Motion

# Initialize the robot
robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Initialize pygame mixer for music playback
pygame.mixer.init()

# Load motions
wave = Motion("../../motions/HandWave.motion")
dance = Motion("../../motions/TaiChi.motion")

# Load music
pygame.mixer.music.load("../../music/ABBA.mp3")

# Define the sad monologue and funny quote
monologue = """
I will deliver a sad monologue from the movie 'The Shawshank Redemption'.
Get busy living or get busy dying. That’s goddamn right. 
For the second time in my life, I’m guilty of committing a crime.
Parole violation. Course, I doubt they’re going to throw up any road blocks for that.
Not for an old crook like me.
I find I’m so excited I can barely sit still or hold a thought in my head. 
I think it’s the excitement only a free man can feel. 
A free man at the start of a long journey whose conclusion is uncertain. 
I hope I can make it across the border. 
I hope to see my friend and shake his hand. 
I hope the Pacific is as blue as it has been in my dreams. 
I hope
"""

funny = """
I will tell you a funny quote from the movie 'Home Alone'.
Keep the change, ya filthy animal.
ha ha ha!
"""

# Function to make the robot speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to execute voice commands
def execute_command(command):
    if "monologue" in command:
        speak(monologue)
    elif "funny" in command:
        speak(funny)
    elif "dance" in command:
        perform_dance()
    elif "exit" in command:
        speak("Goodbye!")
        exit()
    else:
        speak("Sorry, I didn't understand that command.")

# Function to perform a motion
def perform_motion(motion, prompt):
    speak(prompt)
    motion.play()
    while robot.step(timestep) != -1:
        if motion.isOver():
            break
    motion.stop()

# Function to perform a dance motion
def perform_dance():
    speak("Let's dance.")
    dance.play()
    pygame.mixer.music.play()
    while robot.step(timestep) != -1:
        if dance.isOver():
            break
    dance.stop()
    pygame.mixer.music.stop()

# Function to display the menu
def display_menu():
    print("Please choose an option:")
    print("1. Monologue")
    print("2. Funny")
    print("3. Dance")
    print("4. Exit")

# Create a recognizer object
recognizer = sr.Recognizer()

# Use the default microphone as the audio source
with sr.Microphone() as microphone:
    recognizer.adjust_for_ambient_noise(microphone)

    # Wave and greet at the beginning
    perform_motion(wave, "Hello, I am NAO actor robot.")

    while True:
        display_menu()
        speak("What do you want me to perform?")
        audio = recognizer.listen(microphone)

        try:
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            execute_command(command.lower())
        except sr.UnknownValueError:
            speak("Sorry, I could not understand your command.")
        except sr.RequestError as e:
            speak("Sorry, an error occurred. Please try again later.")
            print("Error:", e)
