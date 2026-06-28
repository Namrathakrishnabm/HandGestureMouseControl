# Hand Gesture Mouse Control

A Python-based computer vision project that allows users to control the mouse cursor using hand gestures captured through a webcam.

## Features

* Real-time hand detection using MediaPipe
* Hand landmark tracking
* Index finger tracking
* Mouse cursor control using finger movement
* Basic gesture-based click detection
* OpenCV-based visualization

## Technologies Used

* Python
* OpenCV
* MediaPipe
* PyAutoGUI

## How It Works

The application detects a user's hand through a webcam and tracks hand landmarks in real time. The position of the index finger is mapped to the screen coordinates, allowing the user to move the mouse cursor without touching a physical mouse. A basic click gesture is implemented using the distance between the thumb and index finger.

## Future Improvements

* More accurate click detection
* Right-click gesture support
* Scroll gesture support
* Gesture smoothing and filtering
* Multi-hand support

## Run the Project

```bash
pip install -r requirements.txt
python main.py
```
