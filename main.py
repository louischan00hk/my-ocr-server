from fastapi import FastAPI, UploadFile, File
from paddleocr import PaddleOCR
import uvicorn
import shutil
import os

app = FastAPI()

# 初始化 PaddleOCR (使用 CPU, 繁體中文)
# use_gpu=False 非常重要，免費伺服器通常只有 CPU
ocr = PaddleOCR(use_angle_cls=True, lang='chinese_cht', use_gpu=False, show_log=False)

@app.get("/")
def home():
    return {"status": "PaddleOCR Service is Running"}

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):
    # 建立暫存檔
    temp_filename = f"temp_{file.filename}"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # 執行 OCR
        result = ocr.ocr(temp_filename, cls=True)
        
        # 解析結果
        parsed_text = []
        if result and result[0]:
            for line in result[0]:
                text = line[1][0]
                confidence = line[1][1]
                parsed_text.append({"text": text, "confidence": confidence})
                
        full_text = "\n".join([item['text'] for item in parsed_text])
        
        return {
            "full_text": full_text,
            "details": parsed_text
        }
    except Exception as e:
        return {"error": str(e)}
    finally:
        # 清理暫存檔
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)