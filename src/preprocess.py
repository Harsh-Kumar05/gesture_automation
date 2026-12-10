import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cv2
import numpy as np
from config import TRAIN_DIR, TEST_DIR, PROCESSED_DIR, IMG_SIZE

def load_split(folder):
    X, y = [], []
    class_names = sorted(
        os.listdir(folder),
        key=lambda x: int(x) if x.isdigit() else x
    )
    print(f"\nFolder: {folder}")
    print(f"Classes found: {class_names}")

    for idx, class_name in enumerate(class_names):
        class_path = os.path.join(folder, class_name)
        if not os.path.isdir(class_path):
            continue
        images_loaded = 0
        for img_file in os.listdir(class_path):
            if not img_file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
                continue
            img_path = os.path.join(class_path, img_file)
            img = cv2.imread(img_path)
            if img is None:
                continue
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            img = img / 255.0
            X.append(img)
            y.append(idx)
            images_loaded += 1
        print(f"  Class {class_name}: {images_loaded} images loaded")

    return np.array(X), np.array(y), class_names

def load_data():
    os.makedirs(PROCESSED_DIR, exist_ok=True)

    print("Loading training data...")
    X_train, y_train, labels = load_split(TRAIN_DIR)

    print("\nLoading test data...")
    X_test, y_test, _ = load_split(TEST_DIR)

    np.save(os.path.join(PROCESSED_DIR, "X_train.npy"), X_train)
    np.save(os.path.join(PROCESSED_DIR, "y_train.npy"), y_train)
    np.save(os.path.join(PROCESSED_DIR, "X_test.npy"),  X_test)
    np.save(os.path.join(PROCESSED_DIR, "y_test.npy"),  y_test)
    np.save(os.path.join(PROCESSED_DIR, "labels.npy"),  labels)

    print(f"\nDone!")
    print(f"X_train : {X_train.shape}")
    print(f"X_test  : {X_test.shape}")
    print(f"Labels  : {list(labels)}")

if __name__ == "__main__":
    load_data()