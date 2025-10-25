from flask import Flask, request, Response, render_template
import numpy as np
from json import dumps
import base64
import csv
import threading
import modules.detector as detector
import modules.model as model

def create_app():
    app = Flask(__name__)

    # only for dataset creation
    file_lock = threading.Lock()

    @app.route("/")
    def home_page():
        return render_template("home.html")

    @app.route("/dataset")
    def dataset_page():
        return render_template("dataset.html")

    @app.route("/dataset/create_dataset", methods=["POST"])
    def create_dataset():
        if request.method == "POST" :
            # mediapipe frame creation
            frame = request.files.get("frame").read()
            label_and_handedness = np.array([request.form.get("label"), int(request.form.get("handedness") == "right")])
            
            landmarker_result, frame_data = detector.detect_hand_from_frame(frame)
            if len(landmarker_result.hand_world_landmarks) :
                landmarks = landmarker_result.hand_world_landmarks[0]

                # build dataset as np array
                coord_diffs = np.ravel([[landmarks[i].x, landmarks[i].y]
                                for i in range(0, len(landmarks), 4) if i != 0])
                
                data_point = np.hstack((label_and_handedness, np.round(coord_diffs, decimals=4)))
                with file_lock:
                    with open("volume/dataset.csv", 'a', newline='') as f:
                        writer = csv.writer(f)
                        writer.writerow(data_point)
        
        return Response(frame_data, "image/webp")

    @app.route("/request", methods=["POST"])
    def handle_request():
        if request.method == "POST" :            
            landmarker_result, frame_data = detector.detect_hand_from_frame(request.data)
            detected_gesture = "none"
            gesture_proba_values = []
            if len(landmarker_result.hand_world_landmarks) :
                landmarks = landmarker_result.hand_world_landmarks[0]
    
                new_point = np.ravel([[landmarks[i].x, landmarks[i].y]
                            for i in range(0, len(landmarks), 4) if i != 0])

                handedness_name = landmarker_result.handedness[0][0].category_name                
                handedness = int(handedness_name == "Right")
                
                new_point = np.hstack(([handedness], new_point))
                detected_gesture, gestures_proba = model.gesture_clf.predict(new_point.reshape(1, -1))

                if gestures_proba[detected_gesture] < 0.85 :
                    detected_gesture = "none"
                
                gesture_proba_values = list(gestures_proba.values())

            response_obj = {"frame": base64.b64encode(frame_data).decode("utf-8"), "gesture": detected_gesture, "probabs": gesture_proba_values}
                    
            return Response(dumps(response_obj), "application/json")
        
    return app
