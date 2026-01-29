# FastAPI + Docker (Dev Guide)

README này tổng hợp các lệnh Docker cơ bản để build image, chạy container và dev theo Cách mount code + auto reload cho FastAPI.


1. Yêu cầu môi trường

* Docker đã được cài đặt
* Project FastAPI có file `main.py`

Ví dụ cấu trúc:

```
project/
├── main.py
├── requirements.txt
└── Dockerfile
```

---

2. Dockerfile (dùng cho DEV)

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

 `--reload` giúp FastAPI tự restart khi code thay đổi (chỉ dùng dev).

---

3. Build Docker Image

```bash
docker build -t fastapi-ml .
```

Giải thích:

* `-t fastapi-ml`: đặt tên image
* `.`: build từ thư mục hiện tại

---

4. Chạy Container – Cách A

Mount source code + auto reload

Windows (PowerShell / CMD):

```bash
docker run -d \ -p 8000:8000 \ -v %cd%:/app \ --name fastapi-ml-container \ fastapi-ml
```

macOS / Linux:

```bash
docker run -d \ -p 8000:8000 \ -v $(pwd):/app \ --name fastapi-ml-container \ fastapi-ml
```

Giải thích:

* `-p 8000:8000`: map port máy host ↔ container
* `-v ...:/app`: mount code bên ngoài vào container
* `--name`: đặt tên container

Sửa code → FastAPI reload ngay, không cần build lại image**

---

5. Truy cập API & Docs

* API: [http://localhost:8000](http://localhost:8000)
* Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

6. Các lệnh Docker thường dùng

| Mục đích                | Lệnh                                  |
| ----------------------- | ------------------------------------- |
| Xem container đang chạy | `docker ps`                           |
| Xem tất cả container    | `docker ps -a`                        |
| Xem log realtime        | `docker logs -f fastapi-ml-container` |
| Dừng container          | `docker stop fastapi-ml-container`    |
| Start lại container     | `docker start fastapi-ml-container`   |
| Restart container       | `docker restart fastapi-ml-container` |
| Xóa container           | `docker rm fastapi-ml-container`      |
| Xóa image               | `docker rmi fastapi-ml`               |

---

7. Khi nào cần build lại image?

Build lại khi:

* Thay đổi `requirements.txt`
* Thay đổi Dockerfile
* Chuẩn bị deploy production

KHÔNG cần build lại khi:

* Chỉ sửa code Python (đã mount volume)

---

8. Lệnh nhanh (copy & dùng)

```bash
# Build
docker build -t fastapi-ml .

# Run (DEV)
docker run -d -p 8000:8000 -v %cd%:/app --name fastapi-ml-container fastapi-ml

# Logs
docker logs -f fastapi-ml-container

# Stop & remove
docker stop fastapi-ml-container && docker rm fastapi-ml-container
```

---

9. Ghi chú quan trọng

 Không dùng `--reload` cho production
 Production nên dùng Gunicorn + Uvicorn workers
 Không mount volume khi deploy server thật

---
