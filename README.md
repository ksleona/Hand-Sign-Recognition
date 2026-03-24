# Hand Gesture Recognition

A real-time hand gesture recognition system using OpenCV and MediaPipe that detects hand landmarks and identifies common gestures through your webcam.

## Features

- **Real-time detection**: Processes webcam feed to detect and track hand movements
- **9 gesture recognition**: Identifies common hand gestures including fist, peace sign, thumbs up, and more
- **Visual feedback**: Displays detected gesture name and corresponding image overlay
- **Hand landmark visualization**: Draws hand skeleton with joints and connections

## Supported Gestures

| Gesture | Finger Pattern | Image File |
|---------|---------------|------------|
| Fist | All fingers down | `fist.jpg` |
| Thumbs Up | Only thumb up | `thumbs_up.jpg` |
| Index Finger | Only index up | `index.jpg` |
| Middle Finger | Only middle up | `middle.jpg` |
| Peace | Index + middle up | `peace.jpg` |
| Three Fingers | Thumb + index + middle up | `three.jpg` |
| Four Fingers | All except thumb up | `four.jpg` |
| Open Hand | All fingers up | `open.jpg` |
| Rock On | Index + pinky up | `rock.jpg` |

## Requirements

- Python 3.7+
- OpenCV (`cv2`)
- MediaPipe
- Webcam

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd hand-gesture-recognition
```

2. Install required packages:
```bash
pip install opencv-python mediapipe
```

3. Download the MediaPipe hand landmarker model:
   - Download `hand_landmarker.task` from [MediaPipe Models](https://developers.google.com/mediapipe/solutions/vision/hand_landmarker#models)
   - Place it in the project root directory

4. Create an `images` folder and add gesture images:
```bash
mkdir images
```
   Add corresponding gesture images (PNG/JPG format) with filenames matching the gestures table above.

## Project Structure
```
.
├── main.py              # Main application with webcam loop
├── detector.py          # HandDetector class using MediaPipe
├── gestures.py          # Gesture definitions and identification logic
├── hand_landmarker.task # MediaPipe model file (required)
└── images/              # Gesture image overlays
    ├── fist.jpg
    ├── thumbs_up.jpg
    ├── peace.jpg
    └── ...
```

## Usage

Run the application:
```bash
python main.py
```

**Controls:**
- Press `q` to quit the application

**Notes:**
- The application uses webcam index `1` by default. If your webcam doesn't work, change `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)` in `main.py`
- Make sure your hand is well-lit and visible to the camera for best results

## How It Works

### 1. Hand Detection (`detector.py`)
- Uses MediaPipe's Hand Landmarker to detect 21 hand landmarks
- Configurable detection confidence thresholds
- Draws hand skeleton with joints and connections

### 2. Gesture Recognition (`gestures.py`)
- Analyzes finger states (up/down) based on landmark positions
- Thumb: Compares tip (landmark 4) x-position with PIP joint (landmark 3)
- Other fingers: Compares tip y-position with PIP joint
- Matches finger pattern against predefined gesture dictionary

### 3. Main Application (`main.py`)
- Captures webcam feed continuously
- Processes each frame through the detector
- Identifies gesture and displays result
- Overlays corresponding gesture image in top-right corner

## Customization

### Add New Gestures

Edit `gestures.py` and add to the `GESTURES` dictionary:
```python
GESTURES = {
    # Format: (thumb, index, middle, ring, pinky): ("Name", "image_file.jpg")
    (1, 0, 0, 0, 1): ("Call Me", "call_me.jpg"),  # Example
}
```

### Adjust Detection Sensitivity

Modify confidence thresholds in `detector.py`:
```python
options = vision.HandLandmarkerOptions(
    min_hand_detection_confidence=0.7,  # Lower = more sensitive
    min_tracking_confidence=0.5
)
```

### Change Image Size/Position

In `main.py`, modify:
```python
IMAGE_SIZE = (500, 500)  # Overlay image dimensions
x = frame.shape[1] - IMAGE_SIZE[0] - 20  # X position
y = 20  # Y position
```

## Troubleshooting

**Webcam not opening:**
- Try changing `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)`
- Check if another application is using the webcam

**Model file not found:**
- Ensure `hand_landmarker.task` is in the project root
- Download from MediaPipe's official website

**Poor gesture detection:**
- Ensure good lighting conditions
- Keep hand within frame and at moderate distance
- Adjust `min_hand_detection_confidence` value

**Images not loading:**
- Check that `images` folder exists
- Verify image filenames match those in `GESTURES` dictionary
- Supported formats: PNG, JPG, JPEG

## License

[Add your license here]

## Acknowledgments

- [MediaPipe](https://developers.google.com/mediapipe) for hand landmark detection
- [OpenCV](https://opencv.org/) for computer vision tools
