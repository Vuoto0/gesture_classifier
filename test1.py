import cv2 as cv

capture = cv.VideoCapture(0)
print(capture.isOpened())