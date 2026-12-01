import os, sys, json, time
import fitz, cv2, numpy as np

def extract_book(pdf_path, out_root, dpi=120, quality=78):
    os.makedirs(os.path.join(out_root, "assets", "original_pages"), exist_ok=True)
    os.makedirs(os.path.join(out_root, "scripts"), exist_ok=True)
    doc = fitz.open(pdf_path)
    total = len(doc)
    t0 = time.time()
    meta = []
    for i in range(total):
        pno = i + 1
        page = doc[i]
        rect = page.rect
        w_mm = round(rect.width * 25.4 / 72.0, 2)
        h_mm = round(rect.height * 25.4 / 72.0, 2)
        out_jpg = os.path.join(out_root, "assets", "original_pages", f"page_{pno:03d}.jpg")
        if not os.path.exists(out_jpg):
            pix = page.get_pixmap(dpi=dpi)
            pix.save(out_jpg, jpg_quality=quality)

        img = cv2.imdecode(np.fromfile(out_jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
        h, w, _ = img.shape
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        sat = hsv[:, :, 1]
        val = hsv[:, :, 2]

        non_white_mask = (val < 235) | (sat > 25)
        non_white_ratio = float(non_white_mask.mean())
        is_full_bleed = non_white_ratio > 0.56

        image_regions = []
        if is_full_bleed:
            image_regions.append({
                "region_id": f"IMG_{pno:03d}_01",
                "type": "full_bleed_photo",
                "x_mm": 0.0, "y_mm": 0.0, "width_mm": w_mm, "height_mm": h_mm,
                "coverage_ratio": round(non_white_ratio, 3)
            })
        else:
            color_mask = ((sat > 35) & (val < 245)).astype(np.uint8) * 255
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (21, 21))
            closed = cv2.morphologyEx(color_mask, cv2.MORPH_CLOSE, kernel)
            contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            idx = 1
            for cnt in contours:
                x, y, cw, ch = cv2.boundingRect(cnt)
                if cw > w * 0.12 and ch > h * 0.07 and (cw * ch) > (w * h * 0.015):
                    image_regions.append({
                        "region_id": f"IMG_{pno:03d}_{idx:02d}",
                        "type": "photo_or_illustration",
                        "x_mm": round(x / w * w_mm, 2),
                        "y_mm": round(y / h * h_mm, 2),
                        "width_mm": round(cw / w * w_mm, 2),
                        "height_mm": round(ch / h * h_mm, 2),
                        "coverage_ratio": round((cw * ch) / (w * h), 3)
                    })
                    idx += 1
            image_regions.sort(key=lambda r: (r["y_mm"], r["x_mm"]))

        meta.append({
            "pdf_page": pno,
            "page_id": f"PAGE_{pno:03d}",
            "width_pt": round(rect.width, 2),
            "height_pt": round(rect.height, 2),
            "width_mm": w_mm,
            "height_mm": h_mm,
            "pixel_width": w,
            "pixel_height": h,
            "dpi": dpi,
            "image_path": f"assets/original_pages/page_{pno:03d}.jpg",
            "has_top_bar": False,
            "is_full_bleed": is_full_bleed,
            "non_white_ratio": round(non_white_ratio, 3),
            "image_regions": image_regions
        })
        if pno % 50 == 0 or pno == total:
            print(f"[{os.path.basename(out_root)}] {pno}/{total} ({time.time()-t0:.1f}s)", flush=True)

    with open(os.path.join(out_root, "scripts", "visual_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    fb = [p["pdf_page"] for p in meta if p["is_full_bleed"]]
    print(f"[{os.path.basename(out_root)}] DONE! Full-bleed pages: {fb}", flush=True)

if __name__ == "__main__":
    extract_book(sys.argv[1], sys.argv[2])
