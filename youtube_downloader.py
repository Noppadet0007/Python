import tkinter as tk
from tkinter import messagebox
import subprocess

def download_video():
    url = enter.get()
    if not url:
        messagebox.showwarning("คำเตือน", "กรุณาใส่ลิ้งก์วิดีโอ YouTube")
        return
    try:
        subprocess.run(['yt-dlp', url], check=True)
        messagebox.showinfo("สำเร็จ", "ดาวน์โหลดวิดีโอสำเร็จ")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("ข้อผิดพลาด", f"เกิดข้อผิดพลาดในการดาวน์โหลด:\n{e}")

app = tk.Tk()
app.title("YouTube Video Downloader")
app.geometry("400x200")  # ✅ ใช้ x เล็ก
app.config(bg="#f0f0f0")

tk.Label(app, text="ลิ้งก์วิดีโอ YouTube", font=("Helvetica", 10), bg="#f0f0f0").pack(pady=10)
enter = tk.Entry(app, width=45, font=("Helvetica", 12))  # ✅ แก้จาก Enter เป็น Entry
enter.pack(pady=5)  # ✅ ต้องมี pack()

tk.Button(app, text="ดาวน์โหลดวิดีโอ", command=download_video,
          bg="#007bff", fg="white", font=("Helvetica", 12)).pack(pady=20)

app.mainloop()