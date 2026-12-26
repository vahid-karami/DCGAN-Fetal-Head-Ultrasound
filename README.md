[![English](https://img.shields.io/badge/lang-English-blue.svg)](README.md)
[![Persian](https://img.shields.io/badge/lang-Persian-green.svg)](README.fa.md)

# DCGAN for Fetal Head Ultrasound Synthesis

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vahid-karami/DCGAN-Fetal-Head-Ultrasound/blob/main/notebooks/dcgan_fetal_head_hc18.ipynb)

Implementation of **Bautista, Matthew, Kerdegari, Peralta & Xochicale, "Empirical Study of Quality Image Assessment for Synthesis of Fetal Head Ultrasound Imaging with DCGANs", MIUA 2022** ([arXiv:2206.01731](https://arxiv.org/abs/2206.01731), [official code](https://github.com/xfetus/miua2022)).

A DCGAN learns to generate 64×64 fetal head ultrasound images from the HC18 dataset. The study measures how image quality changes with the number of training images and epochs, using four metrics: FID, PSNR, mutual information (MI) and the local binary pattern vector (LBPv).

## Dataset

HC18 grand challenge (van den Heuvel *et al.*, *PLoS ONE* 2018, [Zenodo 1327317](https://zenodo.org/records/1327317), CC BY 4.0). The training set has 999 2D ultrasound images of the fetal head (800×540 px), each with an expert head-contour annotation. The GAN uses only the images. The notebook downloads the data itself.

## Pipeline

1. **Data:** download HC18, drop the annotation files (999 images), convert to grayscale and resize to 64×64.
2. **Reference set:** 800 random real images without augmentation, used for FID and the reference LBPv.
3. **Augmentation:** random horizontal flip and rotation (±10°) on the GPU, a different one for each image.
4. **Model:** DCGAN (Radford *et al.* 2016): generator with transposed convolutions, discriminator with strided convolutions.
5. **Training:** one model per training size (100, 300, 500, 800, 999 images) and seed (3 seeds), 1000 epochs, generator saved at 300, 500, 800 and 1000 epochs: 20 settings × 3 seeds.
6. **Generation:** 800 synthetic images per setting and seed.
7. **Metrics:** FID, PSNR, MI and LBPv against the real images, reported as mean ± standard deviation over the seeds, plus a real-vs-real baseline.
8. **Analysis:** tables and curves, Kruskal–Wallis test for the effect of training size, comparison with the official code's FID values, nearest-neighbour check for memorisation, and a real-or-synthetic test sheet.
9. **Extra runs:** 128×128 images and learning rate 0.002.
10. **Deployment:** ONNX export of the best generator and a Gradio demo.

RAM and GPU memory are reported during the whole run.

## Settings

| Setting | This repository | Paper / official code |
|---|---|---|
| Image size | 64×64 | 64×64 |
| Latent size, feature maps | 100, 64 | 100, 64 |
| Batch size | 64 | 64 |
| Optimiser | Adam, lr 0.0002, β = (0.5, 0.999) | paper text: lr 0.0002; official notebook: 0.002 |
| Loss | binary cross-entropy, real label 0.9 | same |
| Augmentation | flip + rotation ±10° | same |
| Training images | 100, 300, 500, 800, 999 | same |
| Epochs evaluated | 300, 500, 800, 1000 | same |
| Synthetic images per setting | 800 | 800 |
| Random seeds | 3 (0, 1, 2) | 1 |

## Results

Results will be added after the full run on Colab.

## How to run

**Google Colab (recommended):** open the notebook with the badge above, choose *Runtime → Change runtime type → T4 GPU* and press *Run all*. Results are saved to Google Drive (`MyDrive/dcgan_hc18`). If Colab disconnects, run all again: finished runs are skipped and an interrupted run continues from its last saved state.

**Kaggle:** *New Notebook → File → Import Notebook → GitHub*, enter this repository, turn on *GPU T4* and *Internet*, then *Run all*.

**Demo:** see [app/README.md](app/README.md).

## Differences from the paper

- The paper text gives a learning rate of 0.0002, but the official notebook uses 0.002. The main runs use 0.0002 and an extra run tests 0.002.
- Weights are initialised with the standard DCGAN N(0, 0.02). The official code uses N(0, 0.002).
- Each setting is trained with 3 random seeds, so results have a mean and standard deviation. The paper trained each setting once.
- The clinician and engineer survey cannot be repeated. The notebook makes a test sheet with an answer key instead.
- The official code counts LBP histogram bins between each image's minimum and maximum code; here the 8 codes are counted directly (codes 7, 14, 19, 127, 134, 142, 239, 247).

## Repository

```
notebooks/dcgan_fetal_head_hc18.ipynb   full pipeline (Colab / Kaggle)
app/                                    Gradio demo (ONNX generator, CPU only)
```

## References

1. Bautista, T., Matthew, J., Kerdegari, H., Peralta, L., & Xochicale, M. (2022). Empirical Study of Quality Image Assessment for Synthesis of Fetal Head Ultrasound Imaging with DCGANs. *MIUA 2022*. arXiv:2206.01731.
2. van den Heuvel, T. L. A., de Bruijn, D., de Korte, C. L., & van Ginneken, B. (2018). Automated measurement of fetal head circumference using 2D ultrasound images. *PLoS ONE*, 13(8), e0200412.
3. Radford, A., Metz, L., & Chintala, S. (2016). Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks. *ICLR 2016*.
4. Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., & Hochreiter, S. (2017). GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium. *NeurIPS 2017*.
