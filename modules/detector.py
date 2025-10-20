import numpy as np
import cv2 as cv
import mediapipe as mp
from mediapipe import solutions
from mediapipe.framework.formats import landmark_pb2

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

def draw_landmarks_on_image(rgb_image, detection_result):
        hand_landmarks_list = detection_result.hand_landmarks
        annotated_image = np.copy(rgb_image)

        # loop through the detected hands to visualize.
        for idx in range(len(hand_landmarks_list)):
            hand_landmarks = hand_landmarks_list[idx]

            # draw the hand landmarks.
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

def detect_hand_from_frame(frame):
    global landmarker
    np_frame = np.frombuffer(frame, np.uint8)
    rgb_frame = cv.cvtColor(cv.imdecode(np_frame, cv.IMREAD_COLOR), cv.COLOR_BGR2RGB)
    mp_frame = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    
    # detect hands and store landmarks on variable
    landmarker_result = landmarker.detect(mp_frame)
    annotated_image = cv.cvtColor(draw_landmarks_on_image(rgb_frame, landmarker_result), cv.COLOR_RGB2BGR)
    frame_data = cv.imencode(".webp", annotated_image)[1].tobytes()
    
    return landmarker_result, frame_data