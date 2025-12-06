# 使用輕量級的 Python 3.9
FROM python:3.9-slim

# 設定工作目錄
WORKDIR /app

# 1. 安裝系統依賴 (PaddleOCR 和 OpenCV 需要這些庫)
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libgomp1 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*

# 2. 複製 requirements 並安裝 Python 套件
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 下載 PaddleOCR 模型 (可選，這樣不用每次啟動都下載)
# 這裡執行一次空跑來觸發模型下載
RUN python -c "from paddleocr import PaddleOCR; PaddleOCR(lang='chinese_cht', use_gpu=False)"

# 3. 複製主程式
COPY main.py .

# 4. 設定啟動指令
CMD ["python", "main.py"]