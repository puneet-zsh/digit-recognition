# Importing modules
import numpy as np
import tensorflow as tf
from scipy import ndimage
import tkinter as tk

# Spliting data
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train / 255.0
x_test = x_test / 255.0

# Training data
model = tf.keras.Sequential([
    tf.keras.layers.Flatten(input_shape = (28,28)),
    tf.keras.layers.Dense(256, activation = "relu"),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(128, activation = "relu"),
    tf.keras.layers.Dense(10, activation = "softmax")
])

# Model
model.compile(optimizer = "adam",
              loss = "sparse_categorical_crossentropy",
              metrics = ["accuracy"])

print("Training...")
model.fit(x_train, y_train, epochs = 5, validation_split = 0.1, verbose = 1)

# Colours
purple = "#6A0DAD"
light_purple = "#B56CFF"
dark_purple = "#24132F"
black = "#111111"
white = "#FFFFFF"

font_name = "Courier"

# Canvas
CELL = 16
grid = np.zeros((28, 28), dtype = np.float32)

root = tk.Tk()
root.title("Digit Recognizer")
root.configure(bg = "#111")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=28 * CELL,
    height=28 * CELL,
    bg="black",
    cursor="crosshair",
    highlightthickness = 1,
    highlightbackground = "#333"
)
canvas.pack(padx=12, pady=12)

# Grid
for i in range(28):
    canvas.create_line(i * CELL, 0, i * CELL, 28 * CELL, fill = "#1c1c1c")
    canvas.create_line(0, i * CELL, 28 * CELL, i * CELL, fill = "#1c1c1c")

# Result Label
display_result = tk.Label(
    root,
    text = "Draw a digit and click Predict",
    bg = black,
    fg = light_purple,
    font = (font_name, 13)
)
display_result.pack(pady = (0, 8))

# Preprocessing
def preprocess_grid(grid):
    img = grid.copy()
    img[img < 0.1] = 0

    rows = np.where(np.any(img > 0, axis=1))[0]
    cols = np.where(np.any(img > 0, axis=0))[0]

    if len(rows) == 0:
        return img

    img = img[rows[0]:rows[-1]+1, cols[0]:cols[-1]+1]
    img = np.pad(img, 2)

    from PIL import Image

    img = Image.fromarray((img * 255).astype(np.uint8))
    img = img.resize((20, 20), Image.LANCZOS)

    img = np.array(img).astype(np.float32) / 255.0

    output = np.zeros((28, 28), dtype=np.float32)
    output[4:24, 4:24] = img

    cy, cx = ndimage.center_of_mass(output)

    dy = round(14 - cy)
    dx = round(14 - cx)

    output = ndimage.shift(output, (dy, dx), cval=0.0)

    return output

# Drawing
def paint(x, y):
    for dy in range(-1, 2):
        for dx in range(-1, 2):

            px = x + dx
            py = y + dy

            if 0 <= px < 28 and 0 <= py < 28:

                if dx == 0 and dy == 0:
                    brightness = 1.0
                elif abs(dx) + abs(dy) == 1:
                    brightness = 0.4
                else:
                    brightness = 0.0

                grid[py, px] = min(1.0, grid[py, px] + brightness)

                value = int(grid[py, px] * 255)
                color = f"#{value:02x}{value:02x}{value:02x}"

                canvas.create_rectangle(
                    px * CELL,
                    py * CELL,
                    (px + 1) * CELL,
                    (py + 1) * CELL,
                    fill=color,
                    outline="#1c1c1c"
                )


# Mouse
def on_draw(event):
    x = event.x // CELL
    y= event.y // CELL

    if 0 <= x < 28 and 0 <= y < 28:
        paint(x, y)

canvas.bind("<Button-1>", on_draw)
canvas.bind("<B1-Motion>", on_draw)

# Predict
def predict():
    processed = preprocess_grid(grid)
    img   = processed.reshape(1, 28, 28)
    probs = model.predict(img, verbose=0)[0]
    digit = int(np.argmax(probs))
    conf  = probs[digit] * 100
    display_result.config(
        text=f"Prediction:  {digit}   ({conf:.1f}% confidence)",
        fg = light_purple
    )

def clear():
    global grid
    grid = np.zeros((28, 28), dtype=np.float32)
    canvas.delete("all")
    for i in range(28):
        canvas.create_line(i*CELL, 0, i*CELL, 28*CELL, fill="#1c1c1c")
        canvas.create_line(0, i*CELL, 28*CELL, i*CELL, fill="#1c1c1c")
    display_result.config(text="Draw a digit and click Predict", fg = light_purple)

# BUTTONS
btn_frame = tk.Frame(root, bg = black)
btn_frame.pack(pady=(0, 12))


# PREDICT BUTTON
predict_btn = tk.Button(
    btn_frame,
    text="PREDICT",
    command=predict,

    bg = purple,
    fg = white,

    activebackground = light_purple,
    activeforeground = black,

    font=(font_name, 11, "bold"),

    relief="flat",
    bd=0,

    padx=20,
    pady=10,

    cursor="hand2"
)
predict_btn.pack(side="left", padx=7)

# CLEAR BUTTON
clear_btn = tk.Button(
    btn_frame,
    text="CLEAR",
    command=clear,

    bg = dark_purple,
    fg = light_purple,

    activebackground = purple,
    activeforeground = white,

    font=(font_name, 11, "bold"),

    relief="flat",
    bd=0,

    padx=20,
    pady=10,

    cursor="hand2"
)
clear_btn.pack(side="left", padx=7)


# KEYBOARD SHORTCUTS
root.bind("<Return>", lambda e: predict())
root.bind("<Escape>", lambda e: clear())

root.mainloop()