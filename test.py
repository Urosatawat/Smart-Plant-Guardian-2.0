import time

# -----------------------------
# ค่าคงที่ (จำลองเซ็นเซอร์)
# -----------------------------
TEMP_FIXED = 32.0         # อุณหภูมิ (°C)
HUMIDITY_FIXED = 40.0     # ความชื้นอากาศ (%)
SOIL_FIXED = 25.0         # ความชื้นดิน (%)
LIGHT_FIXED = 150         # ค่าความเข้มแสง

# -----------------------------
# Threshold (ค่าที่ใช้ตัดสินใจ)
# -----------------------------
TEMP_THRESHOLD = 30.0
HUMIDITY_THRESHOLD = 50.0
SOIL_THRESHOLD = 40.0
LIGHT_THRESHOLD = 200

# -----------------------------
# AI Module (จำลองสภาพพืช)
# -----------------------------
PLANT_STATUS = "ใบเหลือง"  
# เปลี่ยนค่าได้: "ปกติ", "ใบเหลือง", "โรคราแป้ง", "แมลงกัดกิน"

# -----------------------------
# ฟังก์ชันควบคุมอุปกรณ์ (จำลอง)
# -----------------------------
def control_device(name, status):
    print(f"[DEVICE] {name} → {'ON ✅' if status else 'OFF ❌'}")

# -----------------------------
# โปรแกรมหลัก
# -----------------------------
def smartfarm_simulation():
    print("🚀 เริ่มต้นระบบ SmartFarm (Simulation Mode)\n")

    try:
        while True:
            print("📊 ค่าจำลองเซ็นเซอร์")
            print(f"🌡️ Temp: {TEMP_FIXED:.1f} °C")
            print(f"💧 Humidity: {HUMIDITY_FIXED:.1f} %")
            print(f"🌱 Soil Moisture: {SOIL_FIXED:.1f} %")
            print(f"☀️ Light: {LIGHT_FIXED}\n")

            # ตรวจสอบอุณหภูมิ
            if TEMP_FIXED > TEMP_THRESHOLD:
                control_device("พัดลมระบายอากาศ", True)
            else:
                control_device("พัดลมระบายอากาศ", False)

            # ตรวจสอบความชื้นอากาศ
            if HUMIDITY_FIXED < HUMIDITY_THRESHOLD:
                control_device("ระบบพ่นหมอกเพิ่มความชื้น", True)
            else:
                control_device("ระบบพ่นหมอกเพิ่มความชื้น", False)

            # ตรวจสอบความชื้นดิน
            if SOIL_FIXED < SOIL_THRESHOLD:
                control_device("ปั้มน้ำ", True)
            else:
                control_device("ปั้มน้ำ", False)

            # ตรวจสอบแสง
            if LIGHT_FIXED < LIGHT_THRESHOLD:
                control_device("ไฟปลูก", True)
            else:
                control_device("ไฟปลูก", False)

            # -----------------------------
            # ประเมินสภาพพืช (AI Simulation)
            # -----------------------------
            print(f"\n🤖 AI ตรวจพืช: {PLANT_STATUS}")
            if PLANT_STATUS == "ปกติ":
                print("✅ พืชแข็งแรงดี ไม่ต้องทำอะไรเพิ่ม")
            elif PLANT_STATUS == "ใบเหลือง":
                print("💡 แนะนำ: เพิ่มปุ๋ยไนโตรเจน")
            elif PLANT_STATUS == "โรคราแป้ง":
                print("💡 แนะนำ: พ่นสารป้องกันเชื้อรา")
            elif PLANT_STATUS == "แมลงกัดกิน":
                print("💡 แนะนำ: ใช้สารไล่แมลงหรือติดกับดัก")
            else:
                print("⚠️ ไม่ทราบสถานะพืช")

            print("\n--- รอ 10 วินาที ---\n")
            time.sleep(10)

    except KeyboardInterrupt:
        print("🛑 หยุดการทำงาน")

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    smartfarm_simulation()