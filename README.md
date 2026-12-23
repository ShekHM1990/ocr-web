# ocr-web

# 1. 安装依赖
pip install -r requirements.txt

# 2. 拉取 Qwen4 模型（需已安装 Ollama）
ollama pull qwen4

# 3. 启动 Ollama 服务（若未运行）
ollama serve

# 4. 启动 Web 服务
uvicorn app:app --reload --port 8000