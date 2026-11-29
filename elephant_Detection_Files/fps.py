import cv2
import time

# ===== File paths =====
classFile = r'D:\Object_Detection_Files\coco1.names'
configPath = r'D:\Object_Detection_Files\yolov4-obj.cfg'
weightsPath = r'D:\Object_Detection_Files\yolov4-obj_1000.weights'

# ===== Load class names =====
with open(classFile, 'r') as f:
    classNames = f.read().rstrip('\n').split('\n')

# ===== Load YOLOv4 Model =====
net = cv2.dnn_DetectionModel(weightsPath, configPath)
net.setInputSize(320, 320)
net.setInputScale(1.0 / 127.5)
net.setInputMean((127.5, 127.5, 127.5))
net.setInputSwapRB(True)

# ===== Object Detection Function =====
def getObjects(img, thres, nms, draw=True, objects=[]):
    classIds, confs, bbox = net.detect(img, confThreshold=thres, nmsThreshold=nms)
    objectInfo = []

    if len(objects) == 0:
        objects = classNames

    if len(classIds) != 0:
        for classId, confidence, box in zip(classIds.flatten(), confs.flatten(), bbox):
            className = classNames[classId - 1]
            if className in objects:
                objectInfo.append([box, className])
                if draw:
                    cv2.rectangle(img, box, (0, 255, 0), 2)
                    cv2.putText(img, className.upper(),
                                (box[0] + 10, box[1] + 30),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 255, 0), 2)
                    cv2.putText(img, f'{confidence * 100:.2f}%',
                                (box[0] + 10, box[1] + 60),
                                cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 255, 0), 2)

    return img, objectInfo

# ===== Main Loop =====
if __name__ == "__main__":
    cap = cv2.VideoCapture(0)
    cap.set(3, 640)
    cap.set(4, 480)

    prev_time = 0

    while True:
        success, img = cap.read()
        if not success:
            print("Failed to capture frame from webcam.")
            break

        # FPS calculation
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0
        prev_time = curr_time

        result, objectInfo = getObjects(img, 0.45, 0.2)

        # Draw FPS
        cv2.putText(result, f'FPS: {int(fps)}',
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 2)

        cv2.imshow("Output", result)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
