import cv2
import mediapipe as mp
import pyautogui
import speech_recognition as sr
import threading
import time
import re


# ============================================================
# MEDIAPIPE HAND SETUP
# ============================================================

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils


# ============================================================
# CAMERA AND SPEECH SETUP
# ============================================================

cap = cv2.VideoCapture(0)

recognizer = sr.Recognizer()


# ============================================================
# MICROPHONE DETECTION
# ============================================================

MICROPHONE_INDEX = None

try:
    microphone_names = sr.Microphone.list_microphone_names()

    for index, name in enumerate(microphone_names):

        lowered = name.lower()

        if (
            "microphone" in lowered
            and "mapper" not in lowered
            and "output" not in lowered
        ):
            MICROPHONE_INDEX = index
            break

except Exception as exc:
    print("Could not list microphones:", exc)


if MICROPHONE_INDEX is not None:

    print(
        f"Using microphone device index: "
        f"{MICROPHONE_INDEX}"
    )

else:

    print(
        "No dedicated microphone found. "
        "Trying default microphone."
    )


# ============================================================
# GLOBAL SETTINGS
# ============================================================

gesture_delay = 1

last_gesture_time = 0


# ============================================================
# NUMBER WORDS
# ============================================================

NUMBER_WORDS = {

    "zero": 0,
    "oh": 0,

    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,

    "eleven": 11,
    "twelve": 12,
    "thirteen": 13,
    "fourteen": 14,
    "fifteen": 15,

    "sixteen": 16,
    "seventeen": 17,
    "eighteen": 18,
    "nineteen": 19,
    "twenty": 20
}


# ============================================================
# GO TO SLIDE
# ============================================================

def go_to_slide(slide_number):

    if slide_number < 1:

        print("Slide number must be 1 or greater.")

        return


    if slide_number > 50:

        print(
            "This presentation supports "
            "slides up to 50."
        )

        return


    try:

        # PowerPoint shortcut:
        # Ctrl + G opens slide navigation

        pyautogui.hotkey("ctrl", "g")

        time.sleep(0.5)

        pyautogui.write(
            str(slide_number),
            interval=0.05
        )

        time.sleep(0.3)

        pyautogui.press("enter")

        print(
            f"Opened slide {slide_number}"
        )

    except Exception as exc:

        print(
            "Could not navigate to slide:",
            exc
        )


# ============================================================
# EXTRACT SLIDE NUMBER FROM VOICE COMMAND
# ============================================================

def extract_slide_number(command):

    command = command.lower().strip()


    # --------------------------------------------------------
    # Examples:
    #
    # slide 5
    # slide number 5
    # page 5
    # page number 5
    # open slide 5
    # open slide number 5
    # go to slide 5
    # go to slide number 5
    # --------------------------------------------------------

    slide_match = re.search(
        r"(?:slide|page)\s*(?:number\s*)?(\d+)",
        command
    )

    if slide_match:

        return int(
            slide_match.group(1)
        )


    # --------------------------------------------------------
    # Number words
    #
    # slide five
    # slide number five
    # open slide five
    # go to slide five
    # --------------------------------------------------------

    words = re.findall(
        r"[a-z]+",
        command
    )


    for i, word in enumerate(words):

        if word in ("slide", "page"):

            next_words = words[
                i + 1:i + 5
            ]

            for next_word in next_words:

                if next_word == "number":

                    continue

                if next_word in NUMBER_WORDS:

                    return NUMBER_WORDS[
                        next_word
                    ]


    # --------------------------------------------------------
    # If command is only a number
    #
    # Example:
    # 5
    # --------------------------------------------------------

    if command.isdigit():

        return int(command)


    return None


# ============================================================
# GESTURE CONTROL
# ============================================================

def gesture_control():

    global last_gesture_time


    while True:

        success, frame = cap.read()


        if not success or frame is None:

            time.sleep(0.1)

            continue


        # Mirror camera

        frame = cv2.flip(
            frame,
            1
        )


        # Convert BGR -> RGB

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        # Process hand

        results = hands.process(
            rgb
        )


        if results.multi_hand_landmarks:

            for hand_landmarks in results.multi_hand_landmarks:

                # Draw hand landmarks

                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )


                lm = hand_landmarks.landmark


                # ------------------------------------------------
                # Finger landmarks
                # ------------------------------------------------

                thumb_tip = lm[4]
                thumb_ip = lm[3]

                index_tip = lm[8]
                index_pip = lm[6]

                middle_tip = lm[12]
                middle_pip = lm[10]

                ring_tip = lm[16]
                ring_pip = lm[14]

                pinky_tip = lm[20]
                pinky_pip = lm[18]


                current_time = time.time()


                # =================================================
                # START PRESENTATION
                # Open hand
                # =================================================

                if (

                    thumb_tip.y < thumb_ip.y

                    and index_tip.y < index_pip.y

                    and middle_tip.y < middle_pip.y

                    and ring_tip.y < ring_pip.y

                    and pinky_tip.y < pinky_pip.y

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.press(
                            "f5"
                        )

                        print(
                            "Gesture: "
                            "Start Presentation"
                        )

                        last_gesture_time = (
                            current_time
                        )


                # =================================================
                # EXIT PRESENTATION
                # =================================================

                elif (

                    thumb_tip.y < thumb_ip.y

                    and index_tip.y > index_pip.y

                    and middle_tip.y > middle_pip.y

                    and ring_tip.y > ring_pip.y

                    and pinky_tip.y > pinky_pip.y

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.press(
                            "esc"
                        )

                        print(
                            "Gesture: "
                            "Exit Presentation"
                        )

                        last_gesture_time = (
                            current_time
                        )


                # =================================================
                # NEXT SLIDE
                # =================================================

                elif (

                    index_tip.y < index_pip.y

                    and middle_tip.y > middle_pip.y

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.press(
                            "right"
                        )

                        print(
                            "Gesture: "
                            "Next Slide"
                        )

                        last_gesture_time = (
                            current_time
                        )


                # =================================================
                # PREVIOUS SLIDE
                # =================================================

                elif (

                    thumb_tip.x < thumb_ip.x

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.press(
                            "left"
                        )

                        print(
                            "Gesture: "
                            "Previous Slide"
                        )

                        last_gesture_time = (
                            current_time
                        )


                # =================================================
                # BLACK SCREEN
                # =================================================

                elif (

                    index_tip.y < index_pip.y

                    and middle_tip.y < middle_pip.y

                    and ring_tip.y > ring_pip.y

                    and pinky_tip.y > pinky_pip.y

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.press(
                            "b"
                        )

                        print(
                            "Gesture: "
                            "Black Screen"
                        )

                        last_gesture_time = (
                            current_time
                        )


                # =================================================
                # ZOOM OUT
                # =================================================

                elif (

                    thumb_tip.y < thumb_ip.y

                    and index_tip.y < index_pip.y

                    and middle_tip.y < middle_pip.y

                ):

                    if (
                        current_time
                        - last_gesture_time
                        > gesture_delay
                    ):

                        pyautogui.hotkey(
                            "ctrl",
                            "-"
                        )

                        print(
                            "Gesture: "
                            "Zoom Out"
                        )

                        last_gesture_time = (
                            current_time
                        )


        # ========================================================
        # DISPLAY CAMERA
        # ========================================================

        cv2.imshow(
            "AI PPT Control",
            frame
        )


        # ESC closes camera window

        if cv2.waitKey(1) & 0xFF == 27:

            break


    cap.release()

    cv2.destroyAllWindows()


# ============================================================
# MICROPHONE AVAILABLE
# ============================================================

def microphone_available():

    try:

        if MICROPHONE_INDEX is not None:

            source = sr.Microphone(
                device_index=MICROPHONE_INDEX
            )

        else:

            source = sr.Microphone()


        with source:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.1
            )


        print(
            "Voice input is available."
        )

        return True


    except Exception as exc:

        print(
            "Voice input unavailable:",
            exc
        )

        return False


# ============================================================
# VOICE COMMAND PROCESSING
# ============================================================

def process_voice_command(command):

    command = command.lower().strip()


    print(
        "Recognized command:",
        command
    )


    # ========================================================
    # DIRECT SLIDE NUMBER
    # ========================================================

    slide_number = extract_slide_number(
        command
    )


    if slide_number is not None:

        go_to_slide(
            slide_number
        )

        return


    # ========================================================
    # START / OPEN SLIDESHOW
    # ========================================================

    if (

        "start slideshow" in command

        or "open slideshow" in command

        or "show slideshow" in command

        or "start presentation" in command

        or "open presentation" in command

        or "begin presentation" in command

        or command == "start"

        or command == "begin"

        or "play slideshow" in command

    ):

        pyautogui.press(
            "f5"
        )

        print(
            "Voice: "
            "Started Presentation"
        )

        return


    # ========================================================
    # EXIT / STOP SLIDESHOW
    # ========================================================

    if (

        "exit slideshow" in command

        or "stop slideshow" in command

        or "close slideshow" in command

        or "off slideshow" in command

        or "exit presentation" in command

        or "stop presentation" in command

        or "close presentation" in command

        or command == "exit"

        or command == "stop"

        or command == "close"

        or command == "off"

    ):

        pyautogui.press(
            "esc"
        )

        print(
            "Voice: "
            "Exited Presentation"
        )

        return


    # ========================================================
    # NEXT SLIDE
    # ========================================================

    if (

        "next slide" in command

        or "next" in command

        or "forward" in command

        or "go forward" in command

    ):

        pyautogui.press(
            "right"
        )

        print(
            "Voice: "
            "Next Slide"
        )

        return


    # ========================================================
    # PREVIOUS SLIDE
    # ========================================================

    if (

        "previous slide" in command

        or "previous" in command

        or "go back" in command

        or "back" in command

        or "last slide" in command

    ):

        pyautogui.press(
            "left"
        )

        print(
            "Voice: "
            "Previous Slide"
        )

        return


    # ========================================================
    # FIRST SLIDE
    # ========================================================

    if (

        "first slide" in command

        or command == "first"

        or "go to first" in command

        or "home" in command

    ):

        pyautogui.press(
            "home"
        )

        print(
            "Voice: "
            "First Slide"
        )

        return


    # ========================================================
    # LAST SLIDE
    # ========================================================

    if (

        "last slide" in command

        or command == "last"

        or "go to last" in command

        or "end" in command

    ):

        pyautogui.press(
            "end"
        )

        print(
            "Voice: "
            "Last Slide"
        )

        return


    # ========================================================
    # BLACK SCREEN
    # ========================================================

    if (

        "black screen" in command

        or command == "black"

        or "black" in command

    ):

        pyautogui.press(
            "b"
        )

        print(
            "Voice: "
            "Black Screen"
        )

        return


    # ========================================================
    # WHITE SCREEN
    # ========================================================

    if (

        "white screen" in command

        or command == "white"

        or "white" in command

    ):

        pyautogui.press(
            "w"
        )

        print(
            "Voice: "
            "White Screen"
        )

        return


    # ========================================================
    # PAUSE
    # ========================================================

    if (

        "pause" in command

        or "hold" in command

    ):

        pyautogui.press(
            "p"
        )

        print(
            "Voice: "
            "Pause"
        )

        return


    # ========================================================
    # RESUME
    # ========================================================

    if (

        "resume" in command

        or "continue" in command

    ):

        pyautogui.press(
            "p"
        )

        print(
            "Voice: "
            "Resume"
        )

        return


    # ========================================================
    # ZOOM IN
    # ========================================================

    if (

        "zoom in" in command

        or "zoom up" in command

        or "make larger" in command

        or "larger" in command

    ):

        pyautogui.hotkey(
            "ctrl",
            "+"
        )

        print(
            "Voice: "
            "Zoom In"
        )

        return


    # ========================================================
    # ZOOM OUT
    # ========================================================

    if (

        "zoom out" in command

        or "zoom down" in command

        or "make smaller" in command

        or "smaller" in command

    ):

        pyautogui.hotkey(
            "ctrl",
            "-"
        )

        print(
            "Voice: "
            "Zoom Out"
        )

        return


    # ========================================================
    # UNKNOWN COMMAND
    # ========================================================

    print(
        "Command not recognized."
    )


# ============================================================
# VOICE CONTROL
# ============================================================

def voice_control():

    while True:

        try:

            if MICROPHONE_INDEX is not None:

                source = sr.Microphone(
                    device_index=MICROPHONE_INDEX
                )

            else:

                source = sr.Microphone()


            with source as mic:

                print(
                    "\nListening..."
                )


                recognizer.adjust_for_ambient_noise(
                    mic,
                    duration=0.3
                )


                try:

                    audio = recognizer.listen(
                        mic,
                        timeout=10,
                        phrase_time_limit=6
                    )


                except sr.WaitTimeoutError:

                    print(
                        "No speech detected."
                    )

                    continue


            # ====================================================
            # GOOGLE SPEECH RECOGNITION
            # ====================================================

            try:

                command = recognizer.recognize_google(
                    audio
                )

                process_voice_command(
                    command
                )


            except sr.UnknownValueError:

                print(
                    "Sorry, voice was not understood."
                )


            except sr.RequestError as exc:

                print(
                    "Speech recognition service error:",
                    exc
                )

                time.sleep(2)


            except Exception as exc:

                print(
                    "Voice command error:",
                    exc
                )


        except OSError as exc:

            print(
                "Microphone error:",
                exc
            )

            time.sleep(2)


        except AttributeError as exc:

            print(
                "Microphone initialization error:",
                exc
            )

            time.sleep(2)


        except Exception as exc:

            print(
                "Voice control error:",
                exc
            )

            time.sleep(2)


# ============================================================
# TEXT CONTROL
# ============================================================

def text_control():

    while True:

        try:

            command = input(
                "\nType command: "
            ).strip().lower()


            if not command:

                continue


            process_voice_command(
                command
            )


        except Exception as exc:

            print(
                "Text command error:",
                exc
            )


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 60)

    print(
        "AI SMART PRESENTATION CONTROL SYSTEM"
    )

    print("=" * 60)

    print(
        "\nControls available:"
    )

    print(
        "1. Hand Gestures"
    )

    print(
        "2. Voice Commands"
    )

    print(
        "3. Text Commands"
    )

    print("=" * 60)


    # ========================================================
    # START GESTURE THREAD
    # ========================================================

    gesture_thread = threading.Thread(
        target=gesture_control,
        daemon=True
    )


    gesture_thread.start()


    # ========================================================
    # START VOICE THREAD
    # ========================================================

    if microphone_available():

        voice_thread = threading.Thread(
            target=voice_control,
            daemon=True
        )

        voice_thread.start()

        print(
            "Voice control started."
        )

    else:

        print(
            "Microphone unavailable."
        )

        print(
            "Gesture control will continue."
        )


    # ========================================================
    # TEXT CONTROL
    # ========================================================

    try:

        text_control()

    except KeyboardInterrupt:

        print(
            "\nProgram stopped."
        )


    finally:

        cap.release()

        cv2.destroyAllWindows()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    main()
