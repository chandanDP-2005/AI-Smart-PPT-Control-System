# AI Smart Presentation Control System

An AI-based presentation control system that allows users to control PowerPoint presentations using **hand gestures, voice commands, and text commands** without continuously using a keyboard or mouse.

The system uses **MediaPipe and OpenCV** for hand gesture detection, **SpeechRecognition** for voice commands, and **PyAutoGUI** to perform PowerPoint actions.

## 🚀 Features

### 🖐️ Hand Gesture Control

* Start the presentation using a hand gesture
* Move to the next slide
* Move to the previous slide
* Exit the presentation
* Activate black screen
* Zoom out using a gesture
* Real-time hand landmark detection

### 🎤 Voice Control

The system supports commands such as:

| Voice Command           | Action                  |
| ----------------------- | ----------------------- |
| `Open slideshow`        | Start presentation      |
| `Start presentation`    | Start presentation      |
| `Stop slideshow`        | Exit presentation       |
| `Exit presentation`     | Exit presentation       |
| `Next slide`            | Move to next slide      |
| `Previous slide`        | Move to previous slide  |
| `Open slide number 5`   | Go directly to slide 5  |
| `Go to slide number 10` | Go directly to slide 10 |
| `Slide five`            | Go to slide 5           |
| `First slide`           | Go to first slide       |
| `Last slide`            | Go to last slide        |
| `Black screen`          | Enable black screen     |
| `White screen`          | Enable white screen     |
| `Pause`                 | Pause presentation      |
| `Resume`                | Resume presentation     |
| `Zoom in`               | Zoom in                 |
| `Zoom out`              | Zoom out                |

### ⌨️ Text Control

Commands can also be entered through the terminal.

Example:

```text
next
previous
start
exit
open slide number 5
go to slide 10
black
white
zoom in
zoom out
```

### 🔢 Direct Slide Navigation

The system can identify slide numbers from commands such as:

```text
slide 5
slide number 5
open slide 5
open slide number 5
go to slide 5
go to slide number 5
slide five
```

The current implementation supports direct navigation up to **slide 50**.

## 🛠️ Technologies Used

* **Python**
* **OpenCV** – Webcam and image processing
* **MediaPipe** – Hand landmark detection
* **SpeechRecognition** – Voice command recognition
* **PyAudio** – Microphone input
* **PyAutoGUI** – PowerPoint keyboard automation
* **Threading** – Simultaneous gesture and voice processing
* **Regular Expressions** – Command and slide-number extraction

## 📁 Project Structure

```text
AI-Smart-Presentation-Control/
│
├── ppt_control_ai.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
```

## 💻 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Smart-Presentation-Control.git
```

### 2. Open the project

```bash
cd AI-Smart-Presentation-Control
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the packages manually:

```bash
pip install opencv-python mediapipe pyautogui SpeechRecognition PyAudio
```

## ▶️ How to Run

Run the following command from the project directory:

```bash
python ppt_control_ai.py
```

The system will initialize the webcam and microphone and start the presentation control interface.

A camera window named:

```text
AI PPT Control
```

will display the detected hand landmarks.

## 🎯 How It Works

The system follows this basic workflow:

```text
             ┌───────────────────┐
             │      User         │
             └─────────┬─────────┘
                       │
              ┌────────┴────────┐
              │                 │
              ▼                 ▼
       Hand Gestures       Voice Commands
              │                 │
              ▼                 ▼
          MediaPipe       SpeechRecognition
              │                 │
              └────────┬────────┘
                       │
                       ▼
              Command Processing
                       │
                       ▼
                   PyAutoGUI
                       │
                       ▼
              PowerPoint Control
```

### Hand Gesture Processing

The webcam captures live video using OpenCV. MediaPipe detects hand landmarks and the program checks the positions of the fingers to identify predefined gestures.

### Voice Processing

The microphone captures the user's speech. SpeechRecognition converts the speech into text, after which the command-processing module identifies the requested action.

### PowerPoint Control

PyAutoGUI sends keyboard shortcuts such as:

```text
F5       → Start presentation
ESC      → Exit presentation
RIGHT    → Next slide
LEFT     → Previous slide
HOME     → First slide
END      → Last slide
B        → Black screen
W        → White screen
P        → Pause/Resume
CTRL + + → Zoom in
CTRL + - → Zoom out
```

## 🔧 System Requirements

* Windows computer
* Python 3.x
* Working webcam
* Working microphone for voice control
* Microsoft PowerPoint
* Internet connection for Google-based speech recognition

## ⚠️ Limitations

* Voice recognition depends on the SpeechRecognition service.
* Gesture recognition depends on camera position, lighting, and hand visibility.
* The system currently uses rule-based finger-position detection for gestures.
* Direct slide navigation is limited to slides 1–50 in the current implementation.
* PowerPoint must be available for the keyboard automation commands to control the presentation.

## 🔮 Future Enhancements

Possible improvements include:

* AI-based gesture classification
* More presentation gestures
* Gesture-based zoom in
* Previous/next animation control
* Offline speech recognition
* Support for Google Slides and other presentation software
* Custom gesture training
* Improved noise filtering
* Better detection under different lighting conditions
* Presentation analytics and presenter interaction tracking

## 👨‍💻 Project

**Project:** AI Smart Presentation Control System
**Domain:** Artificial Intelligence / Computer Vision / Human-Computer Interaction
**Language:** Python

## 📜 License

This project is developed for educational and academic purposes.
