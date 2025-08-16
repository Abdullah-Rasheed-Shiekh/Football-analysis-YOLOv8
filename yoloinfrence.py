from ultralytics import YOLO
model = YOLO('FootballAnalysisUsingYOLOO\\models\\best.pt')
result=model.predict("FootballAnalysisUsingYOLOO\\dataset_video\\08fd33_4.mp4",save=True)
print(result[0])
print("--------------------------------------------------")
for r in result[0].boxes:
  print(r)