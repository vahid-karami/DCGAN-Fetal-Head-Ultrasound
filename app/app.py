"""Gradio demo: synthetic fetal head ultrasound images from a DCGAN generator (ONNX).

Runs on CPU with onnxruntime only (no PyTorch needed), so it fits a free Hugging Face Space.
Put the exported generator next to this file as `generator.onnx` (notebook section 16).
"""
import math
from pathlib import Path

import cv2
import gradio as gr
import numpy as np
import onnxruntime as ort

HERE = Path(__file__).parent
NZ = 100

sess = ort.InferenceSession(str(HERE / "generator.onnx"), providers=["CPUExecutionProvider"])


def to_uint8(x):
    """Generator output in [-1, 1], shape (N, 1, H, W) -> uint8 (N, H, W)."""
    return ((x[:, 0] + 1) * 127.5).clip(0, 255).astype(np.uint8)


def make_grid(imgs, ncol, scale=4):
    n, h, w = imgs.shape
    nrow = math.ceil(n / ncol)
    grid = np.zeros((nrow * (h + 2), ncol * (w + 2)), np.uint8)
    for k, im in enumerate(imgs):
        r, c = divmod(k, ncol)
        grid[r * (h + 2):r * (h + 2) + h, c * (w + 2):c * (w + 2) + w] = im
    return cv2.resize(grid, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)


def latent(seed):
    return np.random.default_rng(int(seed)).standard_normal((NZ, 1, 1))


def sample(seed, n_images):
    n = int(n_images)
    z = np.random.default_rng(int(seed)).standard_normal((n, NZ, 1, 1)).astype(np.float32)
    return make_grid(to_uint8(sess.run(None, {"z": z})[0]), ncol=min(n, 8))


def interpolate(seed_a, seed_b, steps):
    t = np.linspace(0, 1, int(steps))[:, None, None, None]
    z = ((1 - t) * latent(seed_a) + t * latent(seed_b)).astype(np.float32)
    return make_grid(to_uint8(sess.run(None, {"z": z})[0]), ncol=int(steps))


with gr.Blocks(title="DCGAN fetal head ultrasound") as demo:
    gr.Markdown("## Synthetic fetal head ultrasound (DCGAN, 64×64)\n"
                "Research demo, not for clinical use. Reproduction of Bautista et al., MIUA 2022. "
                "Trained on the HC18 dataset (CC BY 4.0).")
    with gr.Tab("Random samples"):
        seed = gr.Number(0, label="Seed", precision=0)
        n_images = gr.Slider(1, 32, 16, step=1, label="Number of images")
        out1 = gr.Image(label="Synthetic images")
        gr.Button("Generate").click(sample, [seed, n_images], out1)
    with gr.Tab("Latent interpolation"):
        seed_a = gr.Number(0, label="Seed A", precision=0)
        seed_b = gr.Number(1, label="Seed B", precision=0)
        steps = gr.Slider(3, 12, 8, step=1, label="Steps")
        out2 = gr.Image(label="From A to B")
        gr.Button("Interpolate").click(interpolate, [seed_a, seed_b, steps], out2)

if __name__ == "__main__":
    demo.launch()
