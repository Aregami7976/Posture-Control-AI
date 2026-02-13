# Posture-Control-AI
Posture Controling programme with AI
PROJECT INSTRUCTIONS
A posture monitoring system using a camera and a neural network
Purpose of the project
This project is designed to monitor a person's posture while sitting at a computer.
The program monitors the position of the user's shoulders through a webcam and beeps if the person starts to sit crookedly.
How the program works
The work of the program consists of the following stages:
The camera captures the video stream in real time
The MediaPipe neural network determines the position of the human body
The left and right shoulder are analyzed from all points of the body.
If one shoulder is noticeably higher than the other, it is assumed that the user is sitting unevenly.
In case of violation of posture, the "punishment music" is turned on
As soon as the user straightens up, the music automatically turns off.
The technologies used
Python
It is used as the main programming language of the project.
OpenCV
Responsible for capturing images from the webcam and working with the video stream
MediaPipe
A neural network from Google used to detect a person's posture and determine the coordinates of key body points
Pygame
Used to play an audio file.
Installation and launch of the project
4.1 Installing Python
You must install Python version 3.8 or higher.
You can download it from the official website python.org
4.2 Installing Dependencies
After installing Python, run the command in the command prompt:
pip install opencv-python mediapipe pygame
4.3 Adding music
To the folder with the main file.You need to add any MP3 file.
The file should be called music.mp3
4.4 Launching the program
To run on the command line, run:
python main.py
Using the program
Run the program
Sit in front of the camera so that your shoulders are clearly visible
A window with the name POTUZHNO opens, where the image from the camera and the human skeleton are displayed
When the posture is level, the music does not play.
When you tilt to the side, the music turns on
After straightening, the music turns off automatically
To exit the program, press the Q key
Sensitivity adjustment
In the file main.py You can change the sensitivity of shoulder tilt detection.
To do this, use the parameter:
SHOULDER_THRESHOLD = 0.04
Parameter values:
0.02 — very high sensitivity, responds to the slightest tilt
0.04 is the standard value (recommended)
0.08 — low sensitivity, responds only to strong tilt
Project structure
The project folder contains the following files:
main.py — the main file with
the music.mp3 program code is the "punishment" audio file
README.md — project documentation
The internal structure of the program
8.1 Pose detection
MediaPipe identifies 33 key points of the human body.
Only two points are used in this project: the left and right shoulder.
8.2 Definition of incorrect posture
The height difference between the shoulders is calculated.
If the difference exceeds the set threshold, the posture is considered incorrect.
8.3 Music playback control
If your posture is incorrect, the music turns on.
With proper posture, the music is paused.
Possible project improvements
Adding time statistics with correct and incorrect posture
Setting the parameters via the graphical interface
Sending notifications to Telegram
Using different sounds for different tilt levels
Head and neck position detection
System requirements
Python version 3.8 or higher
The presence of a webcam
Operating system Windows, macOS or Linux
The author of the project
The project was created with care for the health of the back and proper posture.
License
Free use and modification of the project is allowed.
The main condition is to keep your back straight.
