import os

BASE_DIR        = os.path.dirname(os.path.abspath(__file__))

TRAIN_DIR       = os.path.join(BASE_DIR, "data/raw/train")
TEST_DIR        = os.path.join(BASE_DIR, "data/raw/test")
PROCESSED_DIR   = os.path.join(BASE_DIR, "data/processed")
MODEL_SAVE_PATH = os.path.join(BASE_DIR, "models/saved_model/gesture_model.h5")

IMG_SIZE        = 64
IMG_CHANNEL     = 3

BATCH_SIZE      = 32
EPOCHS          = 20
LEARN_RATE      = 0.001

NUM_CLASSES     = None

CAMERA_INDEX             = 0
CONFIDENCE_THRESHOLD     = 0.85
COOLDOWN_SECONDS         = 2.5

MAX_HANDS                = 1
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE  = 0.7