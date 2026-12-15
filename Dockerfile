FROM python:3.12-slim

WORKDIR /app
# ติดตั้ง library ก่อนก๊อปโค้ด: ถ้าแก้แค่โค้ด Docker จะใช้ layer ที่ติดตั้งไว้แล้วซ้ำ build เร็วขึ้น
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

ENV PYTHONIOENCODING=utf-8
CMD ["python", "-m", "tracker"]
