# Browser ONNX Webcam Demo

Run any Ultralytics YOLO **ONNX** model live in the browser (desktop or iPhone Safari).

Class labels and image size are read automatically from the ONNX metadata.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Webcam + ONNX Runtime Web demo |
| `serve.py` | Local **HTTPS** server (needed for phone camera access) |
| `models/currency_best.onnx` | Currency model for testing |
| `models/helmet.onnx` | Helmet model for testing |

## Run on your Mac

```bash
cd 03-browser-onnx-webcam
python3 serve.py
```

Then open the HTTPS URL printed in the terminal, for example:

- Currency: `https://127.0.0.1:8765/?model=models/currency_best.onnx`
- Helmet: `https://127.0.0.1:8765/?model=models/helmet.onnx`

On iPhone (same Wi‑Fi), open the LAN `https://...` URL, tap **Advanced → Proceed**, then allow Camera.

## Notes

- Plain `python3 -m http.server` works on your Mac, but **iPhone Safari needs HTTPS** for the camera.
- You can also choose any `.onnx` file from the page UI.
