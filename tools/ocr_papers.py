import os, sys, glob, traceback
from pathlib import Path
import pymupdf
import numpy as np
from PIL import Image
from multiprocessing import Pool

ROOT = Path(__file__).resolve().parent.parent
BASE = str(ROOT / "papers")
OUT = str(ROOT / "ocr")
os.makedirs(OUT, exist_ok=True)

_ocr = None
def init_worker():
    global _ocr
    from rapidocr_onnxruntime import RapidOCR
    _ocr = RapidOCR()

def ocr_page(args):
    pdf_path, page_index = args
    name = os.path.splitext(os.path.basename(pdf_path))[0]
    out_path = os.path.join(OUT, name, f"page-{page_index+1:02d}.txt")
    if os.path.exists(out_path):
        return (name, page_index, "cached")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        doc = pymupdf.open(pdf_path)
        page = doc[page_index]
        pix = page.get_pixmap(dpi=180)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        arr = np.array(img)
        result, _ = _ocr(arr)
        lines = [x[1] for x in (result or [])]
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        doc.close()
        return (name, page_index, f"{len(lines)} lines")
    except Exception as e:
        return (name, page_index, "ERROR " + repr(e))

def main():
    tasks = []
    for pdf in sorted(glob.glob(os.path.join(BASE, "*.pdf"))):
        doc = pymupdf.open(pdf)
        for i in range(doc.page_count):
            tasks.append((pdf, i))
        doc.close()
    print(f"total pages: {len(tasks)}", flush=True)
    with Pool(processes=4, initializer=init_worker) as pool:
        for i, res in enumerate(pool.imap_unordered(ocr_page, tasks), 1):
            print(i, res, flush=True)
    print("DONE", flush=True)

if __name__ == "__main__":
    main()
