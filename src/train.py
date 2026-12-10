import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
from tensorflow.keras.utils import to_categorical
from config import PROCESSED_DIR, MODEL_SAVE_PATH, BATCH_SIZE, EPOCHS, LEARN_RATE

def build_model(num_classes):
    model = Sequential([
        Conv2D(32, (3,3), activation='relu', input_shape=(64, 64, 3)),
        BatchNormalization(),
        MaxPooling2D(2, 2),

        Conv2D(64, (3,3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D(2, 2),

        Conv2D(128, (3,3), activation='relu'),
        MaxPooling2D(2, 2),

        Flatten(),
        Dense(256, activation='relu'),
        Dropout(0.5),
        Dense(num_classes, activation='softmax')
    ])
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    return model

if __name__ == "__main__":
    print("Loading data...")
    X_train = np.load(os.path.join(PROCESSED_DIR, "X_train.npy"))
    y_train = np.load(os.path.join(PROCESSED_DIR, "y_train.npy"))
    X_test  = np.load(os.path.join(PROCESSED_DIR, "X_test.npy"))
    y_test  = np.load(os.path.join(PROCESSED_DIR, "y_test.npy"))
    labels  = np.load(os.path.join(PROCESSED_DIR, "labels.npy"), allow_pickle=True)

    print(f"X_train : {X_train.shape}")
    print(f"X_test  : {X_test.shape}")
    print(f"Classes : {len(labels)}")

    num_classes  = len(labels)
    y_train_cat  = to_categorical(y_train, num_classes)
    y_test_cat   = to_categorical(y_test,  num_classes)

    model = build_model(num_classes)
    model.summary()

    print("\nTraining start ho rahi hai...")
    history = model.fit(
        X_train, y_train_cat,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_data=(X_test, y_test_cat)
    )

    os.makedirs(os.path.dirname(MODEL_SAVE_PATH), exist_ok=True)
    model.save(MODEL_SAVE_PATH)
    np.save(os.path.join(PROCESSED_DIR, "history.npy"), history.history)

    print(f"\nModel saved: {MODEL_SAVE_PATH}")
    print(f"Final Train Accuracy : {history.history['accuracy'][-1]:.4f}")
    print(f"Final Val Accuracy   : {history.history['val_accuracy'][-1]:.4f}")