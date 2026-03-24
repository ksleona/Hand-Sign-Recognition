import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "hand_landmarker.task")


class HandDetector:
    def __init__(self):
        base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.detector = vision.HandLandmarker.create_from_options(options)

    def find_hands(self, frame, draw=True):
        rgb = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        )
        self.result = self.detector.detect(rgb)

        if draw and self.result.hand_landmarks:
            h, w, _ = frame.shape
            for hand_landmarks in self.result.hand_landmarks:
                points = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks]

                connections = [
                    (0, 1), (1, 2), (2, 3), (3, 4),        # thumb
                    (0, 5), (5, 6), (6, 7), (7, 8),         # index
                    (0, 9), (9, 10), (10, 11), (11, 12),    # middle
                    (0, 13), (13, 14), (14, 15), (15, 16),  # ring
                    (0, 17), (17, 18), (18, 19), (19, 20),  # pinky
                    (5, 9), (9, 13), (13, 17)               # palm
                ]

                for start, end in connections:
                    cv2.line(frame, points[start], points[end], (0, 200, 0), 2)

                for point in points:
                    cv2.circle(frame, point, 5, (0, 0, 255), -1)

        return self.result

    def get_finger_states(self, hand_landmarks):

        tips = [4, 8, 12, 16, 20]
        pips = [3, 6, 10, 14, 18]
        fingers = []

        if hand_landmarks[tips[0]].x < hand_landmarks[pips[0]].x:
            fingers.append(1)
        else:
            fingers.append(0)

        for tip, pip in zip(tips[1:], pips[1:]):
            if hand_landmarks[tip].y < hand_landmarks[pip].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers