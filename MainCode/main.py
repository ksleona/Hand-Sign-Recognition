import cv2
import os
from detector import HandDetector
from gestures import identify_gesture

IMAGES_DIR = os.path.join(os.path.dirname(__file__), "images")
IMAGE_SIZE = (500, 500)


def load_gesture_images():
    cache = {}
    if not os.path.exists(IMAGES_DIR):
        print(f"Warning: images folder not found at {IMAGES_DIR}")
        return cache

    for filename in os.listdir(IMAGES_DIR):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            path = os.path.join(IMAGES_DIR, filename)
            img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
            if img is not None:
                img = cv2.resize(img, IMAGE_SIZE)
                cache[filename] = img
                print(f"Loaded image: {filename}")

    return cache


def overlay_image(frame, img, x, y):
    h, w = img.shape[:2]

    if y + h > frame.shape[0] or x + w > frame.shape[1] or x < 0 or y < 0:
        return frame

    if img.shape[2] == 4:
        alpha = img[:, :, 3:] / 255.0
        rgb = img[:, :, :3]
        region = frame[y:y + h, x:x + w]
        frame[y:y + h, x:x + w] = (alpha * rgb + (1 - alpha) * region).astype("uint8")
    else:
        frame[y:y + h, x:x + w] = img

    return frame


def main():
    cap = cv2.VideoCapture(1)
    detector = HandDetector()
    gesture_images = load_gesture_images()

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Running... Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to read frame.")
            break

        result = detector.find_hands(frame, draw=True)

        gesture_name = "No Hand"
        gesture_img = None

        if result.hand_landmarks:
            hand_landmarks = result.hand_landmarks[0]
            finger_states = detector.get_finger_states(hand_landmarks)
            gesture_name, image_file = identify_gesture(finger_states)

            if image_file and image_file in gesture_images:
                gesture_img = gesture_images[image_file]

        cv2.putText(
            frame, gesture_name,
            (30, frame.shape[0] - 30),
            cv2.FONT_ITALIC,
            3, (0, 255, 0), 3
        )

        if gesture_img is not None:
            x = frame.shape[1] - IMAGE_SIZE[0] - 20
            y = 20
            frame = overlay_image(frame, gesture_img, x, y)

        cv2.imshow("Hand Gesture Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()