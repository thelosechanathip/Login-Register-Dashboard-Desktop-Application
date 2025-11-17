import bcrypt

def hash_password(password: str) -> str:
    """
    แฮชรหัสผ่านด้วยอัลกอริทึม bcrypt เพื่อความปลอดภัย
    
    ขั้นตอนการทำงาน:
    1. รับรหัสผ่านที่เป็น string จากผู้ใช้
    2. สร้างค่า salt (เกลือ) สุ่มเพื่อเพิ่มความปลอดภัย
    3. นำรหัสผ่านและ salt มาผ่านกระบวนการแฮช
    4. แปลงผลลัพธ์ที่ได้เป็น string เพื่อเก็บในฐานข้อมูล
    
    หลักการทำงานของ bcrypt:
    - Bcrypt เป็นอัลกอริทึมแฮชที่ออกแบบมา specifically สำหรับรหัสผ่าน
    - ใช้เทคนิค key stretching เพื่อทำให้การโจมตีแบบ brute-force ทำได้ยาก
    - มีการเติม salt อัตโนมัติเพื่อป้องกัน rainbow table attacks
    - ทำงานช้าโดยตั้งใจ (ปรับค่า work factor ได้) เพื่อเพิ่มความปลอดภัย
    
    Args:
        password (str): รหัสผ่านที่ผู้ใช้ป้อนเข้ามา ( plain text )
        
    Returns:
        str: รหัสผ่านที่ถูกแฮชแล้วในรูปแบบ string, หรือ None หากเกิดข้อผิดพลาด
        
    Example:
        hashed = hash_password("my_password123")
        print(hashed)  # '$2b$12$LQv3c1yqB.WWjXyVH7sZuO...'
        
    หมายเหตุสำคัญ:
    - รหัสผ่านเดียวกันจะได้ค่าแฮชที่ต่างกันทุกครั้ง เนื่องจาก salt สุ่ม
    - ไม่สามารถแปลงค่าแฮชกลับเป็นรหัสผ่านเดิมได้ (one-way function)
    """
    try:
        # ขั้นตอนที่ 1: สร้าง salt สุ่ม
        # salt คือข้อมูลสุ่มที่ใช้ผสมกับรหัสผ่านก่อนแฮช
        # ทำให้รหัสผ่านเดียวกันได้ค่าแฮชต่างกัน ทำให้โจมตีได้ยาก
        salt = bcrypt.gensalt()
        
        # ขั้นตอนที่ 2: แฮชรหัสพร้อมกับ salt
        # hashpw รับพารามิเตอร์ 2 ตัว:
        # - password ที่ encode เป็น bytes
        # - salt ที่สร้างจาก gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        
        # ขั้นตอนที่ 3: แปลงผลลัพธ์จาก bytes เป็น string
        # ใช้ str() แทน decode() เพื่อความเข้ากันได้
        return str(hashed, 'utf-8')
        
    except Exception as e:
        # จัดการกับข้อผิดพลาดที่อาจเกิดขึ้น
        print(f"Error hashing password: {e}")
        return None

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    ตรวจสอบว่ารหัสผ่านที่ผู้ใช้ป้อนตรงกับรหัสผ่านแฮชในฐานข้อมูลหรือไม่
    
    ขั้นตอนการทำงาน:
    1. รับรหัสผ่านจากผู้ใช้และค่าแฮชจากฐานข้อมูล
    2. แปลงค่าแฮชจาก string กลับเป็น bytes
    3. ใช้ bcrypt ตรวจสอบความถูกต้อง
    4. คืนค่าผลการตรวจสอบ
    
    หลักการทำงาน:
    - Bcrypt จะดึง salt ออกมาจากค่าแฮชที่เก็บไว้โดยอัตโนมัติ
    - นำ salt นั้นมาใช้แฮชรหัสผ่านที่ผู้ใช้ป้อน
    - เปรียบเทียบผลลัพธ์กับค่าแฮชที่เก็บไว้
    - คืนค่า True ถ้าตรงกัน, False ถ้าไม่ตรง
    
    Args:
        plain_password (str): รหัสผ่านที่ผู้ใช้ป้อนเข้ามา (plain text)
        hashed_password (str): รหัสผ่านแฮชที่เก็บในฐานข้อมูล
        
    Returns:
        bool: True หากรหัสผ่านถูกต้อง, False หากไม่ถูกต้องหรือเกิดข้อผิดพลาด
        
    Example:
        stored_hash = "$2b$12$LQv3c1yqB.WWjXyVH7sZuO..."
        is_correct = verify_password("my_password123", stored_hash)
        if is_correct:
            print("รหัสผ่านถูกต้อง")
        else:
            print("รหัสผ่านไม่ถูกต้อง")
            
    ข้อได้เปรียบของ bcrypt:
    - ตรวจสอบได้โดยไม่ต้องรู้ salt แยกเพราะ salt ถูกเก็บในค่าแฮชแล้ว
    - ใช้เวลาในการตรวจสอบพอสมควร (ปรับได้) ทำให้โจมตี brute-force ทำได้ยาก
    """
    try:
        # ขั้นตอนที่ 1: แปลงค่าแฮชจาก string (ที่เก็บใน DB) กลับเป็น bytes
        # เนื่องจาก bcrypt ต้องการข้อมูลในรูปแบบ bytes
        hashed_bytes = hashed_password.encode('utf-8')
        
        # ขั้นตอนที่ 2: ใช้ bcrypt.checkpw เพื่อตรวจสอบความถูกต้อง
        # ฟังก์ชันนี้จะ:
        # - ดึง salt ออกจาก hashed_bytes
        # - ใช้ salt นั้นแฮช plain_password 
        # - เปรียบเทียบผลลัพธ์กับ hashed_bytes
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),  # แปลงรหัสผ่านผู้ใช้เป็น bytes
            hashed_bytes                     # ค่าแฮชจากฐานข้อมูลในรูปแบบ bytes
        )
        
    except Exception as e:
        # จัดการกับข้อผิดพลาดที่อาจเกิดขึ้น
        # เช่น hashed_password มีรูปแบบไม่ถูกต้อง, ข้อมูลเป็น None ฯลฯ
        print(f"Password verification error: {e}")
        return False