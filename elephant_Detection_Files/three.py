import time
import cv2
import board
import busio
import RPi.GPIO as GPIO
from adafruit_ssd1306 import SSD1306_I2C
from PIL import Image, ImageDraw, ImageFont

# ------------------- GPIO Setup -------------------
PIR_SENSOR_PIN = 17
IR_SENSOR_PIN = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_SENSOR_PIN, GPIO.IN)
GPIO.setup(IR_SENSOR_PIN, GPIO.IN)

# ------------------- OLED Display Setup -------------------
i2c = busio.I2C(board.SCL, board.SDA)
oled = SSD1306_I2C(128, 64, i2c)

def display_message(message, duration=3):
    """Displays a message on the OLED screen for a given duration."""
    oled.fill(0)
    oled.show()
    
    image = Image.new("1", (oled.width, oled.height))
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 10)
    except IOError:
        font = ImageFont.load_default()
    
    draw.text((10, 20), message, font=font, fill=255)
    oled.image(image)
    oled.show()
    
    time.sleep(duration)
    clear_oled()  # Clear the screen after the message

def clear_oled():
    """Clears the OLED screen."""
    oled.fill(0)
    oled.show()

# ------------------- Object Detection Setup -------------------
classNames = []
with open("coco1.names", "rt") as f:
    classNames = f.read().rstrip("\n").split("\n")

configPath = "yolov4-obj.cfg"
weightsPath = "yolov4-obj_1000.weights"

net = cv2.dnn_DetectionModel(weightsPath, configPath)
net.setInputSize(320, 320)
net.setInputScale(1.0 / 127.5)
net.setInputMean((127.5, 127.5, 127.5))
net.setInputSwapRB(True)

# ------------------- Video Setup -------------------
VIDEO_DURATION = 10
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
FPS = 10
fourcc = cv2.VideoWriter_fourcc(*'mp4v')

def record_video():
    """Records a video when an object is detected."""
    video_filename = "animal_crossing.mp4"
    out = cv2.VideoWriter(video_filename, fourcc, FPS, (FRAME_WIDTH, FRAME_HEIGHT))

    print(f"Recording started: {video_filename}")
    display_message("Recording...", duration=VIDEO_DURATION)

    start_time = time.time()
    while time.time() - start_time < VIDEO_DURATION:
        ret, frame = cap.read()
        if ret:
            out.write(frame)
            cv2.imshow("Recording...", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    out.release()
    print("Recording saved.")
    display_message("Recording Saved!", duration=2)
    clear_oled()  # Clear OLED after recording

# ------------------- Object Detection Function -------------------
def detect_objects(img, threshold=0.45, nms=0.2):
    """Detects objects in the frame using MobileNet SSD."""
    classIds, confs, bbox = net.detect(img, confThreshold=threshold, nmsThreshold=nms)
    detected_objects = []

    if len(classIds) != 0:
        for classId, confidence, box in zip(classIds.flatten(), confs.flatten(), bbox):
            className = classNames[classId]
            detected_objects.append(className)

            cv2.rectangle(img, box, (0, 255, 0), 2)
            cv2.putText(img, className.upper(), (box[0] + 10, box[1] + 30),
                        cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(img, str(round(confidence * 100, 2)), (box[0] + 200, box[1] + 30),
                        cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 2)
    
    return img, detected_objects

# ------------------- Main Program -------------------
cap = cv2.VideoCapture(0, cv2.CAP_V4L2)

print("System Initialized: Waiting for Motion and Object Detection...")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            continue

        frame, detected_objects = detect_objects(frame)

        if GPIO.input(PIR_SENSOR_PIN) and GPIO.input(IR_SENSOR_PIN):
            if detected_objects:
                detected_text = f"Detected: {', '.join(detected_objects)}"
                print(detected_text)
                display_message(detected_text, duration=3)
                
                record_video()  # Start recording
                clear_oled()  # Clear the OLED screen after recording

        cv2.imshow("Object Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to exit
            break

        time.sleep(0.5)  # Reduce CPU usage

except KeyboardInterrupt:
    print("Exiting Program...")

finally:
    cap.release()
    cv2.destroyAllWindows()
    GPIO.cleanup()
