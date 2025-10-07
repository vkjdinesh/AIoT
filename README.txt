README — Quick Setup Guide (Raspberry Pi 3 & License Plate Detection Project)

 -Install essential system packages with apt (fast and prebuilt): OpenCV, Tesseract, and supporting libraries.
 -Create a Python virtual environment (venv) that can access system packages.
 -Install lightweight Python dependencies with pip inside the venv (from requirements.txt).
 -Clone the project, then run image capture, plate extraction, and OCR scripts. (Optional)

Note: Do not use pip install opencv-python or tesseract on a Raspberry Pi 3 — it will try to build from source and take hours.
Instead, always use apt for these system-level packages.

Step 1: Update Your System
sudo apt update && sudo apt upgrade -y

Step 2: Install System Packages
sudo apt install -y \
  python3 python3-venv python3-pip \
  python3-opencv \
  tesseract-ocr libtesseract-dev \
  python3-matplotlib

Step 3: Create and Activate a Virtual Environment

(Here the environment name is Plate_Detection)

python3 -m venv ~/Plate_Detection --system-site-packages
source ~/Plate_Detection/bin/activate

Step 4: Clone the GitHub Repository (Optional)


Step 5: Verify the Folder Structure
Plate_Detection/
│── CarPictures/                   # Stores input images
│── Database/Database.txt          # List of registered license plates
│── PlateExtraction.py             # Extracts number plate from image
│── OpticalCharacterRecognition.py # OCR logic using Tesseract
│── ImageCapture.py                # Capture image and test recognition
│── requirements.txt               # Python dependencies
│── README                         # Project documentation

Step 6: Upgrade pip and Install Python Packages
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt


If you encounter dependency errors (e.g., Send2Trash), try:

pip install --break-system-packages -r requirements.txt
# OR remove the problematic package
sudo apt remove python3-send2trash
sudo pip uninstall Send2Trash

Step 7: Verify Installation
python3 -c "import cv2; print('OpenCV version:', cv2.__version__)"
python3 -c "import pytesseract; print('Tesseract version:', pytesseract.get_tesseract_version())"

Step 8: Check Camera Connection
ls /dev/video*


If your camera is listed (e.g., /dev/video0), it’s ready.

Step 9: Run the Application
python3 ImageCapture.py

Note:
Place the camera in a steady position, capture the vehicle’s license plate, 
and the system will automatically extract the plate number and verify whether it’s registered in the database.