import os
from PIL import Image

WEBP_DIR = 'images/webp'
JPG_DIR = 'images/jpg'

os.makedirs(JPG_DIR, exist_ok=True)

for filename in os.listdir(WEBP_DIR):
    if filename.lower().endswith('.webp'):
        webp_path = os.path.join(WEBP_DIR, filename)
        jpg_filename = os.path.splitext(filename)[0] + '.jpg'
        jpg_path = os.path.join(JPG_DIR, jpg_filename)
        with Image.open(webp_path) as img:
            rgb_img = img.convert('RGB')
            rgb_img.save(jpg_path, 'JPEG')
print('全部 webp 圖片已轉換為 jpg 並儲存到 images/jpg 資料夾。')
