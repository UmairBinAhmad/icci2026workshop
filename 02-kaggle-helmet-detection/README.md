# Kaggle — YOLO11 Helmet Detection

This folder is the **Kaggle** track for the ICCI 2026 workshop.

## What you learn here

- Train YOLO11 on a **helmet detection** dataset from Roboflow
- Run an install flow optimized for Kaggle GPU notebooks
- Export to **CoreML**, **TFLite**, and **ONNX**

## Files

| File | Purpose |
|------|---------|
| `yolov11_workshop_kaggle.ipynb` | Kaggle training + export notebook |
| `models/helmet.onnx` | Exported ONNX model for browser / edge testing |
| `test_images/` | Sample helmet images for quick demos |

## How to run

1. Open a Kaggle Notebook with **GPU**
2. Add-ons → Secrets → add `ROBOFLOW_API_KEY`
3. Run the Install cell once
4. Continue from Imports after restart

## Quick browser test

Copy `models/helmet.onnx` into `../03-browser-onnx-webcam/models/` (already included in this repo) and open:

`https://127.0.0.1:8765/?model=models/helmet.onnx`
