import os
import cv2
import numpy as np


def _check_path(path: str) -> bool:
    return os.path.exists(path)

def _check_image(img: np.ndarray) -> bool:
    return img is not None and img.size > 0

def _check_shape(img: np.ndarray) -> bool:
    return len(img.shape) >= 2

def exercise_1():
    path = "lena.tif"

    if not _check_path(path):
        print(f"Error: file '{path}' does not exist.")
        return

    img = cv2.imread(path)

    if not _check_image(img):
        print(f"Error: could not read image from '{path}'.")
        return

    if not _check_shape(img):
        print(f"Error: image from '{path}' has invalid shape.")
        return

    print(f"Image size: {img.shape}")
    cv2.imshow("Lena", img)
    cv2.imwrite("lena_copy.jpg", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def exercise_2():
    path = "lena.tif"

    if not _check_path(path):
        print(f"Error: file '{path}' does not exist.")
        return

    img = cv2.imread(path)

    if not _check_image(img):
        print(f"Error: could not read image from '{path}'.")
        return

    if not _check_shape(img):
        print(f"Error: image from '{path}' has invalid shape.")
        return

    blur_values = [9, 11]

    for val in blur_values:
        blurred = cv2.GaussianBlur(img, (val, val), 0)
        cv2.imshow(f"Lena Blurred {val}x{val}", blurred)
        cv2.imwrite(f"lena_blur_{val}.jpg", blurred)

    kernel_sharpen = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])
    sharpened = cv2.filter2D(img, -1, kernel_sharpen)
    cv2.imshow("Lena Sharpened", sharpened)
    cv2.imwrite("lena_sharpened.jpg", sharpened)

    print("Blurred and sharpened images saved successfully.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def exercise_3():
    path = "lena.tif"

    if not _check_path(path):
        print(f"Error: file '{path}' does not exist.")
        return

    img = cv2.imread(path)
    if not _check_image(img):
        print(f"Error: could not read image from '{path}'.")
        return
    if not _check_shape(img):
        print(f"Error: image from '{path}' has invalid shape.")
        return

    values_a = [1, 3]
    values_b = [2, 7]

    for a in values_a:
        for b in values_b:
            kernel = np.array([
                [0, a, 0],
                [-2, 9, b],
                [0, -2, 0]
            ], dtype=np.float32)

            filtered = cv2.filter2D(img, -1, kernel)
            filename = f"lena_filter_a{a}_b{b}.jpg"
            cv2.imwrite(filename, filtered)
            cv2.imshow(f"Lena Filter a={a}, b={b}", filtered)

    print("Filtered images saved successfully.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def exercise_4():
    path = "lena.tif"

    if not _check_path(path):
        print(f"Error: file '{path}' does not exist.")
        return

    img = cv2.imread(path)
    if not _check_image(img):
        print(f"Error: could not read image from '{path}'.")
        return
    if not _check_shape(img):
        print(f"Error: image from '{path}' has invalid shape.")
        return

    angles = [45, -90, 180]
    (h, w) = img.shape[:2]
    center = (w // 2, h // 2)

    for angle in angles:
        matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(img, matrix, (w, h))
        filename = f"lena_rotated_{angle}.jpg"
        cv2.imwrite(filename, rotated)
        cv2.imshow(f"Lena Rotated {angle}", rotated)

    print("Rotated images saved successfully.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def exercise_5():
    path = "lena.tif"

    if not os.path.exists(path):
        print(f"Error: file '{path}' does not exist.")
        return

    img = cv2.imread(path)
    if img is None or img.size == 0:
        print(f"Error: could not read image from '{path}'.")
        return
    if len(img.shape) < 2:
        print(f"Error: image from '{path}' has invalid shape.")
        return

    x, y, width, height = 200, 200, 150, 150
    h, w = img.shape[:2]

    if x < 0 or y < 0:
        print("Error: top-left coordinates must be non-negative.")
        return
    if width <= 0 or height <= 0:
        print("Error: width and height must be positive.")
        return
    if x + width > w or y + height > h:
        print("Error: crop rectangle exceeds image boundaries.")
        print(f"Image size: ({w}, {h}), requested: ({x+width}, {y+height})")
        return

    cropped = img[y:y + height, x:x + width]

    cv2.imshow("Cropped Lena", cropped)
    cv2.imwrite("lena_cropped.jpg", cropped)
    print(f"Cropped image saved successfully as 'lena_cropped.jpg'.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

import cv2
import numpy as np

def exercise_6():
    palette = {
        "bg": (230, 230, 230),
        "skin": (95, 111, 163),
        "forehead": (87, 103, 163),
        "brow": (33, 39, 56),
        "eye_white": (240, 240, 240),
        "iris": (40, 170, 40),
        "pupil": (0, 0, 0),
        "nose_1": (51, 61, 92),
        "nose_2": (43, 51, 77),
        "mouth": (33, 44, 56)
    }

    face_size = 160
    pad = 24
    W = H = face_size + 2 * pad
    img = np.full((H, W, 3), palette["bg"], dtype=np.uint8)

    x0, y0 = pad, pad
    w, h = face_size, face_size + 15
    cv2.rectangle(img, (x0, y0), (x0 + w, y0 + h), palette["skin"], -1)
    cv2.rectangle(img, (x0, y0), (x0 + w, y0 + int(0.18 * h)), palette["forehead"], -1)
    cv2.rectangle(img, (x0 + int(0.14 * w), y0 + int(0.18 * h)), (x0 + int(0.86 * w), y0 + int(0.30 * h)),
                  palette["brow"], -1)

    eye_w, eye_h = int(0.18 * w), int(0.14 * h)
    y_eye = y0 + int(0.38 * h)
    xl = x0 + int(0.20 * w)
    xr = x0 + w - int(0.20 * w) - eye_w
    cv2.rectangle(img, (xl - 6, y_eye - 6), (xl + eye_w + 6, y_eye + eye_h + 6), palette["eye_white"], -1)
    cv2.rectangle(img, (xr - 6, y_eye - 6), (xr + eye_w + 6, y_eye + eye_h + 6), palette["eye_white"], -1)
    cv2.rectangle(img, (xl, y_eye), (xl + eye_w, y_eye + eye_h), palette["iris"], -1)
    cv2.rectangle(img, (xr, y_eye), (xr + eye_w, y_eye + eye_h), palette["iris"], -1)
    cv2.rectangle(img, (xl + int(0.55 * eye_w), y_eye + int(0.35 * eye_h)),
                  (xl + int(0.85 * eye_w), y_eye + int(0.75 * eye_h)), palette["pupil"], -1)
    cv2.rectangle(img, (xr + int(0.55 * eye_w), y_eye + int(0.35 * eye_h)),
                  (xr + int(0.85 * eye_w), y_eye + int(0.75 * eye_h)), palette["pupil"], -1)

    my = y0 + int(0.7 * h)
    cv2.rectangle(img, (x0 + int(0.32 * w), my), (x0 + int(0.68 * w), my + int(0.088 * h)), palette["mouth"], -1)

    nose_w, nose_h = int(0.22 * w), int(0.40 * h)
    xn = x0 + (w - nose_w) // 2
    yn = y0 + int(0.51 * h)
    cv2.rectangle(img, (xn, yn), (xn + nose_w, yn + nose_h), palette["nose_1"], -1)
    cv2.rectangle(img, (xn, yn + int(0.55 * nose_h)), (xn + nose_w, yn + int(0.75 * nose_h)), palette["nose_2"], -1)

    cv2.imwrite("sorin_lefter.jpg", img)
    cv2.imshow("Emoji Villager", img)
    print("Saved as 'sorin_lefter.jpg'.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    # print("Running Exercise 1:")
    # exercise_1()
    #
    # print("\nRunning Exercise 2:")
    # exercise_2()
    #
    # print("\nRunning Exercise 3:")
    # exercise_3()
    #
    # print("\nRunning Exercise 4:")
    # exercise_4()
    #
    # print("\nRunning Exercise 5:")
    # exercise_5()

    print("\nRunning Exercise 6:")
    exercise_6()