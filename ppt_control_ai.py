
import cv2
import mediapipe as mp
import pyautogui
import speech_recognition as sr
import threading
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
recognizer = sr.Recognizer()

gesture_delay = 1
last_gesture_time = 0

def gesture_control():
    global last_gesture_time

    while True:
        success, frame = cap.read()
        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:

                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                lm = hand_landmarks.landmark

                thumb_tip = lm[4]
                thumb_ip = lm[3]

                index_tip = lm[8]
                index_pip = lm[6]

                middle_tip = lm[12]
                middle_pip = lm[10]

                current_time = time.time()

                # NEXT SLIDE
                if index_tip.y < index_pip.y and middle_tip.y > middle_pip.y:
                    if current_time - last_gesture_time > gesture_delay:
                        pyautogui.press("right")
                        print("Next Slide Gesture")
                        last_gesture_time = current_time

                # PREVIOUS SLIDE
                if thumb_tip.x < thumb_ip.x:
                    if current_time - last_gesture_time > gesture_delay:
                        pyautogui.press("left")
                        print("Previous Slide Gesture")
                        last_gesture_time = current_time

        cv2.imshow("AI PPT Control", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

def voice_control():
    while True:
        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)

            try:
                command = recognizer.recognize_google(audio)
                command = command.lower()

                print("Command:", command)

                if "next" in command:
                    pyautogui.press("right")

                elif "previous" in command:
                    pyautogui.press("left")

                elif "start" in command:
                    pyautogui.press("f5")

                elif "exit" in command:
                    pyautogui.press("esc")

            except:
                print("Voice not recognized")

def main():

    gesture_thread = threading.Thread(target=gesture_control)
    voice_thread = threading.Thread(target=voice_control)

    gesture_thread.start()
    voice_thread.start()

    gesture_thread.join()
    voice_thread.join()

if __name__ == "__main__":
    main()
