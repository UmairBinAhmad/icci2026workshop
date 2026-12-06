# ICCI 2026 Workshop — Custom YOLO11 with Roboflow

In this workshop we learned how to **train our own custom object-detection models** using:

1. **Roboflow** — dataset hosting, labeling, and YOLO11 export  
2. **Ultralytics YOLO11** — training on Google Colab / Kaggle GPU  
3. **Model export** for real devices and browsers:
   - **CoreML** → iPhone / iOS apps  
   - **TFLite** → Android and other edge devices  
   - **ONNX** → web browser (ONNX Runtime Web)

We practiced on two example tasks:

- **Currency note detection** (Google Colab track)  
- **Helmet detection** (Kaggle track)

---

## Repository layout

```text
01-google-colab-currency-notes/   # Colab notebook + currency best.pt / best.onnx
02-kaggle-helmet-detection/       # Kaggle notebook + helmet.onnx + test images
03-browser-onnx-webcam/           # Local HTTPS web demo to test ONNX models
```

Each folder is independent so you can open only the track you need.

| Folder | What it contains |
|--------|------------------|
| `01-google-colab-currency-notes` | `train_yolo11_custom_dataset_workshop_dec_2026_1.ipynb`, `models/best.pt`, `models/best.onnx` |
| `02-kaggle-helmet-detection` | `yolov11_workshop_kaggle.ipynb`, `models/helmet.onnx`, sample `test_images/` |
| `03-browser-onnx-webcam` | `index.html`, `serve.py`, ready-to-test ONNX models |

---

## What we built end-to-end

```text
Roboflow dataset
      ↓
YOLO11 training (Colab or Kaggle)
      ↓
best.pt  ──export──►  CoreML (.mlpackage)   → iPhone
                 ├─►  TFLite (.tflite)      → Android / edge
                 └─►  ONNX (.onnx)          → Browser webcam demo
```

---

## Quick start

### 1) Train on Colab (currency notes)

Open:

`01-google-colab-currency-notes/train_yolo11_custom_dataset_workshop_dec_2026_1.ipynb`

Add Colab secret `ROBOFLOW_API_KEY`, run Install once, then continue after restart.

### 2) Train on Kaggle (helmet detection)

Open:

`02-kaggle-helmet-detection/yolov11_workshop_kaggle.ipynb`

Add Kaggle secret `ROBOFLOW_API_KEY`, enable GPU, run Install once, then continue.

### 3) Test ONNX models in a browser (including iPhone)

```bash
cd 03-browser-onnx-webcam
python3 serve.py
```

Examples:

- Currency model: `https://127.0.0.1:8765/?model=models/currency_best.onnx`
- Helmet model: `https://127.0.0.1:8765/?model=models/helmet.onnx`

The web app loads class labels automatically from the ONNX file metadata.

---

## Deploy and share models on Ultralytics Platform

You can also upload and deploy your trained models on the Ultralytics Platform:

**https://platform.ultralytics.com**

Use it to:

- Host and version your YOLO models
- Run cloud / edge deployments
- Share demos without managing your own inference server

After training, upload `best.pt` (or an exported format) and follow the platform UI to deploy.

---

## Suggested workshop flow

1. Collect / open a Roboflow project and export **YOLO11** format  
2. Train in Colab **or** Kaggle  
3. Review metrics and sample predictions  
4. Export CoreML + TFLite + ONNX  
5. Test ONNX live with `03-browser-onnx-webcam`  
6. Optional: upload/deploy on [Ultralytics Platform](https://platform.ultralytics.com)

---

## Notes

- Never commit Roboflow API keys. Use Colab / Kaggle **Secrets**.  
- For iPhone camera testing, use `python3 serve.py` (HTTPS). Plain HTTP is usually blocked by Safari on phones.  
- Sample helmet images in `02-kaggle-helmet-detection/test_images/` are for quick demos only.

## License

See `LICENSE`.
