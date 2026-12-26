[![English](https://img.shields.io/badge/lang-English-blue.svg)](README.md)
[![Persian](https://img.shields.io/badge/lang-Persian-green.svg)](README.fa.md)

<div dir="rtl">

# تولید تصاویر سونوگرافی سر جنین با DCGAN

پیاده‌سازی مقاله‌ی **Bautista, Matthew, Kerdegari, Peralta & Xochicale, "Empirical Study of Quality Image Assessment for Synthesis of Fetal Head Ultrasound Imaging with DCGANs", MIUA 2022** ([مقاله](https://arxiv.org/abs/2206.01731)، [کد رسمی](https://github.com/xfetus/miua2022)). این پروژه برای درس یادگیری ماشین (کارشناسی ارشد مهندسی پزشکی) انجام شده است.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vahid-karami/DCGAN-Fetal-Head-Ultrasound/blob/main/notebooks/dcgan_fetal_head_hc18.ipynb)

## ایده‌ی اصلی

یک شبکه‌ی DCGAN یاد می‌گیرد از نویز تصادفی، تصاویر سونوگرافی سر جنین با اندازه‌ی ۶۴×۶۴ بسازد. در این مطالعه بررسی می‌شود که کیفیت تصاویر ساخته‌شده با تغییر تعداد تصاویر آموزشی و تعداد دوره‌ها (epoch) چگونه تغییر می‌کند. کیفیت با چهار معیار سنجیده می‌شود: FID، PSNR، اطلاعات متقابل (MI) و بردار الگوی دودویی محلی (LBPv).

## داده

مجموعه‌داده‌ی HC18 (van den Heuvel و همکاران، *PLoS ONE* 2018، [Zenodo 1327317](https://zenodo.org/records/1327317)، مجوز CC BY 4.0). بخش آموزش این داده شامل ۹۹۹ تصویر دوبعدی سونوگرافی سر جنین (۸۰۰×۵۴۰ پیکسل) است. برای هر تصویر، مرز سر جنین توسط متخصص رسم شده است. شبکه‌ی GAN فقط از خود تصاویر استفاده می‌کند. داده‌ها در نوت‌بوک به‌طور خودکار دانلود می‌شوند.

## مراحل کار

1. **داده:** دانلود HC18، حذف فایل‌های برچسب (۹۹۹ تصویر باقی می‌ماند)، تبدیل به خاکستری و تغییر اندازه به ۶۴×۶۴.
2. **مجموعه‌ی مرجع:** ۸۰۰ تصویر واقعی تصادفی بدون داده‌افزایی، برای محاسبه‌ی FID و بردار LBPv مرجع.
3. **داده‌افزایی:** قرینه‌سازی افقی و چرخش تصادفی (±۱۰ درجه) روی GPU، برای هر تصویر به‌طور جداگانه.
4. **مدل:** DCGAN (Radford و همکاران، ۲۰۱۶). مولد با کانولوشن ترانهاده و متمایزکننده با کانولوشن گام‌دار.
5. **آموزش:** برای هر تعداد تصویر آموزشی (۱۰۰، ۳۰۰، ۵۰۰، ۸۰۰ و ۹۹۹) یک مدل به مدت ۱۰۰۰ دوره آموزش داده می‌شود. مولد در دوره‌های ۳۰۰، ۵۰۰، ۸۰۰ و ۱۰۰۰ ذخیره می‌شود. در مجموع ۲۰ حالت به دست می‌آید.
6. **تولید تصویر:** در هر حالت، ۸۰۰ تصویر مصنوعی ساخته می‌شود.
7. **معیارها:** محاسبه‌ی FID، PSNR، MI و LBPv نسبت به تصاویر واقعی، به همراه مقدار پایه (مقایسه‌ی تصاویر واقعی با یکدیگر).
8. **تحلیل:** جدول‌ها و نمودارها، آزمون Kruskal–Wallis برای اثر تعداد تصاویر آموزشی، مقایسه با مقادیر FID کد رسمی، بررسی حفظ‌کردن داده‌ها با نزدیک‌ترین همسایه، و برگه‌ی آزمون «واقعی یا مصنوعی».
9. **آزمایش‌های تکمیلی:** تصاویر ۱۲۸×۱۲۸ و نرخ یادگیری ۰٫۰۰۲.
10. **استقرار:** خروجی ONNX از بهترین مولد و یک دموی وب با Gradio.

مصرف RAM و حافظه‌ی GPU در تمام مراحل اجرا گزارش می‌شود.

## تنظیمات

| مورد | این مخزن | مقاله / کد رسمی |
|---|---|---|
| اندازه‌ی تصویر | ۶۴×۶۴ | ۶۴×۶۴ |
| اندازه‌ی بردار نهفته، تعداد نقشه‌های ویژگی | ۱۰۰، ۶۴ | ۱۰۰، ۶۴ |
| اندازه‌ی دسته (batch) | ۶۴ | ۶۴ |
| بهینه‌ساز | Adam، نرخ یادگیری ۰٫۰۰۰۲، β = (0.5, 0.999) | متن مقاله: ۰٫۰۰۰۲؛ کد رسمی: ۰٫۰۰۲ |
| تابع هزینه | آنتروپی متقاطع دودویی، برچسب واقعی ۰٫۹ | یکسان |
| داده‌افزایی | قرینه‌سازی + چرخش ±۱۰ درجه | یکسان |
| تعداد تصاویر آموزشی | ۱۰۰، ۳۰۰، ۵۰۰، ۸۰۰، ۹۹۹ | یکسان |
| دوره‌های ارزیابی‌شده | ۳۰۰، ۵۰۰، ۸۰۰، ۱۰۰۰ | یکسان |
| تعداد تصاویر مصنوعی در هر حالت | ۸۰۰ | ۸۰۰ |

## نتایج

نتایج پس از اجرای کامل در Google Colab اضافه می‌شوند.

## نحوه‌ی اجرا

**Google Colab (پیشنهادی):** نوت‌بوک را با دکمه‌ی بالا باز کنید. از منوی *Runtime → Change runtime type* گزینه‌ی *T4 GPU* را انتخاب کنید و سپس *Run all* را بزنید. نتایج در Google Drive (پوشه‌ی `MyDrive/dcgan_hc18`) ذخیره می‌شوند. اگر اتصال Colab قطع شد، دوباره *Run all* را بزنید: اجراهای کامل‌شده تکرار نمی‌شوند و اجرای نیمه‌تمام از آخرین نقطه‌ی ذخیره‌شده ادامه پیدا می‌کند.

**Kaggle:** از مسیر *New Notebook → File → Import Notebook → GitHub* آدرس این مخزن را وارد کنید. در تنظیمات، *GPU T4* و *Internet* را روشن کنید و *Run all* را بزنید.

**دمو:** راهنمای آن در [app/README.md](app/README.md) آمده است.

## تفاوت‌ها با مقاله

- در متن مقاله نرخ یادگیری ۰٫۰۰۰۲ آمده است، اما کد رسمی از ۰٫۰۰۲ استفاده می‌کند. در اجراهای اصلی ۰٫۰۰۰۲ استفاده شد و ۰٫۰۰۲ در یک آزمایش تکمیلی بررسی می‌شود.
- وزن‌ها با مقداردهی استاندارد DCGAN، یعنی N(0, 0.02)، مقداردهی شدند. کد رسمی از N(0, 0.002) استفاده می‌کند.
- نظرسنجی از پزشک و مهندسان قابل تکرار نیست. به جای آن، یک برگه‌ی آزمون همراه با پاسخ‌نامه ساخته می‌شود.
- در کد رسمی، بازه‌ی هیستوگرام LBP بین کمترین و بیشترین کد هر تصویر است. در این مخزن، تعداد ۸ کد مورد نظر (۷، ۱۴، ۱۹، ۱۲۷، ۱۳۴، ۱۴۲، ۲۳۹ و ۲۴۷) به‌طور مستقیم شمرده می‌شود.

## ساختار مخزن

</div>

```
notebooks/dcgan_fetal_head_hc18.ipynb   full pipeline (Colab / Kaggle)
app/                                    Gradio demo (ONNX generator, CPU only)
```

<div dir="rtl">

## منابع

</div>

1. Bautista, T., Matthew, J., Kerdegari, H., Peralta, L., & Xochicale, M. (2022). Empirical Study of Quality Image Assessment for Synthesis of Fetal Head Ultrasound Imaging with DCGANs. *MIUA 2022*. arXiv:2206.01731.
2. van den Heuvel, T. L. A., de Bruijn, D., de Korte, C. L., & van Ginneken, B. (2018). Automated measurement of fetal head circumference using 2D ultrasound images. *PLoS ONE*, 13(8), e0200412.
3. Radford, A., Metz, L., & Chintala, S. (2016). Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks. *ICLR 2016*.
4. Heusel, M., Ramsauer, H., Unterthiner, T., Nessler, B., & Hochreiter, S. (2017). GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium. *NeurIPS 2017*.
