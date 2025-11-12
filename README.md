# 🤖 Excel Automation Watcher

โปรเจกต์นี้เป็นโปรแกรมอัตโนมัติที่สร้างด้วย **Python** เพื่อเฝ้าดูโฟลเดอร์ (Input) สำหรับไฟล์ **Excel** ที่เข้ามาใหม่ เมื่อตรวจพบไฟล์ โปรแกรมจะจำลองการทำงานอัตโนมัติ (ด้วย `pyautogui`) เพื่อนำข้อมูลไปกรอกในโปรแกรมอื่น

โปรแกรมนี้มาพร้อมกับหน้าต่าง GUI (สร้างด้วย `Tkinter`) เพื่อแสดง Log การทำงานแบบเรียลไทม์

---

## 🌟 คุณสมบัติหลัก (Features)

* **Folder Watching**: เฝ้าดูโฟลเดอร์ Input อย่างต่อเนื่อง
* **Automation**: ใช้ `pyautogui` เพื่อจำลองการเปิดโปรแกรมและกรอกข้อมูล
* **Real-time Log**: มีหน้าต่าง GUI (สร้างด้วย `Tkinter`) แสดงสถานะการทำงาน
* **File Management**: ย้ายไฟล์ที่ประมวลผลแล้วไปที่โฟลเดอร์ Processed หรือ Error

---

## 📂 โครงสร้างโปรเจกต์ (Project Structure)

```
MyAutomationProject/
│
├── 📂 src/
│   └── run_automation.py     # สคริปต์หลักของโปรแกรม
│
├── 📂 icons/
│   └── app_icon.ico          # ไอคอนสำหรับ .exe และ Installer
│
├── .gitignore                # (ไฟล์นี้ คุณควรเพิ่มเอง)
└── README.md                 # ไฟล์นี้
```

> หมายเหตุ: ไฟล์ Installer `installer_script.iss` ยังไม่ได้เพิ่มในขั้นตอนนี้

---

## 🛠️ การติดตั้งและใช้งาน (Installation & Usage)

### 📋 ข้อกำหนดเบื้องต้น

* Python 3.x

### 1. ติดตั้ง Library ที่จำเป็น

```bash
# pyautogui สำหรับการทำงานอัตโนมัติ
pip install pyautogui
```

> `Tkinter` เป็น Library มาตรฐานที่ติดมากับ Python อยู่แล้ว ไม่ต้องติดตั้งเพิ่ม

### 2. สร้างโฟลเดอร์สำหรับโปรแกรม

โปรแกรมนี้ถูกตั้งค่าให้ทำงานกับโฟลเดอร์ที่ `C:\MyAutomation`
คุณต้องสร้างโฟลเดอร์เหล่านี้ด้วยตนเองก่อน:

```
C:\MyAutomation\Input
C:\MyAutomation\Processed
C:\MyAutomation\Error
```

### 3. รันโปรแกรม (ทดสอบ)

```bash
python src/run_automation.py
```

---

## 🚀 การสร้างไฟล์ .exe (Deployment)

คุณสามารถแปลงสคริปต์นี้เป็นไฟล์ `.exe` ที่ทำงานได้ด้วยตัวเองโดยใช้ **PyInstaller**

### ติดตั้ง PyInstaller

```bash
pip install pyinstaller
```

### รันคำสั่ง Build (จากโฟลเดอร์หลัก)

```bash
pyinstaller --onefile --windowed --icon="icons\app_icon.ico" "src\run_automation.py"
```

* `--onefile`: รวมทุกอย่างเป็นไฟล์เดียว
* `--windowed`: ซ่อนหน้าต่าง Console สีดำ (เพราะเรามี GUI ของ Tkinter แล้ว)

ไฟล์ `.exe` ที่เสร็จแล้วจะอยู่ในโฟลเดอร์ `dist/`

---
