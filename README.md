# Jetson Camera Capture

Python tool for capturing images on NVIDIA Jetson devices. Supports both USB webcams and CSI cameras.

## Requirements

- NVIDIA Jetson (Nano, Xavier, Orin, etc.) running JetPack
- Python 3.6+
- OpenCV (with GStreamer support for CSI cameras)

## Installation

```bash
pip install -r requirements.txt
```

> For CSI cameras, OpenCV must be built with GStreamer support (pre-installed on JetPack images).

## Usage

### Single capture (USB webcam)
```bash
python3 capture.py --mode single --camera usb
```

### Single capture (CSI camera)
```bash
python3 capture.py --mode single --camera csi
```

### Continuous capture every 10 seconds
```bash
python3 capture.py --mode continuous --camera usb --interval 10
```

### Custom output directory
```bash
python3 capture.py --mode single --output /home/nvidia/photos
```

## Arguments

| Argument     | Options              | Default   | Description                        |
|-------------|---------------------|-----------|------------------------------------|
| `--mode`    | `single`, `continuous` | `single`  | Capture mode                       |
| `--camera`  | `usb`, `csi`        | `usb`     | Camera type                        |
| `--index`   | integer             | `0`       | USB camera device index            |
| `--output`  | path                | `images/` | Output directory                   |
| `--interval`| float (seconds)     | `5.0`     | Interval for continuous mode       |

## Output

Images are saved as `capture_YYYYMMDD_HHMMSS.jpg` in the output directory.
