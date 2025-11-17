import uuid
from database.db_connection import DatabaseConnection
from utils.password_utils import hash_password, verify_password

class User:
    """
    คลาสสำหรับจัดการข้อมูลผู้ใช้ในระบบ
    ประกอบด้วยฟังก์ชันสำหรับการลงทะเบียน, ล็อกอิน, และจัดการข้อมูลผู้ใช้
    """

    def __init__(self):
        """
        ฟังก์ชันเริ่มต้น (Constructor) ของคลาส User
        ทำงานเมื่อสร้างออบเจ็กต์ใหม่จากคลาสนี้
        
        Attributes:
            db (DatabaseConnection): ออบเจ็กต์สำหรับจัดการการเชื่อมต่อฐานข้อมูล
        """
        # สร้างออบเจ็กต์ DatabaseConnection สำหรับใช้งานฐานข้อมูล
        self.db = DatabaseConnection()

    def create_user(self, username: str, password: str) -> bool:
        """
        สร้างผู้ใช้ใหม่ในระบบและบันทึกลงฐานข้อมูล
        
        ขั้นตอนการทำงาน:
        1. เชื่อมต่อฐานข้อมูล
        2. สร้าง ID ผู้ใช้แบบสุ่มด้วย UUID
        3. แฮชรหัสผ่านเพื่อความปลอดภัย
        4. บันทึกข้อมูลผู้ใช้ใหม่ลงฐานข้อมูล
        
        Args:
            username (str): ชื่อผู้ใช้ที่ต้องการสร้าง
            password (str): รหัสผ่านของผู้ใช้
            
        Returns:
            bool: True หากสร้างผู้ใช้สำเร็จ, False หากสร้างไม่สำเร็จ
            
        Example:
            user = User()
            success = user.create_user("john_doe", "password123")
            if success:
                print("สร้างผู้ใช้สำเร็จ")
            else:
                print("สร้างผู้ใช้ล้มเหลว")
        """
        # ขั้นตอนที่ 1: เชื่อมต่อฐานข้อมูล
        connection = self.db.get_connection()
        if not connection:
            return False  # หากเชื่อมต่อฐานข้อมูลล้มเหลว
        
        try:
            # ขั้นตอนที่ 2: สร้าง Cursor สำหรับ execute คำสั่ง SQL
            cursor = connection.cursor()
            
            # ขั้นตอนที่ 3: สร้าง ID ผู้ใช้แบบสุ่มที่ไม่ซ้ำกัน
            user_id = str(uuid.uuid4())  # สร้าง UUID และแปลงเป็น string
            
            # ขั้นตอนที่ 4: แฮชรหัสผ่านก่อนบันทึกลงฐานข้อมูล
            hashed_password = hash_password(password)

            # ขั้นตอนที่ 5: เตรียมคำสั่ง SQL สำหรับเพิ่มผู้ใช้ใหม่
            query = """
                INSERT INTO users (id, username, password)
                VALUES (%s, %s, %s)
            """
            
            # ขั้นตอนที่ 6: Execute คำสั่ง SQL ด้วย parameterized query
            cursor.execute(query, (user_id, username, hashed_password))
            
            # ขั้นตอนที่ 7: Commit การเปลี่ยนแปลงเพื่อบันทึกข้อมูลถาวร
            connection.commit()
            
            # ขั้นตอนที่ 8: คืนค่า True แสดงว่าสำเร็จ
            return True
            
        except Exception as e:
            # หากเกิด error ระหว่างกระบวนการ ให้พิมพ์ error และคืนค่า False
            print(f"Error creating user: {e}")
            return False
        finally:
            # ขั้นตอนสุดท้าย: ปิดการเชื่อมต่อฐานข้อมูลไม่ว่าจะสำเร็จหรือล้มเหลว
            if connection.is_connected():
                cursor.close()
                connection.close()

    def authenticate_user(self, username: str, password: str) -> bool:
        """
        ตรวจสอบการล็อกอินโดย比对ชื่อผู้ใช้และรหัสผ่าน
        
        ขั้นตอนการทำงาน:
        1. เชื่อมต่อฐานข้อมูล
        2. ค้นหาผู้ใช้โดยชื่อผู้ใช้และสถานะ active
        3. 比对รหัสผ่านที่ผู้ใช้ป้อนกับรหัสผ่านแฮชในฐานข้อมูล
        4. คืนค่าผลการยืนยันตัวตน
        
        Args:
            username (str): ชื่อผู้ใช้ที่ต้องการล็อกอิน
            password (str): รหัสผ่านที่ผู้ใช้ป้อน
            
        Returns:
            bool: True หากยืนยันตัวตนสำเร็จ, False หากไม่สำเร็จ
            
        Example:
            user = User()
            is_authenticated = user.authenticate_user("john_doe", "password123")
            if is_authenticated:
                print("ล็อกอินสำเร็จ")
            else:
                print("ล็อกอินล้มเหลว")
        """
        # ขั้นตอนที่ 1: เชื่อมต่อฐานข้อมูล
        connection = self.db.get_connection()
        if not connection:
            return False
        
        try:
            # ขั้นตอนที่ 2: สร้าง Cursor แบบ dictionary เพื่อให้ได้ผลลัพธ์เป็น dictionary
            cursor = connection.cursor(dictionary=True)
            
            # ขั้นตอนที่ 3: ค้นหาผู้ใช้ที่ active ด้วยชื่อผู้ใช้
            query = "SELECT password FROM users WHERE username = %s AND active = TRUE"
            cursor.execute(query, (username,))
            
            # ขั้นตอนที่ 4: ดึงผลลัพธ์ (จะมีเพียง 1 record หรือ None)
            result = cursor.fetchone()

            # ขั้นตอนที่ 5: 比对รหัสผ่าน
            if result and verify_password(password, result['password']):
                return True  # รหัสผ่านถูกต้อง
            return False     # ไม่พบผู้ใช้หรือรหัสผ่านไม่ถูกต้อง
            
        except Exception as e:
            print(f"Authentication error: {e}")
            return False
        finally:
            # ปิดการเชื่อมต่อเสมอ
            if connection.is_connected():
                cursor.close()
                connection.close()

    def check_username_exists(self, username: str) -> bool:
        """
        ตรวจสอบว่ามีชื่อผู้ใช้นี้อยู่ในระบบแล้วหรือไม่
        
        ใช้สำหรับป้องกันการสร้างผู้ใช้ซ้ำในการลงทะเบียน
        
        Args:
            username (str): ชื่อผู้ใช้ที่ต้องการตรวจสอบ
            
        Returns:
            bool: True หากมีชื่อผู้ใช้นี้อยู่แล้ว, False หากไม่มี
            
        Example:
            user = User()
            exists = user.check_username_exists("john_doe")
            if exists:
                print("ชื่อผู้ใช้นี้มีอยู่แล้ว")
            else:
                print("ชื่อผู้ใช้นี้ยังไม่มีในระบบ")
        """
        connection = self.db.get_connection()
        if not connection:
            return False
        
        try:
            # พิมพ์ชื่อผู้ใช้ที่กำลังตรวจสอบ (สำหรับ debug)
            print(username)
            
            # สร้าง Cursor และ execute คำสั่งค้นหา
            cursor = connection.cursor()
            query = "SELECT id FROM users WHERE username = %s"
            cursor.execute(query, (username,))
            
            # ดึงผลลัพธ์
            result = cursor.fetchone()
            
            # คืนค่า True หากพบ record (result ไม่ใช่ None)
            return result is not None
        
        except Exception as e:
            print(f"Error checking username: {e}")
            return False
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def get_user_info(self, username: str) -> dict:
        """
        ดึงข้อมูลผู้ใช้จากฐานข้อมูล
        
        ใช้สำหรับแสดงข้อมูลใน Dashboard หรือหน้าโปรไฟล์
        
        Args:
            username (str): ชื่อผู้ใช้ที่ต้องการข้อมูล
            
        Returns:
            dict: ข้อมูลผู้ใช้ในรูปแบบ dictionary หรือ None หากไม่พบ
            
        Example:
            user = User()
            user_info = user.get_user_info("john_doe")
            if user_info:
                print(f"User ID: {user_info['id']}")
                print(f"Status: {user_info['status']}")
            else:
                print("ไม่พบข้อมูลผู้ใช้")
        """
        connection = self.db.get_connection()
        if not connection:
            return None
        
        try:
            # สร้าง Cursor แบบ dictionary เพื่อให้ได้ผลลัพธ์เป็น dictionary
            cursor = connection.cursor(dictionary=True)
            
            # ค้นหาข้อมูลผู้ใช้โดยเลือกฟิลด์ที่ต้องการ
            query = "SELECT id, username, active, status, created_at FROM users WHERE username = %s"
            cursor.execute(query, (username,))
            
            # ดึงผลลัพธ์ (จะมีเพียง 1 record หรือ None)
            result = cursor.fetchone()
            return result
        
        except Exception as e:
            print(f"Error getting user info: {e}")
            return None
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()