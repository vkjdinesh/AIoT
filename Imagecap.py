
from picamera2 import Picamera2
import time
import os
import datetime
import cv2

# ANPR imports
from PlateExtraction import extraction
from OpticalCharacterRecognition import ocr, check_if_string_in_file

# Folder to save captured images (existing folder)
SAVE_FOLDER = os.path.join(os.getcwd(), "CarPictures")
os.makedirs(SAVE_FOLDER, exist_ok=True)

# Initialize PiCamera2
picam2 = Picamera2()
picam2.configure(picam2.create_still_configuration())
picam2.start()
time.sleep(1)  # Camera warm-up

# Capture image with timestamp
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
IMAGE_PATH = os.path.join(SAVE_FOLDER, f"photo_{timestamp}.jpg")
picam2.capture_file(IMAGE_PATH)
picam2.stop()
print(f"Photo saved to {IMAGE_PATH}")

# Read captured image
image = cv2.imread(IMAGE_PATH)

# Extract license plate
plate = extraction(image)
if plate is None:
    print("No license plate detected.")
    exit()

# Show plate for verification
cv2.imshow("Detected Plate", plate)
cv2.waitKey(2000)
cv2.destroyAllWindows()

# OCR to read plate text
text = ocr(plate)
text = ''.join(e for e in text if e.isalnum())
print("Detected License Plate:", text)

# Check registration
if text != "" and check_if_string_in_file('./Database/Database.txt', text):
    print("Registered")
else:
    print("Not Registered")
