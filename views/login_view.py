import tkinter as tk
from tkinter import messagebox
from models.user_model import User

class LoginView:
    """
    คลาสสำหรับสร้างและจัดการหน้าจอการล็อกอิน
    หน้าที่หลัก: รับข้อมูลผู้ใช้ ตรวจสอบความถูกต้อง และนำผู้ใช้ไปยัง Dashboard
    """

    def __init__(self, root, show_register_callback, show_dashboard_callback):
        """
        ฟังก์ชันเริ่มต้น (Constructor) ของคลาส LoginView
        
        Args:
            root (tk.Tk): หน้าต่างหลักของแอปพลิเคชัน
            show_register_callback (function): ฟังก์ชันสำหรับไปยังหน้าลงทะเบียน
            show_dashboard_callback (function): ฟังก์ชันสำหรับไปยัง Dashboard หลังล็อกอินสำเร็จ
        """
        self.root = root  # หน้าต่างหลักของแอปพลิเคชัน
        self.user_model = User()  # สร้างออบเจ็กต์สำหรับทำงานกับข้อมูลผู้ใช้
        self.show_register_callback = show_register_callback  # ฟังก์ชันสำหรับไปหน้าลงทะเบียน
        self.show_dashboard_callback = show_dashboard_callback  # ฟังก์ชันสำหรับไปหน้า Dashboard
        self.setup_ui()  # เรียกฟังก์ชันตั้งค่า UI

    def setup_ui(self):
        """
        ตั้งค่า User Interface (ส่วนติดต่อผู้ใช้) สำหรับหน้าล็อกอิน
        สร้างและจัดวาง widget ต่างๆ บนหน้าต่าง
        """
        self.clear_window()  # ล้าง widget ทั้งหมดที่มีอยู่ก่อนหน้า

        # Title - หัวข้อหน้าล็อกอิน
        title_label = tk.Label(self.root, text="Login", font=("Arial", 16))
        title_label.pack(pady=20)  # แสดงหัวข้อและเว้นระยะห่าง 20 pixels

        # Username Field - ช่องป้อนชื่อผู้ใช้
        tk.Label(self.root, text="Username:").pack()  # ป้ายชื่อช่อง Username
        self.username_entry = tk.Entry(self.root, width=30)  # ช่องป้อนข้อความสำหรับชื่อผู้ใช้
        self.username_entry.pack(pady=5)  # แสดงช่องป้อนข้อความและเว้นระยะห่าง

        # Password Field - ช่องป้อนรหัสผ่าน
        tk.Label(self.root, text="Password:").pack()  # ป้ายชื่อช่อง Password
        self.password_entry = tk.Entry(self.root, width=30, show="*")  # ช่องป้อนรหัสผ่าน (แสดงเป็น *)
        self.password_entry.pack(pady=5)  # แสดงช่องป้อนข้อความและเว้นระยะห่าง

        # Login Button - ปุ่มล็อกอิน
        login_btn = tk.Button(self.root, text="Login", command=self.login)
        login_btn.pack(pady=10)  # แสดงปุ่มและเว้นระยะห่าง

        # Register Link - ลิงก์ไปหน้าลงทะเบียน
        register_label = tk.Label(self.root, 
                                text="Don't have an account? Register here", 
                                fg="blue",  # สีฟ้า
                                cursor="hand2")  # เปลี่ยน cursor เป็นรูปมือเมื่อชี้
        register_label.pack(pady=10)  # แสดงลิงก์และเว้นระยะห่าง
        
        # การ绑定 event เมื่อคลิกที่ลิงก์
        register_label.bind("<Button-1>", lambda e: self.show_register_callback())

    def login(self):
        """
        ฟังก์ชันจัดการกระบวนการล็อกอิน
        ขั้นตอน:
        1. รับค่าจากช่องป้อนข้อมูล
        2. ตรวจสอบว่าป้อนข้อมูลครบถ้วน
        3. ตรวจสอบความถูกต้องของชื่อผู้ใช้และรหัสผ่าน
        4. นำผู้ใช้ไปยัง Dashboard หากล็อกอินสำเร็จ
        """
        # ขั้นตอนที่ 1: รับค่าจากช่องป้อนข้อมูล
        username = self.username_entry.get()  # รับค่าชื่อผู้ใช้จากช่องป้อนข้อมูล
        password = self.password_entry.get()  # รับค่ารหัสผ่านจากช่องป้อนข้อมูล

        # ขั้นตอนที่ 2: ตรวจสอบว่าป้อนข้อมูลครบถ้วน
        if not username or not password:
            # แสดงข้อความ error หากมีช่องว่าง
            messagebox.showerror("Error", "Please fill in all fields")
            return  # ออกจากฟังก์ชันไม่ทำขั้นตอนต่อไป
        
        # ขั้นตอนที่ 3: ตรวจสอบความถูกต้องของชื่อผู้ใช้และรหัสผ่าน
        if self.user_model.authenticate_user(username, password):
            # หากล็อกอินสำเร็จ
            messagebox.showinfo("Success", "Login successful!")
            
            # ขั้นตอนที่ 4: นำผู้ใช้ไปยัง Dashboard
            self.show_dashboard_callback(username)
        else:
            # หากล็อกอินล้มเหลว (ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง)
            messagebox.showerror("Error", "Invalid username or password")

    def clear_window(self):
        """
        ล้าง widget ทั้งหมดในหน้าต่างหลัก
        ใช้เมื่อต้องการเปลี่ยนหน้า UI หรือรีเซ็ตหน้า
        """
        for widget in self.root.winfo_children():  # วนลูปผ่าน widget ทุกตัวในหน้าต่าง
            widget.destroy()  # ลบ widget ออก