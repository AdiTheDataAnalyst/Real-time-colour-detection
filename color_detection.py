
import cv2
import numpy as np

# Define HSV colour ranges
color_ranges = {
    "Red": [
        ([0, 100, 100], [10, 255, 255]),
        ([160, 100, 100], [179, 255, 255])
    ],
    "Orange": [
        ([11, 100, 100], [24, 255, 255])
    ],
    "Yellow": [
        ([25, 100, 100], [35, 255, 255])
    ],
    "Green": [
        ([36, 70, 70], [85, 255, 255])
    ],
    "Blue": [
        ([86, 70, 50], [130, 255, 255])
    ],
    "Purple": [
        ([131, 50, 50], [159, 255, 255])
    ]
}

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Webcam not detected!")
    exit()

print("Colour Detection Started!")
print("Press 'q' to quit.")

while True:

    # Capture frame
    ret, frame = cap.read()

    if not ret:
        print("Error: Unable to read webcam frame.")
        break

    # Resize frame
    frame = cv2.resize(frame, (800, 600))

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Detect each colour
    for color_name, ranges in color_ranges.items():

        # Combine masks for this colour
        mask = np.zeros(hsv.shape[:2], dtype=np.uint8)

        for lower, upper in ranges:
            lower = np.array(lower, dtype=np.uint8)
            upper = np.array(upper, dtype=np.uint8)

            current_mask = cv2.inRange(hsv, lower, upper)
            mask = cv2.bitwise_or(mask, current_mask)

        # Remove small noise
        kernel = np.ones((5, 5), np.uint8)

        mask = cv2.morphologyEx(
            mask, cv2.MORPH_OPEN, kernel
        )

        mask = cv2.morphologyEx(
            mask, cv2.MORPH_CLOSE, kernel
        )

        # Find contours
        contours, _ = cv2.findContours(
            mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for contour in contours:

            area = cv2.contourArea(contour)

            # Ignore small objects
            if area > 1000:

                x, y, w, h = cv2.boundingRect(contour)

                # Draw bounding rectangle
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x + w, y + h),
                    (0, 255, 0),
                    2
                )

                # Display colour name
                cv2.putText(
                    frame,
                    color_name,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2
                )

    # Display output
    cv2.imshow("Real-Time Colour Detection", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release webcam
cap.release()
cv2.destroyAllWindows()

print("Colour Detection Stopped!")
