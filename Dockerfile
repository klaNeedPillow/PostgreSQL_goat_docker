FROM python:3.12-slim

# 1. สร้างโฟลเดอร์สำหรับเก็บโค้ด
RUN mkdir -p /src

# 2. ก๊อปปี้ไฟล์ทั้งหมด (รวมถึง requirements.txt) เข้าไป
COPY . /src

# 3. ตั้งค่าที่อยู่ที่เราจะทำงาน (ถ้า manage.py อยู่ในโฟลเดอร์ย่อย src)
WORKDIR /src/src 

# 4. สร้าง virtualenv (สร้างไว้ที่ชั้นนอกสุดคือ /virtualenv จะได้หาง่ายๆ)
RUN python -m venv /virtualenv

# 5. ติดตั้ง dependencies 
# สังเกตว่าถ้า WORKDIR เราอยู่ที่ /src/src แต่ไฟล์ requirements.txt อยู่ที่ /src 
# เราต้องระบุ path ถอยหลังกลับไปหนึ่งชั้นแบบนี้ครับ
RUN /virtualenv/bin/pip install -r ../requirements.txt

# 6. สั่งรันแอป
CMD ["/virtualenv/bin/python", "manage.py", "runserver", "0.0.0.0:8000"]
