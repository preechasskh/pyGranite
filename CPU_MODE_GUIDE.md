# คู่มือการใช้งาน CPU Mode

## สำหรับผู้ใช้ที่ไม่มี GPU (ไทย/Thai Guide)

### สาเหตุที่ช้า

เมื่อใช้ CPU แทน GPU:
- **ความเร็ว:** ช้ากว่า GPU ประมาณ **10-30 เท่า**
- **การ generate 256 tokens:** ใช้เวลา 30 วินาที - 2 นาที (ขึ้นอยู่กับ CPU)
- **การ generate 1024 tokens:** ใช้เวลา 2-8 นาที

### ⚙️ การตั้งค่าที่แนะนำสำหรับ CPU

#### 1. ปรับค่าในหน้า UI

ใช้ค่าเหล่านี้เพื่อความเร็วที่ดีขึ้น:

```
Max Tokens: 128-256 (ยิ่งน้อยยิ่งเร็ว)
Temperature: 0.5-0.7
Top P: 0.9
Top K: 30-40 (ลดลงจาก 50)
Repetition Penalty: 1.0-1.2
Enable Streaming: ✅ เปิดไว้
```

#### 2. ตั้งค่าถาวรผ่าน .env

สร้างไฟล์ `.env` ที่ root ของโปรเจค:

```env
# Server
PORT=8000

# Model - CPU Mode
DEVICE=cpu
TORCH_DTYPE=float32

# CPU-Optimized Generation Settings
DEFAULT_MAX_TOKENS=128
DEFAULT_TEMPERATURE=0.7
DEFAULT_TOP_P=0.9
DEFAULT_TOP_K=30
```

### 📝 ตัวอย่างการใช้งานที่เหมาะกับ CPU

#### ✅ เหมาะสม (เร็ว)

```
คำถาม: "สรุปข้อดีของ Python"
คำตอบ: ~50-100 tokens, เวลา ~30 วินาที

คำถาม: "เขียน function คำนวณ factorial"
คำตอบ: ~80-120 tokens, เวลา ~40 วินาที

คำถาม: "อธิบาย AI คืออะไร"
คำตอบ: ~100-150 tokens, เวลา ~1 นาที
```

#### ⚠️ ไม่แนะนำ (ช้ามาก)

```
❌ "เขียนบทความยาว 1000 คำ" - ใช้เวลา 5-10 นาที
❌ "สร้างโค้ดทั้งโปรเจค" - ใช้เวลา 10+ นาที
❌ Max Tokens > 512 - ช้ามาก
```

### 🚀 เทคนิคเพิ่มความเร็ว

#### 1. ถามแบบสั้นและตรงประเด็น

**ช้า:**
```
"อธิบายประวัติความเป็นมาของ programming languages ทั้งหมด
ตั้งแต่อดีตจนถึงปัจจุบันพร้อมตัวอย่าง"
```

**เร็ว:**
```
"สรุปประวัติ programming ใน 3 ประเด็น"
```

#### 2. แบ่งคำถามออกเป็นส่วนเล็ก

แทนที่จะถามครั้งเดียว:
```
"สร้าง web app ครบทั้งระบบ"
```

ให้ถามทีละส่วน:
```
1. "เขียน HTML structure"
2. "เพิ่ม CSS styling"
3. "เพิ่ม JavaScript"
```

#### 3. ใช้คำสั่งที่ชัดเจน

**ไม่ชัดเจน:**
```
"บอกเกี่ยวกับ Python"
→ AI อาจตอบยาว
```

**ชัดเจน:**
```
"สรุป Python ใน 50 คำ"
→ AI จะตอบสั้นและเร็ว
```

### 💡 Tips & Tricks

#### เพิ่มความเร็วสูงสุด

```
Max Tokens: 64-128
Temperature: 0.3-0.5  (ต่ำ = เร็วกว่า)
Top K: 20-30  (ต่ำ = เร็วกว่า)
Disable Streaming: บางครั้งเร็วกว่า (ลองดู)
```

#### สมดุลระหว่างความเร็วและคุณภาพ

```
Max Tokens: 256
Temperature: 0.7
Top K: 40
Enable Streaming: ✅
```

#### คุณภาพสูงสุด (ยอมรับว่าช้า)

```
Max Tokens: 512
Temperature: 0.8-1.0
Top K: 50
```

### 📊 ตารางเปรียบเทียบเวลา

| Max Tokens | CPU (เร็ว) | CPU (ช้า) | GPU |
|------------|------------|-----------|-----|
| 64         | 15-20 วิ   | 30-45 วิ  | 1-2 วิ |
| 128        | 30-40 วิ   | 1-2 นาที  | 2-3 วิ |
| 256        | 1-2 นาที   | 2-4 นาที  | 3-5 วิ |
| 512        | 2-4 นาที   | 4-8 นาที  | 5-10 วิ |
| 1024       | 4-8 นาที   | 8-15 นาที | 10-20 วิ |

*หมายเหตุ: ขึ้นอยู่กับความเร็ว CPU*

### 🔍 การตรวจสอบ Progress

ดู Terminal/Console เพื่อเช็ค:

```bash
INFO - Starting generation with max_tokens=256, device=cpu
# รอสักครู่...
INFO - Generation completed successfully
```

ถ้าเห็น "Starting generation" แสดงว่ากำลังทำงาน - **รอต่อ!**

### ⚠️ สัญญาณปัญหา

#### UI แสดง "Generating..." นานเกินไป

**ปกติ:**
- Max Tokens 256 = รอ 1-2 นาที
- Max Tokens 512 = รอ 2-4 นาที

**มีปัญหา:**
- รอ > 5 นาที โดยไม่มีผล
- Console ไม่มี log ใหม่
- CPU usage = 0%

**แก้ไข:**
1. Refresh หน้าเว็บ
2. ส่งข้อความใหม่
3. Restart server (Ctrl+C แล้วรัน run.bat ใหม่)
4. ลด Max Tokens

### 🎯 คำแนะนำการใช้งานจริง

#### สำหรับการเขียนโค้ด
```
Temperature: 0.2-0.3 (ต้องการความแม่นยำ)
Max Tokens: 128-256
คำถาม: "เขียน function + อธิบายสั้นๆ"
```

#### สำหรับเรียนรู้/ถาม-ตอบ
```
Temperature: 0.5-0.7
Max Tokens: 128-256
คำถาม: "อธิบาย [topic] ใน 100 คำ"
```

#### สำหรับ Creative Writing
```
Temperature: 0.8-1.0
Max Tokens: 256-512
คำถาม: "เขียนเรื่องสั้น 200 คำ"
```

### 📱 ทางเลือก

ถ้า CPU ช้าเกินไป มีทางเลือก:

1. **ใช้ Google Colab** (มี GPU ฟรี)
   - Upload project
   - Run บน T4 GPU ฟรี
   - เร็วกว่าเยอะ!

2. **ใช้ Cloud Service**
   - Hugging Face Spaces
   - Replicate
   - RunPod

3. **เช่า GPU**
   - Google Cloud
   - AWS
   - Azure

### ✅ สรุป Best Practices สำหรับ CPU

1. ✅ ตั้ง Max Tokens = 128-256
2. ✅ ถามคำถามสั้นและชัดเจน
3. ✅ แบ่งงานใหญ่เป็นชิ้นเล็ก
4. ✅ ใช้ Temperature ต่ำ (0.3-0.5) ถ้าต้องการความเร็ว
5. ✅ เปิด Streaming เพื่อเห็น progress
6. ✅ อดทน! CPU ช้าแต่ก็ทำงานได้
7. ✅ ดู Console logs เพื่อติดตาม progress

### 🎓 ตัวอย่างการใช้งาน (Thai Examples)

#### ตัวอย่างที่ 1: ถามข้อมูล
```
Input: "Python คืออะไร สรุปใน 3 ประโยค"
Max Tokens: 128
เวลาที่ใช้: ~30 วินาที
ผลลัพธ์: ได้คำตอบสั้นๆ ที่ดี
```

#### ตัวอย่างที่ 2: เขียนโค้ด
```
Input: "เขียน Python function reverse string"
Max Tokens: 128
เวลาที่ใช้: ~30 วินาที
ผลลัพธ์: ได้โค้ด + คำอธิบายสั้น
```

#### ตัวอย่างที่ 3: แปลโค้ด
```
Input: "อธิบายโค้ดนี้: [paste 10 lines]"
Max Tokens: 256
เวลาที่ใช้: ~1-2 นาที
ผลลัพธ์: ได้คำอธิบายที่ดี
```

---

## English Guide

### CPU Mode Performance

**Generation Speed:**
- 64 tokens: 15-60 seconds
- 128 tokens: 30-120 seconds
- 256 tokens: 1-4 minutes
- 512 tokens: 2-8 minutes

### Recommended Settings

```
Max Tokens: 128-256
Temperature: 0.5-0.7
Top P: 0.9
Top K: 30-40
Enable Streaming: ON
```

### Quick Tips

1. **Keep prompts short and specific**
2. **Use lower max_tokens (128-256)**
3. **Lower temperature = faster generation**
4. **Break large tasks into smaller ones**
5. **Be patient - CPU is 10-30x slower than GPU**

### Monitoring

Watch the terminal for:
```
INFO - Starting generation with max_tokens=256, device=cpu
INFO - Generation completed successfully
```

---

**หมายเหตุ:** คู่มือนี้เขียนขึ้นเพื่อช่วยผู้ใช้งาน CPU Mode ให้ได้ประสิทธิภาพสูงสุด ถึงแม้จะช้ากว่า GPU แต่ก็ใช้งานได้ดีถ้าตั้งค่าถูกต้อง!
