import tkinter as tk
from views.login_view import LoginView
from views.register_view import RegisterView
from views.dashboard_view import DashboardView

class Application:
    """
    คลาสหลักของแอปพลิเคชันระบบล็อกอิน
    หน้าที่หลัก: จัดการหน้าต่างหลักและควบคุมการเปลี่ยนระหว่างหน้าต่างๆ
    """

    def __init__(self):
        """
        ฟังก์ชันเริ่มต้น (Constructor) ของคลาส Application
        ทำงานเมื่อเริ่มต้นแอปพลิเคชัน
        """
        # สร้างหน้าต่างหลักของแอปพลิเคชัน
        self.root = tk.Tk()
        self.root.title("Login System")  # ตั้งชื่อหน้าต่าง
        
        # ตั้งค่าขนาดเริ่มต้นสำหรับหน้า Login/Register
        self.root.geometry("500x400")  # กว้าง 500 pixels, สูง 400 pixels
        self.root.resizable(True, True)  # อนุญาตให้ปรับขนาดหน้าต่างได้
        
        # ตัวแปรเก็บข้อมูลผู้ใช้ที่ล็อกอิน
        self.current_user = None  # เริ่มต้นไม่มีผู้ใช้ล็อกอิน
        
        # เริ่มต้นด้วยหน้า Login
        self.show_login()
    
    def show_login(self):
        """
        แสดงหน้าจอการล็อกอิน
        เรียกใช้เมื่อต้องการไปยังหน้าล็อกอิน (เริ่มต้นแอปหรือหลังล็อกเอ้าท์)
        """
        self.current_user = None  # รีเซ็ตข้อมูลผู้ใช้
        # ตั้งค่าขนาดหน้าต่างสำหรับ Login
        self.root.geometry("500x400")  # กำหนดขนาดคงที่สำหรับหน้า Login
        self.root.resizable(False, False)  # ไม่อนุญาตให้ปรับขนาดหน้าต่าง
        
        # สร้างออบเจ็กต์ LoginView และส่งผ่านฟังก์ชัน callback
        LoginView(self.root, self.show_register, self.show_dashboard)
    
    def show_register(self):
        """
        แสดงหน้าจอการลงทะเบียน
        เรียกใช้เมื่อผู้ใช้คลิกลิงก์ "Register" ในหน้าล็อกอิน
        """
        # ตั้งค่าขนาดหน้าต่างสำหรับ Register (เหมือนกับ Login)
        self.root.geometry("500x400")
        self.root.resizable(False, False)  # ไม่อนุญาตให้ปรับขนาด
        
        # สร้างออบเจ็กต์ RegisterView และส่งผ่านฟังก์ชัน callback
        RegisterView(self.root, self.show_login)
    
    def show_dashboard(self, username):
        """
        แสดงหน้าจอ Dashboard หลังล็อกอินสำเร็จ
        เรียกใช้เมื่อล็อกอินสำเร็จและต้องการไปยังหน้าหลักของแอป
        
        Args:
            username (str): ชื่อผู้ใช้ที่ล็อกอินสำเร็จ
        """
        self.current_user = username  # เก็บชื่อผู้ใช้ที่ล็อกอิน
        
        # ตั้งค่าให้เต็มหน้าจอแบบเต็มรูปแบบ
        self.root.attributes('-fullscreen', True)  # เปิดโหมดเต็มหน้าจอ
        
        # สร้างออบเจ็กต์ DashboardView และส่งผ่านข้อมูลผู้ใช้
        DashboardView(self.root, self.show_login, username)
    
    def run(self):
        """
        เริ่มต้นการทำงานของแอปพลิเคชัน
        ฟังก์ชันนี้จะเริ่ม loop หลักของ Tkinter เพื่อรอรับ event ต่างๆ
        """
        self.root.mainloop()  # เริ่มต้น event loop ของ Tkinter

# ตรวจสอบว่าไฟล์นี้ถูกเรียกใช้งานโดยตรง (ไม่ใช่ถูก import)
if __name__ == "__main__":
    app = Application()  # สร้างออบเจ็กต์ Application
    app.run()  # เริ่มต้นการทำงานแอปพลิเคชัน