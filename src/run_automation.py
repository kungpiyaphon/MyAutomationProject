import tkinter as tk
from tkinter import scrolledtext, messagebox
import pyautogui
import os
import time
import shutil
import threading # (จำเป็นต้องใช้ สำหรับงานที่ทำงานเบื้องหลัง)

# --- 1. ส่วนตั้งค่า: (เหมือนเดิม) ---
BASE_APP_DIR = r"C:\MyAutomation"
WATCH_FOLDER = os.path.join(BASE_APP_DIR, "Input")
PROCESSED_FOLDER = os.path.join(BASE_APP_DIR, "Processed")
ERROR_FOLDER = os.path.join(BASE_APP_DIR, "Error")

# --- 2. ฟังก์ชันหลัก: จำลองการทำงานอัตโนมัติ (เหมือนเดิม) ---
def run_automation_simulation(file_path, log_callback):
    """
    ฟังก์ชันจำลองการใช้ PyAutoGUI
    (log_callback คือฟังก์ชันที่เราจะส่งข้อความกลับไปแสดงใน UI)
    """
    log_callback(f"--- เริ่มกระบวนการ Automation สำหรับ: {os.path.basename(file_path)} ---")
    
    try:
        # 1. เปิด Notepad
        pyautogui.press('win')
        time.sleep(0.5)
        pyautogui.write('Notepad')
        time.sleep(0.5)
        pyautogui.press('enter')
        time.sleep(1)

        # 2. พิมพ์ข้อความ
        pyautogui.write(f"I am processing the file: {os.path.basename(file_path)}\n")
        pyautogui.write(f"This is an automated task.\n")
        time.sleep(1)

        # 3. ปิด Notepad
        pyautogui.hotkey('alt', 'f4')
        time.sleep(0.5)
        pyautogui.press('n') # กด 'n' เพื่อ Don't Save

        log_callback("--- Automation สำเร็จ ---")
        return True
    
    except Exception as e:
        log_callback(f"!!! Automation ล้มเหลว: {e}")
        return False

# --- 3. ฟังก์ชันสร้างโฟลเดอร์ (แก้ไขเล็กน้อย) ---
def create_required_folders(log_callback):
    """ ตรวจสอบและสร้างโฟลเดอร์หากยังไม่มี """
    log_callback("กำลังตรวจสอบโฟลเดอร์ที่จำเป็น...")
    try:
        for folder in [WATCH_FOLDER, PROCESSED_FOLDER, ERROR_FOLDER]:
            if not os.path.exists(folder):
                os.makedirs(folder)
                log_callback(f"สร้างโฟลเดอร์: {folder}")
        log_callback("โฟลเดอร์ทั้งหมดพร้อมใช้งาน")
        return True
    except Exception as e:
        log_callback(f"!! ไม่สามารถสร้างโฟลเดอร์ {folder}: {e}")
        messagebox.showerror("ข้อผิดพลาด", f"ไม่สามารถสร้างโฟลเดอร์ที่ {folder}\nโปรดตรวจสอบสิทธิ์ (Permission)")
        return False

# --- 4. ส่วนของ UI (เขียนใหม่ด้วย Tkinter) ---

class App:
    def __init__(self, root):
        self.root = root
        root.title("Automation Log")
        root.geometry("600x400") # กำหนดขนาดหน้าต่าง

        # สร้าง Label
        self.label_title = tk.Label(root, text="โปรแกรม Automation เฝ้าดูโฟลเดอร์", font=("Helvetica", 15))
        self.label_title.pack(pady=5) # pady คือระยะห่างแนวตั้ง
        
        self.label_watch = tk.Label(root, text=f"กำลังเฝ้าดูที่: {WATCH_FOLDER}")
        self.label_watch.pack(pady=5)

        # สร้างกล่อง Log (แบบมี scrollbar)
        self.log_widget = scrolledtext.ScrolledText(root, width=70, height=15)
        self.log_widget.pack(padx=10, pady=10)

        # สร้างปุ่มปิด
        self.close_button = tk.Button(root, text="ปิดโปรแกรม", command=self.close_app, bg="red", fg="white")
        self.close_button.pack(pady=10)

        self.running = True # ตัวแปรควบคุมการทำงานของ loop

        # 5. เริ่มต้นการทำงาน
        # ตรวจสอบโฟลเดอร์
        if not create_required_folders(self.log_message):
            root.quit() # ปิดเลยถ้าสร้างโฟลเดอร์ไม่ได้
        
        # 6. เริ่ม Loop การเฝ้าดูโฟลเดอร์
        # (เราต้องรันใน "Thread" แยก เพื่อไม่ให้ UI ค้าง)
        self.watch_thread = threading.Thread(target=self.watch_folder_loop, daemon=True)
        self.watch_thread.start()

    def log_message(self, message):
        """ ฟังก์ชันสำหรับส่งข้อความไปแสดงในกล่อง Log (แบบ Thread-safe) """
        if self.running:
            # เพิ่มข้อความ
            self.log_widget.insert(tk.END, message + "\n")
            # เลื่อน Scrollbar ลงล่างสุด
            self.log_widget.see(tk.END)
            # อัปเดต UI
            self.root.update_idletasks()

    def close_app(self):
        """ เมื่อกดปุ่มปิด """
        self.log_message("...กำลังปิดโปรแกรม...")
        self.running = False # บอกให้ Loop หยุดทำงาน
        self.root.destroy() # ปิดหน้าต่าง UI

    def watch_folder_loop(self):
        """
        นี่คือ Loop หลักที่จะทำงานเบื้องหลัง (ใน Thread แยก)
        """
        while self.running:
            try:
                files = os.listdir(WATCH_FOLDER)
                excel_files = [f for f in files if f.endswith(('.xlsx', '.xls'))]

                if not excel_files:
                    time.sleep(5) # รอ 5 วินาที ถ้าไม่เจอไฟล์
                    continue

                # ถ้าเจอไฟล์
                for filename in excel_files:
                    if not self.running: break # ตรวจสอบอีกครั้งเผื่อผู้ใช้กดปิด
                    
                    file_path = os.path.join(WATCH_FOLDER, filename)
                    self.log_message(f"\nพบไฟล์ใหม่: {filename}")
                    
                    # เรียกใช้ Automation
                    success = run_automation_simulation(file_path, self.log_message)
                    
                    # ย้ายไฟล์
                    if success:
                        target_path = os.path.join(PROCESSED_FOLDER, filename)
                        shutil.move(file_path, target_path)
                        self.log_message(f"ย้ายไฟล์ไปยัง: {PROCESSED_FOLDER}")
                    else:
                        target_path = os.path.join(ERROR_FOLDER, filename)
                        shutil.move(file_path, target_path)
                        self.log_message(f"ย้ายไฟล์ (มีปัญหา) ไปยัง: {ERROR_FOLDER}")
            
            except FileNotFoundError:
                self.log_message(f"!! ข้อผิดพลาด: ไม่พบโฟลเดอร์ {WATCH_FOLDER}, กำลังลองใหม่...")
                time.sleep(5)
            except Exception as e:
                self.log_message(f"!! เกิดข้อผิดพลาดใน Loop: {e}")
                time.sleep(5)

# --- 7. สั่งให้โปรแกรมเริ่มทำงาน ---
if __name__ == "__main__":
    main_window = tk.Tk()
    app = App(main_window)
    main_window.mainloop() # รันหน้าต่าง UI