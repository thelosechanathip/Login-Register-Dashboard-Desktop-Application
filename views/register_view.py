import tkinter as tk
from tkinter import messagebox
from models.user_model import User

class RegisterView:
    """
    คลาสสำหรับสร้างและจัดการหน้าจอการลงทะเบียนผู้ใช้ใหม่
    หน้าที่หลัก: รับข้อมูลผู้ใช้ใหม่ ตรวจสอบความถูกต้อง และบันทึกลงฐานข้อมูล
    """

    def __init__(self, root, show_login_callback):
        """
        ฟังก์ชันเริ่มต้น (Constructor) ของคลาส RegisterView
        
        Args:
            root (tk.Tk): หน้าต่างหลักของแอปพลิเคชัน
            show_login_callback (function): ฟังก์ชันสำหรับกลับไปหน้าล็อกอิน
        """
        self.root = root  # หน้าต่างหลักของแอปพลิเคชัน
        self.user_model = User()  # สร้างออบเจ็กต์สำหรับทำงานกับข้อมูลผู้ใช้
        self.show_login_callback = show_login_callback  # ฟังก์ชันสำหรับไปหน้าล็อกอิน
        self.setup_ui()  # เรียกฟังก์ชันตั้งค่า UI

    def setup_ui(self):
        """
        ตั้งค่า User Interface (ส่วนติดต่อผู้ใช้) สำหรับหน้าลงทะเบียน
        สร้างและจัดวาง widget ต่างๆ บนหน้าต่าง
        """
        self.clear_window()  # ล้าง widget ทั้งหมดที่มีอยู่ก่อนหน้า

        # Title - หัวข้อหน้าลงทะเบียน
        title_label = tk.Label(self.root, text="Register", font=("Arial", 16))
        title_label.pack(pady=20)  # แสดงหัวข้อและเว้นระยะห่าง 20 pixels

        # Username Field - ช่องป้อนชื่อผู้ใช้
        tk.Label(self.root, text="Username:").pack()  # ป้ายชื่อช่อง Username
        self.username_entry = tk.Entry(self.root, width=30)  # ช่องป้อนข้อความสำหรับชื่อผู้ใช้
        self.username_entry.pack(pady=5)  # แสดงช่องป้อนข้อความและเว้นระยะห่าง

        # Password Field - ช่องป้อนรหัสผ่าน
        tk.Label(self.root, text="Password:").pack()  # ป้ายชื่อช่อง Password
        self.password_entry = tk.Entry(self.root, width=30, show="*")  # ช่องป้อนรหัสผ่าน (แสดงเป็น *)
        self.password_entry.pack(pady=5)  # แสดงช่องป้อนข้อความและเว้นระยะห่าง

        # Confirm Password Field - ช่องยืนยันรหัสผ่าน
        tk.Label(self.root, text="Confirm Password:").pack()  # ป้ายชื่อช่อง Confirm Password
        self.confirm_password_entry = tk.Entry(self.root, width=30, show="*")  # ช่องยืนยันรหัสผ่าน
        self.confirm_password_entry.pack(pady=5)  # แสดงช่องป้อนข้อความและเว้นระยะห่าง

        # Register Button - ปุ่มลงทะเบียน
        register_btn = tk.Button(self.root, text="Register", command=self.register)
        register_btn.pack(pady=10)  # แสดงปุ่มและเว้นระยะห่าง

        # Login Link - ลิงก์ไปหน้าล็อกอิน
        login_label = tk.Label(self.root, 
                              text="Already have an account? Login here", 
                              fg="blue",  # สีฟ้า
                              cursor="hand2")  # เปลี่ยน cursor เป็นรูปมือเมื่อชี้
        login_label.pack(pady=10)  # แสดงลิงก์และเว้นระยะห่าง
        
        # การ绑定 event เมื่อคลิกที่ลิงก์
        login_label.bind("<Button-1>", lambda e: self.show_login_callback())

    def register(self):
        """
        ฟังก์ชันจัดการกระบวนการลงทะเบียนผู้ใช้ใหม่
        ขั้นตอนการทำงาน:
        1. รับค่าจากช่องป้อนข้อมูล
        2. ตรวจสอบความถูกต้องของข้อมูล
        3. ตรวจสอบว่าชื่อผู้ใช้ยังไม่ถูกใช้งาน
        4. บันทึกผู้ใช้ใหม่ลงฐานข้อมูล
        5. นำผู้ใช้ไปหน้าล็อกอินหากลงทะเบียนสำเร็จ
        """
        # ขั้นตอนที่ 1: รับค่าจากช่องป้อนข้อมูล
        username = self.username_entry.get()  # รับค่าชื่อผู้ใช้จากช่องป้อนข้อมูล
        password = self.password_entry.get()  # รับค่ารหัสผ่านจากช่องป้อนข้อมูล
        confirm_password = self.confirm_password_entry.get()  # รับค่ารหัสผ่านยืนยัน

        # ขั้นตอนที่ 2: ตรวจสอบความถูกต้องของข้อมูล
        
        # ตรวจสอบว่าป้อนข้อมูลครบถ้วน
        if not username or not password or not confirm_password:
            messagebox.showerror("Error", "Please fill in all fields")  # มี typo ในโค้ดเดิม "al" ควรเป็น "all"
            return  # ออกจากฟังก์ชันไม่ทำขั้นตอนต่อไป
        
        # ตรวจสอบว่ารหัสผ่านและรหัสผ่านยืนยันตรงกัน
        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match")
            return
        
        # ตรวจสอบความยาวขั้นต่ำของรหัสผ่าน
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters")
            return
        
        # ขั้นตอนที่ 3: ตรวจสอบว่าชื่อผู้ใช้ยังไม่ถูกใช้งาน
        if self.user_model.check_username_exists(username):
            messagebox.showerror("Error", "Username already exists")
            return
        
        # ขั้นตอนที่ 4: บันทึกผู้ใช้ใหม่ลงฐานข้อมูล
        if self.user_model.create_user(username, password):
            # ขั้นตอนที่ 5: หากลงทะเบียนสำเร็จ
            messagebox.showinfo("Success", "Registration successful!")
            self.show_login_callback()  # นำผู้ใช้ไปหน้าล็อกอิน
        else:
            # หากลงทะเบียนล้มเหลว
            messagebox.showerror("Error", "Registration failed")

    def clear_window(self):
        """
        ล้าง widget ทั้งหมดในหน้าต่างหลัก
        ใช้เมื่อต้องการเปลี่ยนหน้า UI หรือรีเซ็ตหน้า
        
        หมายเหตุ: มี typo ใน docstring ("widgetr" ควรเป็น "widget")
        """
        for widget in self.root.winfo_children():  # วนลูปผ่าน widget ทุกตัวในหน้าต่าง
            widget.destroy()  # ลบ widget ออก