#!/usr/bin/env python3
"""Kiểm tra Data/recipes.json trước khi merge (chạy local hoặc trong GitHub Actions).
Dùng: python3 scripts/validate_recipes.py [đường_dẫn_json]"""
import json, sys

REGIONS = {"bac", "trung", "nam", "toan_quoc"}
CATEGORIES = {"mon_nuoc", "com", "mon_man", "canh", "xao", "chay", "an_vat", "trang_mieng"}
MEALS = {"sang", "trua", "chieu", "toi"}
WEATHER = {"lanh", "mat", "am", "nong", "mua"}
OPEN_LICENSES = ("CC0", "PUBLIC DOMAIN", "PD", "CC BY", "CC-BY", "UNSPLASH LICENSE", "PEXELS LICENSE", "OWN")

def main(path):
    data = json.load(open(path, encoding="utf-8"))
    errors = []
    if not isinstance(data.get("version"), int) or data["version"] < 1:
        errors.append("version phải là số nguyên >= 1 (tăng mỗi lần cập nhật)")
    seen = set()
    for i, r in enumerate(data.get("recipes", [])):
        rid = r.get("id") or f"#{i}"
        def err(msg): errors.append(f"[{rid}] {msg}")
        if not r.get("id"): err("thiếu id")
        elif rid in seen: err("trùng id")
        seen.add(rid)
        if not r.get("name"): err("thiếu name")
        if r.get("region") not in REGIONS: err(f"region không hợp lệ: {r.get('region')}")
        if r.get("category") not in CATEGORIES: err(f"category không hợp lệ: {r.get('category')}")
        if not r.get("mealTimes") or not set(r["mealTimes"]) <= MEALS: err("mealTimes rỗng hoặc sai")
        if not r.get("weather") or not set(r["weather"]) <= WEATHER: err("weather rỗng hoặc sai")
        if len(r.get("ingredients", [])) < 2: err("cần >= 2 nguyên liệu")
        if len(r.get("steps", [])) < 3: err("cần >= 3 bước")
        img = r.get("image")
        if img is not None:
            if not str(img.get("url", "")).startswith("https://"): err("image.url phải là https")
            lic = str(img.get("license", "")).upper()
            if not lic.startswith(OPEN_LICENSES): err(f"image.license phải là giấy phép mở, đang là '{img.get('license')}'")
            if lic.startswith(("CC BY", "CC-BY")) and not img.get("author"): err("ảnh CC BY bắt buộc ghi author")
            if not img.get("source"): err("ảnh phải có source (trang gốc của ảnh)")
    count = len(data.get("recipes", []))
    if errors:
        print("\n".join(errors)); print(f"\n❌ {len(errors)} lỗi / {count} món"); sys.exit(1)
    print(f"✅ Hợp lệ: {count} món, version {data['version']}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "Data/recipes.json")
