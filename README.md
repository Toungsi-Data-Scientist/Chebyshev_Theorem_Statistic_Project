# Chebyshev's Theorem in Python

Chebyshev's theorem says that for any dataset and any k > 1, at least
*1 - 1/k²* of the values lie within k standard deviations of the mean.

This project simulates data and compares the theoretical minimum with the
actual percentage, with a static plot, an interactive slider, and an
animated video.

## Demo

- Video: outputs/chebyshev.mp4
- Static plot: outputs/results.png

## Project structure


src/
  main.py          # actual proportion vs Chebyshev bound
  interactive.py   # histogram with a slider for k
  make_video.py    # animation of k sweeping from 1.1 to 5
outputs/           # generated plot and video
requirements.txt   # Python packages


## Setup (Windows PowerShell)


python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install imageio-ffmpeg


## Run


python src/main.py
python src/interactive.py
python src/make_video.py


make_video.py needs imageio-ffmpeg to save an MP4. Without it, it saves a GIF instead.

## Tools

Python, NumPy, pandas, Matplotlib

## Author

Toungsi-Data-Scientist