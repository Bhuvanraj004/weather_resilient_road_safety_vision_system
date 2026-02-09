from ultralytics import YOLO
import cv2

# Load your trained pothole model
model = YOLO("best.pt")

# Give image path here
image_path = "input.jpeg"

# Run detection
results = model(image_path, conf=0.4)

# Get image with bounding boxes
annotated_img = results[0].plot()

# Show result
cv2.imshow("Pothole Detection", annotated_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save output image
cv2.imwrite("output.jpeg", annotated_img)

print("Detection done ✅ Output saved as output.jpeg")
    