# WebP 轉 JPG 圖片批次轉換工具[Vibe coding]

這是一個簡單的工具，可以將 `images/webp` 資料夾裡的所有 WebP 圖片，一鍵轉換成 JPG 格式，並自動存到 `images/jpg` 資料夾。

## 適用對象
- 完全不懂程式也能用！
- 適合需要大量圖片格式轉換的設計師、行銷人員、一般使用者。

---

## 使用步驟

### 1. 安裝 Python
- 請先安裝 [Python 3](https://www.python.org/downloads/)（建議 3.7 以上版本）。

### 2. 下載本專案
- 將本專案資料夾下載到你的電腦。

### 3. 放入 WebP 圖片
- 請將你要轉換的 `.webp` 圖片放到 `images/webp` 資料夾內。
- 範例：
	- `images/webp/你的圖片1.webp`
	- `images/webp/你的圖片2.webp`

### 4. 安裝必要套件（只需做一次）
- 開啟終端機（Terminal），切換到專案資料夾。
- 輸入：

	```sh
	python3 -m venv .venv
	source .venv/bin/activate
	pip install -r requirements.txt
	```

### 5. 執行轉換程式
- 在終端機輸入：

	```sh
	python convert_webp_to_jpg.py
	```

- 執行後，所有 JPG 圖片會自動存到 `images/jpg` 資料夾。

---

## 常見問題

- **Q: 執行時出現 `No module named 'PIL'`？**
	- 請務必先執行 `pip install -r requirements.txt`。
	- 或確認有啟用虛擬環境：`source .venv/bin/activate`

- **Q: 轉換後找不到圖片？**
	- 請確認你的 webp 圖片已放在 `images/webp` 資料夾。
	- 轉換後的 jpg 會在 `images/jpg` 資料夾。

---

## 聯絡方式
如有問題，歡迎詢~問專案作者~ (不要問我，這是AI做的，有問題自己問 AI)。

---

祝你轉檔順利！
