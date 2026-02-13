import cv2
import mediapipe as mp
import pygame


DISPLAY_HEIGHT = 800
SHOULDER_THRESHOLD = 0.04

pygame.mixer.init()
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.pause()

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

music_is_playing = False

with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)

        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image_rgb.flags.writeable = False
        results = pose.process(image_rgb)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS
            )

            landmarks = results.pose_landmarks.landmark

            left_shoulder_y = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y
            right_shoulder_y = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y

       
            shoulder_diff = abs(left_shoulder_y - right_shoulder_y)

            is_sitting_crooked = False

            if shoulder_diff > SHOULDER_THRESHOLD:
                is_sitting_crooked = True

            if is_sitting_crooked and not music_is_playing:
                pygame.mixer.music.unpause()
                music_is_playing = True
            elif not is_sitting_crooked and music_is_playing:
                pygame.mixer.music.pause()
                music_is_playing = False

        h, w, _ = frame.shape
        scale = DISPLAY_HEIGHT / h
        new_dim = (int(w * scale), DISPLAY_HEIGHT)

        display_image = cv2.resize(frame, new_dim, interpolation=cv2.INTER_AREA)

        cv2.imshow('POSTURE CONTROL', display_image)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
