import tkinter as tk
from tkinter import messagebox
from models.user_model import User
from datetime import datetime

class DashboardView:
    """
    คลาสสำหรับสร้างและจัดการหน้าจอ Dashboard หลังจากผู้ใช้ล็อกอินสำเร็จ
    Dashboard จะแสดงข้อมูลผู้ใช้และมีฟังก์ชันการทำงานต่างๆ
    """

    def __init__(self, root, show_login_callback, username=""):
        """
        ฟังก์ชันเริ่มต้น (Constructor) ของคลาส DashboardView
        
        Args:
            root (tk.Tk): หน้าต่างหลักของแอปพลิเคชัน
            show_login_callback (function): ฟังก์ชันที่เรียกเมื่อต้องการกลับไปหน้า Login
            username (str): ชื่อผู้ใช้ที่ล็อกอินเข้ามา
        """
        self.root = root  # หน้าต่างหลักของแอปพลิเคชัน
        self.username = username  # ชื่อผู้ใช้ที่ล็อกอิน
        self.show_login_callback = show_login_callback  # ฟังก์ชันสำหรับกลับไปหน้า Login
        self.user_model = User()  # สร้างออบเจ็กต์สำหรับทำงานกับข้อมูลผู้ใช้
        
        # พยายามดึงข้อมูลผู้ใช้จากฐานข้อมูล
        try:
            self.user_info = self.user_model.get_user_info(username)
        except Exception as e:
            print(f"Error loading user info: {e}")
            self.user_info = None  # หากเกิดข้อผิดพลาด ตั้งค่าเป็น None
            
        self.setup_ui()  # เรียกฟังก์ชันตั้งค่า UI
    
    def setup_ui(self):
        """
        ตั้งค่า User Interface (ส่วนติดต่อผู้ใช้) สำหรับ Dashboard
        สร้างและจัดวาง widget ต่างๆ บนหน้าต่าง
        """
        self.clear_window()  # ล้าง widget ทั้งหมดที่มีอยู่ก่อนหน้า
        
        # สร้าง main frame เพื่อใช้เป็น container หลักสำหรับจัดวาง widget อื่นๆ
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        # fill=tk.BOTH = ขยายตามแนวนอนและแนวตั้ง, expand=True = ขยายเมื่อหน้าต่างขยาย
        # padx, pady = ระยะห่างจากขอบ
        
        # Header Section - ส่วนหัวของ Dashboard
        header_frame = tk.Frame(main_frame, bg="lightblue", height=80)
        header_frame.pack(fill=tk.X, pady=(0, 20))  # fill=tk.X = ขยายเต็มความกว้าง
        header_frame.pack_propagate(False)  # ป้องกัน frame หดตัวตามเนื้อหา
        
        # Title - ชื่อแอปพลิเคชัน
        title_label = tk.Label(header_frame, text="Dashboard", 
                              font=("Arial", 24, "bold"), bg="lightblue")
        title_label.pack(side=tk.LEFT, padx=20, pady=20)  # จัดชิดซ้าย
        
        # Welcome Message - ข้อความต้อนรับพร้อมชื่อผู้ใช้
        welcome_label = tk.Label(header_frame, text=f"Welcome, {self.username}!", 
                                font=("Arial", 16), bg="lightblue")
        welcome_label.pack(side=tk.RIGHT, padx=20, pady=20)  # จัดชิดขวา
        
        # Content Area - พื้นที่เนื้อหาหลัก
        content_frame = tk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)  # ขยายเต็มพื้นที่ที่เหลือ
        
        # Left Sidebar - แถบด้านข้างสำหรับเมนู
        sidebar_frame = tk.LabelFrame(content_frame, text="Quick Actions", 
                                     width=200, padx=10, pady=10)
        sidebar_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))  # จัดชิดซ้าย, ขยายเต็มความสูง
        sidebar_frame.pack_propagate(False)  # รักษาความกว้างที่กำหนด
        
        # Sidebar Buttons - ปุ่มต่างๆ ในแถบด้านข้าง
        
        # ปุ่มดูโปรไฟล์
        profile_btn = tk.Button(sidebar_frame, text="View Profile", 
                               command=self.view_profile, 
                               width=15, height=2)
        profile_btn.pack(pady=5, fill=tk.X)  # fill=tk.X = ขยายเต็มความกว้าง
        
        # ปุ่มตั้งค่า
        settings_btn = tk.Button(sidebar_frame, text="Settings", 
                                command=self.open_settings,
                                width=15, height=2)
        settings_btn.pack(pady=5, fill=tk.X)
        
        # Main Content Area - พื้นที่แสดงเนื้อหาหลัก
        main_content_frame = tk.Frame(content_frame)
        main_content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)  # จัดชิดขวา, ขยายเต็มพื้นที่
        
        # User Info Frame - กรอบแสดงข้อมูลผู้ใช้
        info_frame = tk.LabelFrame(main_content_frame, text="User Information", 
                                  padx=15, pady=15)
        info_frame.pack(fill=tk.BOTH, expand=True)  # ขยายเต็มพื้นที่
        
        # Display actual user info from database - แสดงข้อมูลผู้ใช้จริงจากฐานข้อมูล
        if self.user_info:
            try:
                status = "Active" if self.user_info['active'] else "Inactive"
                created_date = self.user_info['created_at']
                
                # ตรวจสอบว่า created_date เป็น string หรือ datetime object
                if isinstance(created_date, str):
                    created_display = created_date
                else:
                    created_display = created_date.strftime("%Y-%m-%d %H:%M:%S")
                
                # ใช้ Grid layout สำหรับจัดเรียงข้อมูลให้สวยงาม
                # แสดง User ID
                tk.Label(info_frame, text="User ID:", 
                        font=("Arial", 12, "bold")).grid(row=0, column=0, 
                                                        sticky="w", pady=5)
                tk.Label(info_frame, text=self.user_info['id'], 
                        font=("Arial", 12)).grid(row=0, column=1, 
                                               sticky="w", pady=5, padx=(10, 0))
                
                # แสดง Username
                tk.Label(info_frame, text="Username:", 
                        font=("Arial", 12, "bold")).grid(row=1, column=0, 
                                                        sticky="w", pady=5)
                tk.Label(info_frame, text=self.user_info['username'], 
                        font=("Arial", 12)).grid(row=1, column=1, 
                                               sticky="w", pady=5, padx=(10, 0))
                
                # แสดง Status
                tk.Label(info_frame, text="Status:", 
                        font=("Arial", 12, "bold")).grid(row=2, column=0, 
                                                        sticky="w", pady=5)
                tk.Label(info_frame, text=status, 
                        font=("Arial", 12), 
                        fg="green" if self.user_info['active'] else "red"
                        ).grid(row=2, column=1, sticky="w", pady=5, padx=(10, 0))
                
                # แสดงวันที่สร้างบัญชี
                tk.Label(info_frame, text="Account Created:", 
                        font=("Arial", 12, "bold")).grid(row=3, column=0, 
                                                        sticky="w", pady=5)
                tk.Label(info_frame, text=created_display, 
                        font=("Arial", 12)).grid(row=3, column=1, 
                                               sticky="w", pady=5, padx=(10, 0))
                
            except Exception as e:
                # หากเกิดข้อผิดพลาดในการแสดงข้อมูล
                print(f"Error displaying user info: {e}")
                error_label = tk.Label(info_frame, 
                                     text="Error displaying user information", 
                                     font=("Arial", 12), fg="red")
                error_label.pack(anchor="w", pady=10)
        else:
            # หากไม่สามารถโหลดข้อมูลผู้ใช้ได้
            error_label = tk.Label(info_frame, 
                                 text="Error loading user information", 
                                 font=("Arial", 12), fg="red")
            error_label.pack(anchor="w", pady=10)
        
        # Footer with Logout Button - ส่วนท้ายหน้าจอพร้อมปุ่มออกจากระบบ
        footer_frame = tk.Frame(main_frame, height=50)
        footer_frame.pack(fill=tk.X, pady=(20, 0))  # ขยายเต็มความกว้าง
        footer_frame.pack_propagate(False)  # รักษาความสูงที่กำหนด
        
        # ปุ่มออกจากระบบ
        logout_btn = tk.Button(footer_frame, text="Logout", 
                              command=self.logout, 
                              bg="red", fg="white", 
                              font=("Arial", 12), width=15)
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=10)  # จัดชิดขวา

        # เพิ่มการ绑定ปุ่ม Esc เพื่อออกจาก fullscreen
        self.root.bind('<Escape>', self.toggle_fullscreen)
        
        # เพิ่มปุ่ม Exit Fullscreen ใน footer
        exit_fullscreen_btn = tk.Button(footer_frame, text="Exit Fullscreen", 
                                    command=self.toggle_fullscreen,
                                    font=("Arial", 10))
        exit_fullscreen_btn.pack(side=tk.RIGHT, padx=10, pady=10)
    
    def view_profile(self):
        """
        แสดงข้อมูลโปรไฟล์ผู้ใช้ในหน้าต่างข้อความ
        """
        if self.user_info:
            status = "Active" if self.user_info['active'] else "Inactive"
            created_date = self.user_info['created_at']
            
            if isinstance(created_date, str):
                created_display = created_date
            else:
                created_display = created_date.strftime("%Y-%m-%d %H:%M:%S")
            
            profile_text = f"""
                Username: {self.username}
                User ID: {self.user_info['id']}
                Status: {status}
                Account Created: {created_display}
            """
            
            messagebox.showinfo("Profile", profile_text)
        else:
            messagebox.showerror("Error", "Could not load profile information")
    
    def open_settings(self):
        """
        เปิดหน้าต่างตั้งค่า (ฟังก์ชันสำหรับอนาคต)
        """
        messagebox.showinfo("Settings", "Settings feature coming soon!")
    
    def toggle_fullscreen(self, event=None):
        """
        สลับโหมด fullscreen โดยการกดปุ่ม Esc หรือคลิกปุ่ม Exit Fullscreen
        """
        self.root.attributes('-fullscreen', False)

    def logout(self):
        """
        ออกจากระบบและกลับไปหน้า Login
        """
        # ยกเลิก fullscreen ก่อน logout
        self.root.attributes('-fullscreen', False)
        # ยืนยันการออกจากระบบ
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.show_login_callback()  # เรียกฟังก์ชันกลับไปหน้า Login
    
    def clear_window(self):
        """
        ล้าง widget ทั้งหมดในหน้าต่างหลัก
        ใช้เมื่อต้องการเปลี่ยนหน้า UI
        """
        for widget in self.root.winfo_children():
            widget.destroy()