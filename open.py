import cv2

video = cv2.VideoCapture(0)  # 0 for webcam, or path to a video file

while True:
    ret, frame = video.read()
    if not ret:
        break

    cv2.imshow("Video", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
