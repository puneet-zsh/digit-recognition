# Handwritten Digit Recognizer
A Python-based application that recognizes handwritten digits using a neural network.

---

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=blue">
  <img src="https://img.shields.io/badge/TensorFlow-Deep%20Learning-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=orange">
  <img src="https://img.shields.io/badge/Keras-Neural%20Networks-D00000?style=for-the-badge&logo=keras&logoColor=red">
  <img src="https://img.shields.io/badge/SciPy-Scientific%20Computing-8CAAE6?style=for-the-badge&logo=scipy&logoColor=light-blue">
  <img src="https://img.shields.io/badge/Tkinter-GUI-306998?style=for-the-badge">
  <img src="https://img.shields.io/badge/MNIST-Dataset-6A0DAD?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-333333?style=for-the-badge">
</p>

---

## Preview
<p align="center">
  <img src="assets/preview2.png" width="32%">
  <img src="assets/preview3.png" width="32%">
  <img src="assets/preview6.png" width="32%">
</p>

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/puneet-zsh/digit-recognition.git
cd digit-recognition
```

### 2. Create a virtual environment (Recommended)

```css
python -m venv .venv
```

### 3. Activate environment

<details> <summary> <b> Linux / MacOS </b> </summary>

```css
source .venv/bin/activate
```

</details>
<details> <summary> <b> Windows </b> </summary>

```css
.venv\Scripts\activate
```
</details>

### 4. Install dependencies

```css
pip install -r requirements.txt
```

---

## Guide
Wait for the neural network to finish training. Once the GUI opens:

1. Draw a digit between 0 and 9 using your mouse.
2. Click **PREDICT** to get the prediction.
3. View the predicted digit and confidence percentage.
4. Click **CLEAR** to reset the canvas and try again.

### Keyboard Shortcuts

| Key | Action |
|---|---|
| Enter | Predict digit |
| Escape | Clear canvas |

---


## Features

- **Drawing Canvas:** Draw digits using your mouse.
- **Digit Recognition:** Predicts handwritten digits (0–9).
- **Confidence Score:** Shows prediction confidence.
- **Clear Canvas:** Erases the current drawing.
- **Keyboard Shortcuts:** Enter to predict, Escape to clear.
- **Custom GUI:** Dark theme with purple accents.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| TensorFlow / Keras | Neural network and model training |
| SciPy | Image alignment |
| Pillow | Image resizing and preprocessing |
| Tkinter | Graphical User Interface |
| MNIST | Handwritten digit dataset |

---

## Neural Network Architecture

**Training Configuration:**
- Optimizer: Adam
- Loss Function: Sparse Categorical Crossentropy
- Metric: Accuracy
- Epochs: 5
- Dataset: MNIST


| Layer | Configuration |
|---|---|
| Input | 28 × 28 grayscale image |
| Flatten | Converts image into a 1D array |
| Dense | 256 neurons, ReLU activation |
| Dropout | 0.2 |
| Dense | 128 neurons, ReLU activation |
| Output | 10 neurons, Softmax activation |
---

> [!NOTE]
> The model is trained for **5 epochs** by default. You can change this value in the `model.fit()` function.

---

## Project Structure

```text
digit-recognition/
│
├── assets/
│   └── preview.png
│
├── .gitignore
├── LICENSE
├── README.md
├── digit-recognizer.py
└── requirements.txt
```

---

**If you find this project interesting, consider giving the repository a ⭐**