# Gesture Automation

A Python-based, webcam-controlled desktop automation project that uses hand contours and finger-count detection to trigger common keyboard and mouse actions.

The project also includes a separate CNN training pipeline for image-based gesture classification.

## Features

- Captures live video from a webcam using OpenCV.
- Uses a central region of interest (ROI) to focus on the hand.
- Applies grayscale conversion, Gaussian blur, Otsu thresholding and morphological operations to segment the hand.
- Detects the largest hand-like contour and estimates the number of raised fingers using convex-hull points.
- Uses a short prediction buffer to stabilize gesture decisions.
- Maps detected finger counts to desktop actions:
  - **0 fingers / fist:** Scroll down
  - **1 finger:** Volume up
  - **2 fingers:** Volume down
  - **3 fingers:** Scroll up
  - **4 fingers:** Play / pause media
  - **5 fingers / open hand:** Switch application (Alt + Tab)
- Includes scripts to preprocess image data and train a CNN model.

> **Implementation note:** The current live webcam flow in `main.py` calls the contour-based detector in `src/predict.py`. The CNN model and training pipeline in `src/train.py` are included separately and are not currently loaded by the live prediction flow.

## Tech Stack

- **Language:** Python
- **Computer Vision:** OpenCV
- **Numerical Processing:** NumPy
- **Desktop Automation:** PyAutoGUI and Windows keyboard-event APIs (`ctypes`)
- **Deep Learning (training pipeline):** TensorFlow / Keras
- **Experiments and evaluation:** Jupyter Notebook, Matplotlib, Seaborn and scikit-learn

## Project Structure

```text
gesture_automation/
├── data/
│   └── raw/
│       ├── train/                 # Training images arranged by class
│       └── test/                  # Test images arranged by class
├── models/
│   └── saved_model/
│       └── gesture_model.h5       # Saved CNN model
├── notebooks/
│   └── exploration.ipynb          # Dataset exploration and model evaluation
├── src/
│   ├── automation.py              # Maps gestures to desktop actions
│   ├── predict.py                 # Live contour-based finger detection
│   ├── preprocess.py              # Image loading and preprocessing
│   └── train.py                   # CNN model definition and training
├── config.py                      # Paths and runtime/training settings
├── main.py                        # Webcam application entry point
├── skin_test.py                   # Webcam ROI color inspection utility
├── requirements.txt               # Dependency list
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Harsh-Kumar05/gesture_automation.git
cd gesture_automation
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

The repository's `requirements.txt` is currently empty, so install the packages explicitly:

```bash
python -m pip install --upgrade pip
pip install opencv-python numpy pyautogui
```

For the optional CNN training and notebook workflow, install:

```bash
pip install tensorflow matplotlib seaborn scikit-learn jupyter
```

> TensorFlow compatibility depends on your Python version and operating system. If installation fails, use a Python version supported by the TensorFlow release you install.

### 4. Run the webcam gesture controller

Connect a webcam, allow camera access, then run:

```bash
python main.py
```

Place your hand inside the green on-screen box. Press **Q** to close the application.

## Gesture-to-Action Mapping

| Detected finger count | Hand pose (intended) | Desktop action |
|---:|---|---|
| 0 | Fist | Scroll down |
| 1 | One finger | Volume up |
| 2 | Two fingers | Volume down |
| 3 | Three fingers | Scroll up |
| 4 | Four fingers | Play / pause |
| 5 | Open hand | Switch application |

The detector estimates finger count from the hand contour and convex hull. Actual detection can vary with lighting, background, hand position and camera quality.

## CNN Training Workflow (Optional)

The repository also contains a separate image-classification workflow.

### 1. Preprocess the dataset

Make sure the dataset has this structure:

```text
data/raw/
├── train/
│   ├── 0/
│   ├── 1/
│   └── ...
└── test/
    ├── 0/
    ├── 1/
    └── ...
```

Each class folder should contain its corresponding hand-gesture images.

Run:

```bash
python -m src.preprocess
```

This creates normalized NumPy arrays under `data/processed/`.

### 2. Train the CNN

```bash
python -m src.train
```

The training script builds a CNN using Keras layers, trains it with the processed arrays and saves the model to:

```text
models/saved_model/gesture_model.h5
```

Training settings such as image size, batch size and number of epochs are defined in `config.py`.

### 3. Explore results

Open the notebook:

```bash
jupyter notebook notebooks/exploration.ipynb
```

The notebook contains dataset exploration, model inspection, accuracy/loss plots and classification evaluation cells. Run the preprocessing and training steps first if the notebook's processed arrays or training history are not present.

## Configuration

Important settings are available in `config.py`:

- `CAMERA_INDEX`: webcam device index (default: `0`)
- `COOLDOWN_SECONDS`: minimum delay between desktop actions
- `IMG_SIZE`: CNN input image size
- `BATCH_SIZE`: training batch size
- `EPOCHS`: training epochs

The live detector also uses a fixed central ROI in `main.py`.

## Platform Notes and Limitations

- **Windows is required for the current desktop-action implementation.** `src/automation.py` uses `ctypes.windll.user32` for volume, media and application-switch keyboard events.
- The webcam loop uses `cv2.CAP_DSHOW`, which is intended for Windows camera capture.
- The current live detector is based on image thresholding and contours; it may be sensitive to lighting, skin/background contrast and clutter.
- The CNN training code is a separate workflow and is not yet integrated into live webcam inference.
- The project does not currently provide a graphical settings interface or a calibration wizard.

## Future Improvements

- Integrate the trained CNN model into the live webcam prediction pipeline.
- Add gesture confidence feedback and configurable gesture mappings.
- Improve robustness under different lighting and backgrounds.
- Add a calibration step and a pause/enable control for desktop actions.
- Add automated tests and document measured model performance.

## Author

**Harsh Kumar**

- GitHub: [Harsh-Kumar05](https://github.com/Harsh-Kumar05)
- Repository: [gesture_automation](https://github.com/Harsh-Kumar05/gesture_automation)

---

If you find this project useful, consider giving the repository a star.
