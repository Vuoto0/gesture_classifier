from flask import Flask, request, Response, render_template
import numpy as np
import cv2 as cv
import mediapipe as mp
from mediapipe import solutions
from mediapipe.framework.formats import landmark_pb2
import model
from json import dumps
import base64

model_path = "hand_landmarker.task"

landmarker = None
gesture_clf = None

# mediapipe setup
base_options = mp.tasks.BaseOptions
hand_landmarker = mp.tasks.vision.HandLandmarker
hand_landmarker_options = mp.tasks.vision.HandLandmarkerOptions
vision_running_mode = mp.tasks.vision.RunningMode

options = hand_landmarker_options(
    base_options=base_options(model_asset_path=model_path),
    running_mode=vision_running_mode.IMAGE)

# create landmarker
landmarker = hand_landmarker.create_from_options(options)

gesture_clf = model.GestureClassifier("gesture_classifier.pkl")

def create_app():
    app = Flask(__name__)

    def draw_landmarks_on_image(rgb_image, detection_result):
        hand_landmarks_list = detection_result.hand_landmarks
        annotated_image = np.copy(rgb_image)

        # Loop through the detected hands to visualize.
        for idx in range(len(hand_landmarks_list)):
            hand_landmarks = hand_landmarks_list[idx]

            # Draw the hand landmarks.
            hand_landmarks_proto = landmark_pb2.NormalizedLandmarkList()
            hand_landmarks_proto.landmark.extend([
            landmark_pb2.NormalizedLandmark(x=landmark.x, y=landmark.y, z=landmark.z) for landmark in hand_landmarks
            ])
            solutions.drawing_utils.draw_landmarks(
                annotated_image,
                hand_landmarks_proto,
                solutions.hands.HAND_CONNECTIONS,
                solutions.drawing_styles.get_default_hand_landmarks_style(),
                solutions.drawing_styles.get_default_hand_connections_style())

        return annotated_image


    @app.route("/")
    def home_page():
        return render_template("index.html")

    @app.route("/request", methods=["POST"])
    def handle_request():
        if request.method == "POST" :
            global landmarker, gesture_clf
            
            # mediapipe frame creation
            np_frame = np.frombuffer(request.data, np.uint8)
            rgb_frame = cv.cvtColor(cv.imdecode(np_frame, cv.IMREAD_COLOR), cv.COLOR_BGR2RGB)
            mp_frame = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
            
            # detect hands and apply landmarks
            landmarker_result = landmarker.detect(mp_frame)

            annotated_image = cv.cvtColor(draw_landmarks_on_image(rgb_frame, landmarker_result), cv.COLOR_RGB2BGR)
            frame_data = cv.imencode(".webp", annotated_image)[1].tobytes()
            detected_gesture = "none"
            gestures_proba = []
            if len(landmarker_result.hand_world_landmarks) :
                landmarks = landmarker_result.hand_world_landmarks[0]

                new_point = np.ravel([[landmarks[i].x, landmarks[i].y]
                                        for i in range(0, len(landmarks), 4) if i != 0])

                detected_gesture_num, gestures_proba = gesture_clf.predict(new_point.reshape(1, -1))
                gestures_proba = np.ravel(gestures_proba).tolist()
                
                if gestures_proba[int(detected_gesture_num)] > 0.85 :
                    detected_gesture = gesture_clf.LABELS[int(detected_gesture_num)]

            response_obj = {"frame": base64.b64encode(frame_data).decode("utf-8"), "gesture": detected_gesture, "probabs": gestures_proba}
                    
            return Response(dumps(response_obj), "application/json")
        
    return app
