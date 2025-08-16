import cv2

video_path = 'FootballAnalysisUsingYOLOO\\output_video_final.avi'

cap = cv2.VideoCapture(video_path)


if not cap.isOpened():
    print("Error opening video file")

while cap.isOpened():
    ret, frame = cap.read()
    if ret:
        cv2.imshow('Video Playback', frame)

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
    else:
        break

cap.release()
cv2.destroyAllWindows()
