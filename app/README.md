# Demo app

A Gradio app that generates synthetic fetal head ultrasound images with the trained DCGAN generator.

1. Run the notebook up to section **16. ONNX export**. It writes `outputs/deploy/generator.onnx` in the results folder.
2. Copy `generator.onnx` into this folder.
3. Install and run:

```bash
pip install -r requirements.txt
python app.py
```

The app runs on CPU with `onnxruntime` only, so it can also be uploaded to a free Hugging Face Space (SDK: Gradio) together with `generator.onnx`.

Two tabs:
- **Random samples:** a grid of images from random noise; the same seed always gives the same images.
- **Latent interpolation:** images on the straight line between the noise vectors of two seeds.
