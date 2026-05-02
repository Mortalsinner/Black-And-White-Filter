import cv2
import numpy as np

def film_35mm_bw(input_path, output_path):
    img = cv2.imread(input_path)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 100.0

    # --- Tone curve (LESS dark than before) ---
    gamma = 0.7  # was 1.6 → brighter shadows
    tone = np.power(gray, gamma)

    # Slight lift to shadows (prevents crushing)
    tone = np.clip((tone - 0.05) * 1.15, 0, 1)

    # --- Soft blur (film softness) ---
    blur = cv2.GaussianBlur(tone, (3, 3), 0)

    # --- Stronger but still realistic grain ---
    noise_strength = 0.03  # increased from ~0.03
    noise = np.random.normal(0, noise_strength, blur.shape).astype(np.float32)

    # Grain blends better if slightly stronger in shadows
    shadow_mask = 1.0 - blur
    grain = blur + noise * (0.6 + 0.8 * shadow_mask)

    grain = np.clip(grain, 0, 1)

    # --- Subtle vignette ---
    rows, cols = grain.shape
    kernel_x = cv2.getGaussianKernel(cols, cols / 2.0)
    kernel_y = cv2.getGaussianKernel(rows, rows / 2.0)
    vignette = kernel_y * kernel_x.T
    vignette = vignette / vignette.max()

    vignette_img = grain * vignette

    # Convert back to 8-bit
    final = (vignette_img * 255).astype(np.uint8)

    cv2.imwrite(output_path, final)


# Run
film_35mm_bw("Laptop.png", "output.jpg")