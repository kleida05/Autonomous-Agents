# NAO Actor: A Voice-Controlled Robot Audition

A project for the *Autonomous Agents* course, in which a simulated NAO humanoid robot plays the role of an actor at an audition. It listens for voice commands and responds in real time by speaking, moving and dancing to music.

**Project page:** https://www.intelligence.tuc.gr/~robots/ARCHIVE/2023w/projects/kgiaoupi/

## Concept

An acting audition usually asks for a monologue, a cold reading, scene work, movement or dance, and a vocal performance. This project adapts some of these to what a robot can do on its own.

| Voice command | What the robot does |
|---------------|---------------------|
| `monologue` | Presents a sad monologue |
| `funny` | Says a funny line |
| `dance` | Performs a dance while music plays |
| `exit` | Ends the program |

## How It Works

The robot is simulated in [Webots](https://cyberbotics.com/), using the `NaoRoom` world with an added NAO robot and a custom Python controller, `my_controller`.

1. The controller initializes the robot, text-to-speech and music playback, and loads the motion and music files.
2. It adjusts the microphone for ambient noise and the robot performs a greeting motion.
3. The main loop shows a menu and listens for a command.
4. The matching action is executed, or the user is told that the command was not recognized.

## Built With

* **Webots** for the robot simulation
* **Python** for the controller (tested with 3.12.3)
* **pyttsx3** for text-to-speech
* **pygame** for music playback
* **SpeechRecognition** for voice commands

## How to Run

### Install dependencies

Make sure Python and Webots are installed, then install the required libraries:

```bash
pip install pyttsx3 SpeechRecognition pygame PyAudio
```

### Run the program

1. Download the project files.
2. Open the `Nao_Room` world, which launches Webots.
3. Start the simulation.

### Interaction

The robot first greets you with a wave and a message, then listens through the microphone. Say one of the commands listed above and wait for its response.

Make sure your microphone is connected and working, speak clearly, and wait for the prompt before giving a command.

## Sample Console Output

```
Please choose an option:
1. Monologue
2. Funny
3. Dance
4. Exit
You said: monologue
```

## Future Work

* Expressing emotions through facial and vocal cues
* Performing scenes from films or plays together with other robots
* Sharing the stage with human actors, using face recognition and more advanced social intelligence
