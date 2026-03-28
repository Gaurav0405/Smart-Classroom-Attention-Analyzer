import cv2
import dlib
import numpy as np
from utils import eye_aspect_ratio

class AttentionDetector:
    def __init__(self):
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor("models/shape_predictor_68_face_landmarks.dat")

        self.EYE_THRESH = 0.25
        self.SLEEP_FRAMES = 20
        self.counter = 0

    def get_head_direction(self, shape):
        nose = shape.part(30).x
        left_face = shape.part(0).x
        right_face = shape.part(16).x

        center = (left_face + right_face) / 2

        if nose < center - 15:
            return "Looking Left"
        elif nose > center + 15:
            return "Looking Right"
        else:
            return "Forward"

    def detect(self, gray):
        faces = self.detector(gray)

        if len(faces) == 0:
            return "No Face Detected"

        status = "Attentive"

        for face in faces:
            shape = self.predictor(gray, face)

            coords = [(shape.part(i).x, shape.part(i).y) for i in range(68)]

            left_eye = np.array(coords[36:42])
            right_eye = np.array(coords[42:48])

            ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2.0

            head_dir = self.get_head_direction(shape)

            if ear < self.EYE_THRESH:
                self.counter += 1
                if self.counter >= self.SLEEP_FRAMES:
                    status = "Sleeping"
            else:
                self.counter = 0
                if head_dir != "Forward":
                    status = "Distracted"
                else:
                    status = "Attentive"

            break   # 👈 ADD THIS

        return status