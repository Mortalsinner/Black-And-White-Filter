# 🎞 35mm Black & White Film Effect (Python)

A lightweight Python script that transforms images into a **cinematic 35mm black & white film look**.

This project focuses on replicating the subtle qualities of analog photography:
- soft contrast
- lifted shadows
- realistic film grain
- slight optical softness
- gentle vignette

Unlike typical filters, this approach avoids harsh digital processing and keeps the image natural.

---

## ✨ Features

- 📷 True grayscale conversion (not just desaturation)
- 🎞 Film-like tone curve (gamma-based)
- 🌫 Subtle blur for analog softness
- 🌾 Realistic grain (shadow-weighted)
- 🌘 Natural vignette
- ⚡ Fast and minimal dependencies

---

## 🖼 Example

| Original | Film Output |
|---------|------------|
| ![input](examples/input.jpg) | ![output](examples/output.jpg) |

---

## 🛠 Requirements

- Python 3.x
- OpenCV
- NumPy

Install dependencies:

```bash
pip install opencv-python numpy
