# Finger order: [thumb, index, middle, ring, pinky]
# 1 = up, 0 = down

GESTURES = {
    (0, 0, 0, 0, 0): ("Fist",          "fist.jpg"),
    (1, 0, 0, 0, 0): ("Thumbs Up",     "thumbs_up.jpg"),
    (0, 1, 0, 0, 0): ("Index Finger",  "index.jpg"),
    (0, 0, 1, 0, 0): ("Middle Finger", "middle.jpg"),
    (0, 1, 1, 0, 0): ("Peace",         "peace.jpg"),
    (1, 1, 1, 0, 0): ("Three Fingers", "three.jpg"),
    (0, 1, 1, 1, 1): ("Four Fingers",  "four.jpg"),
    (1, 1, 1, 1, 1): ("Open Hand",     "open.jpg"),
    (0, 1, 0, 0, 1): ("Rock On",       "rock.jpg"),
}


def identify_gesture(finger_states):
    return GESTURES.get(tuple(finger_states), ("Unknown", None))