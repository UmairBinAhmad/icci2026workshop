# Google Colab — Custom YOLO11 on Currency Notes

This folder is the **Google Colab** track for the ICCI 2026 workshop.

## What you learn here

- Build / pull a custom dataset with **Roboflow**
- Fine-tune **Ultralytics YOLO11**
- Export the trained model to:
  - **CoreML** for iPhone
  - **TFLite** for Android and other edge devices
  - **ONNX** for web-browser inference

## Files

| File | Purpose |
|------|---------|
| `train_yolo11_custom_dataset_workshop_dec_2026_1.ipynb` | Colab training + export notebook |
| `models/best.pt` | Trained PyTorch weights (for testing) |
| `models/best.onnx` | Browser-ready ONNX export (for testing) |

## How to run

1. Open the notebook in [Google Colab](https://colab.research.google.com/)
2. Runtime → Change runtime type → **GPU**
3. Add secret `ROBOFLOW_API_KEY`
4. Run the Install cell once (it restarts automatically)
5. Continue from **Imports & paths**

## Next step

Use `models/best.onnx` with the browser demo in `../03-browser-onnx-webcam/`.
