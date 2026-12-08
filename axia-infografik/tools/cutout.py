import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
from huggingface_hub import hf_hub_download
m = hf_hub_download("onnx-community/BiRefNet-ONNX", "onnx/model.onnx")
so = ort.SessionOptions(); so.intra_op_num_threads = 4
s = ort.InferenceSession(m, so, providers=["CPUExecutionProvider"])
inp = s.get_inputs()[0].name
for src, out in zip(sys.argv[1::2], sys.argv[2::2]):
    im = Image.open(src).convert("RGB"); W, H = im.size
    x = np.asarray(im.resize((1024, 1024), Image.BICUBIC)).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    y = s.run(None, {inp: x})[-1][0, 0]
    y = 1 / (1 + np.exp(-y)) if y.min() < 0 or y.max() > 1 else y
    a = Image.fromarray((np.clip(y, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    rgba = im.copy(); rgba.putalpha(a)
    bb = a.point(lambda v: 255 if v > 20 else 0).getbbox()
    rgba = rgba.crop(bb)
    rgba.save(out); print(out, rgba.size, flush=True)
