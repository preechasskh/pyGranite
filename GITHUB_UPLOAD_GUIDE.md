# คู่มือการอัพโหลดขึ้น GitHub

## ✅ Git Repository พร้อมแล้ว!

ไฟล์ทั้งหมดถูก commit แล้วใน local repository

```
✅ 26 ไฟล์
✅ 4,950+ บรรทัดของโค้ด
✅ Commit แรกสำเร็จ (Hash: 75f505d)
```

## 🚀 ขั้นตอนการอัพโหลดขึ้น GitHub

### วิธีที่ 1: ผ่าน GitHub Website (แนะนำ - ง่ายที่สุด)

#### 1. สร้าง Repository ใหม่บน GitHub

1. ไปที่ https://github.com/new
2. ตั้งชื่อ repository: `pyGranite` หรือ `granite-webui`
3. คำอธิบาย: `Web interface for IBM Granite-4.0-H-1B language model`
4. เลือก **Public** (ให้คนอื่นเห็น) หรือ **Private** (เฉพาะคุณ)
5. **อย่า** เลือก "Initialize with README" (เรามีแล้ว)
6. คลิก **Create repository**

#### 2. เชื่อมต่อกับ GitHub Repository

คัดลอกคำสั่งจาก GitHub (หน้าที่ปรากฏหลังสร้าง repo) หรือใช้:

```bash
cd H:/pyGranite

# เปลี่ยน YOUR_USERNAME เป็น GitHub username ของคุณ
git remote add origin https://github.com/YOUR_USERNAME/pyGranite.git

# หรือใช้ SSH (ถ้าตั้งค่า SSH key แล้ว)
git remote add origin git@github.com:YOUR_USERNAME/pyGranite.git
```

#### 3. Push ขึ้น GitHub

```bash
git branch -M main
git push -u origin main
```

หากใช้ HTTPS จะถูกถามรหัสผ่าน:
- **Username:** GitHub username ของคุณ
- **Password:** Personal Access Token (ไม่ใช่รหัสผ่านปกติ!)

### วิธีที่ 2: ผ่าน GitHub CLI (สำหรับคนที่ติดตั้ง `gh` แล้ว)

```bash
cd H:/pyGranite

# สร้าง repo และ push พร้อมกัน
gh repo create pyGranite --public --source=. --remote=origin --push

# หรือถ้าต้องการ private
gh repo create pyGranite --private --source=. --remote=origin --push
```

### วิธีที่ 3: ผ่าน GitHub Desktop

1. เปิด GitHub Desktop
2. File → Add Local Repository
3. เลือกโฟลเดอร์ `H:\pyGranite`
4. คลิก "Publish repository"
5. ตั้งชื่อและคำอธิบาย
6. เลือก Public/Private
7. คลิก "Publish repository"

## 🔑 การสร้าง Personal Access Token (ถ้าใช้ HTTPS)

GitHub ไม่ให้ใช้รหัสผ่านปกติแล้ว ต้องใช้ Token:

1. ไปที่ https://github.com/settings/tokens
2. คลิก **Generate new token** → **Generate new token (classic)**
3. ตั้งชื่อ: `pyGranite Upload`
4. เลือก Expiration: `90 days` หรือ `No expiration`
5. เลือก Scopes:
   - ✅ `repo` (ทั้งหมด)
6. คลิก **Generate token**
7. **คัดลอก token** (จะไม่เห็นอีก!)
8. ใช้ token นี้แทนรหัสผ่านตอน push

## 📝 ตัวอย่างคำสั่งเต็ม

```bash
# 1. ตรวจสอบ status
cd H:/pyGranite
git status

# 2. เพิ่ม remote (เปลี่ยน YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/pyGranite.git

# 3. ตรวจสอบ remote
git remote -v

# 4. Push
git branch -M main
git push -u origin main

# ถ้าถูกถาม:
# Username: your_github_username
# Password: your_personal_access_token
```

## ✅ ตรวจสอบความสำเร็จ

หลังจาก push สำเร็จ ให้เปิด:
```
https://github.com/YOUR_USERNAME/pyGranite
```

คุณจะเห็น:
- ✅ โค้ดทั้งหมด 26 ไฟล์
- ✅ README.md แสดงหน้าแรก
- ✅ Commit message แสดง
- ✅ โครงสร้างโปรเจค

## 🎨 แนะนำการตั้งค่า Repository (ใน GitHub)

### 1. เพิ่ม Topics/Tags

ไปที่ repo → คลิกเฟืองข้าง "About" → เพิ่ม topics:
```
python
machine-learning
ai
llm
granite
fastapi
web-ui
chatbot
transformers
pytorch
```

### 2. ตั้งค่า README ให้แสดงสวย

GitHub จะแสดง README.md อัตโนมัติ - ของเราสวยอยู่แล้ว!

### 3. เพิ่ม GitHub Pages (ถ้าต้องการ)

Settings → Pages → Source: None (ไม่จำเป็นสำหรับโปรเจคนี้)

### 4. เพิ่ม License Badge

เพิ่มใน README.md (ถ้าต้องการ):
```markdown
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
```

## 🔄 การอัพเดทในอนาคต

เมื่อแก้ไขโค้ด:

```bash
cd H:/pyGranite

# 1. ดูการเปลี่ยนแปลง
git status
git diff

# 2. Add files ที่เปลี่ยนแปลง
git add .

# 3. Commit พร้อมข้อความ
git commit -m "แก้ไข: [อธิบายการเปลี่ยนแปลง]"

# 4. Push ขึ้น GitHub
git push
```

## 📦 การเพิ่ม .gitattributes (แนะนำ)

แก้ปัญหา line ending warning:

```bash
cd H:/pyGranite
echo "* text=auto" > .gitattributes
git add .gitattributes
git commit -m "Add .gitattributes for line endings"
git push
```

## 🌟 การทำให้ Repository โดดเด่น

### 1. สร้าง Social Preview Image

Settings → General → Social preview → Upload image

ใช้ขนาด: 1280x640 px
แสดง: Logo + ชื่อโปรเจค + คำอธิบายสั้นๆ

### 2. เพิ่ม Badges ใน README

```markdown
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)
![Model](https://img.shields.io/badge/model-Granite--4.0--H--1B-orange.svg)
```

### 3. เพิ่ม Screenshots

สร้างโฟลเดอร์ `screenshots/` และเพิ่มภาพ UI:
```bash
mkdir screenshots
# วาง screenshot ลงไป
git add screenshots/
git commit -m "Add screenshots"
git push
```

แล้วเพิ่มใน README:
```markdown
## Screenshots

![Chat Interface](screenshots/chat-ui.png)
```

## ⚠️ สิ่งที่ต้องระวัง

### ❌ อย่า Commit:
- โฟลเดอร์ `venv/` (มีใน .gitignore แล้ว)
- โฟลเดอร์ `__pycache__/` (มีใน .gitignore แล้ว)
- ไฟล์ `.env` ที่มี secret keys
- Model files (ใหญ่เกินไป - ให้ดาวน์โหลดตอน setup)

### ✅ สิ่งที่ควร Commit:
- โค้ดทั้งหมด (.py, .js, .css, .html)
- เอกสาร (.md)
- Config templates (.env.example)
- Requirements (requirements.txt)
- Scripts (run.bat, run.sh)

## 🎯 สรุปคำสั่งสำคัญ

```bash
# Setup (ครั้งเดียว)
git remote add origin https://github.com/YOUR_USERNAME/pyGranite.git
git branch -M main
git push -u origin main

# อัพเดทเป็นประจำ
git add .
git commit -m "คำอธิบายการเปลี่ยนแปลง"
git push

# ดู status
git status
git log --oneline

# ย้อนกลับการเปลี่ยนแปลง (ระวัง!)
git checkout -- filename.py
```

## 🔗 ลิงก์ที่เป็นประโยชน์

- **GitHub Docs:** https://docs.github.com
- **Git Basics:** https://git-scm.com/book/en/v2
- **Personal Access Tokens:** https://github.com/settings/tokens
- **GitHub CLI:** https://cli.github.com

## 💡 เคล็ดลับ

1. **Commit บ่อยๆ** - แต่ละ commit ควรมีความหมาย
2. **เขียน commit message ที่ดี** - อธิบายว่าทำอะไร และทำไม
3. **ใช้ branches** - สำหรับ feature ใหม่ (advanced)
4. **Pull ก่อน Push** - ถ้าทำงานหลายเครื่อง
5. **Backup** - GitHub เป็น backup ที่ดี!

---

## 🚀 พร้อมแล้ว!

Repository ของคุณพร้อมอัพโหลดแล้ว
แค่สร้าง repo บน GitHub แล้ว push ขึ้นไป!

**ขั้นตอนต่อไป:**
1. ไปที่ https://github.com/new
2. สร้าง repository ชื่อ `pyGranite`
3. คัดลอกคำสั่ง push จากหน้าที่แสดง
4. รันใน terminal
5. เสร็จ! 🎉

**ต้องการความช่วยเหลือ?**
- ดู [GitHub Quickstart](https://docs.github.com/en/get-started/quickstart)
- หรือถามผม!
