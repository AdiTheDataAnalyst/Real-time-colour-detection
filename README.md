# Real-Time Colour Detection

A small Python/OpenCV project that detects red, orange, yellow, green, blue, and purple objects in a live webcam feed. Detected objects are outlined and labelled with their colour.

## Example output

![Illustrative colour-detection output showing six detected colour swatches](assets/colour-detection-demo.png)

This is a generated demo scene processed with the project's HSV colour ranges and contour filtering; it is not a live webcam screenshot.

## Requirements

- Python 3.8 or newer
- A webcam

## Setup

Clone the repository and install its dependencies in a virtual environment:

```bash
git clone https://github.com/<your-username>/real-time-colour-detection.git
cd real-time-colour-detection
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install the requirements and start the detector:

```bash
python -m pip install -r requirements.txt
python color_detection.py
```

The program opens the default camera (camera index `0`). Press **q** while the video window is focused to quit.

## How it works

Each webcam frame is converted from BGR to HSV. The program builds a colour mask for each configured HSV range, removes small noise with morphological opening and closing, then finds external contours. Contours with an area greater than 1,000 pixels are drawn with a bounding box and colour label.

HSV ranges and the minimum contour area are defined in [`color_detection.py`](color_detection.py) and can be adjusted for different lighting and cameras.

## Dependencies

- [OpenCV](https://opencv.org/) (`opencv-python`)
- [NumPy](https://numpy.org/)
