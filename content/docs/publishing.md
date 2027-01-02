# วิธีเผยแพร่บทเรียนขึ้น GitHub Pages

เขียน Markdown ใน `content/` แล้ว push ขึ้น `main` ระบบจะ build ด้วย Jekyll และขึ้นเว็บให้เอง

```text
content/_tutorials/*.md ─┐
content/images/          ├─ push ─> GitHub Actions ─> Jekyll build ─> GitHub Pages
www/ (theme)            ─┘          (.github/workflows/pages.yml)
```

เว็บจริง: https://jedt3d.github.io/LightWave-Tutorial/

## เพิ่มบทเรียนใหม่

1. สร้างไฟล์ `content/_tutorials/<ชื่อภาษาอังกฤษ>.md` ชื่อไฟล์จะกลายเป็น URL เช่น `setup-workspace.md` ได้ `/tutorials/setup-workspace/`
2. ใส่ front matter ตามตัวอย่างนี้

   ```yaml
   ---
   title: ตั้งโปรแกรมให้พร้อม
   description: หนึ่งประโยค ใช้เป็นคำโปรยใต้ชื่อเรื่องและบนหน้าแรก
   icon: workspace
   date: 2027-01-03
   order: 1
   lesson: 0
   lw_version: "2026.0"
   tested: false
   project: material-study
   image: /content/images/setup-workspace/cover.jpg
   sources:
     - { title: ชื่อหน้าคู่มือ, url: "https://docs.lightwave3d.com/2026/..." }
   ---
   ```

3. เขียนเนื้อหาเป็น Markdown
4. commit แล้ว push

| ช่อง | จำเป็น | ความหมาย |
|---|---|---|
| `title`, `description`, `date` | ใช่ | ข้อมูลหลักของบทความ |
| `order` | ใช่ | ลำดับของปุ่มก่อนหน้าและถัดไป (`start-here` คือ 0) |
| `lesson` | เฉพาะบทในคอร์ส | ต้องตรงกับ `number` ใน `content/_data/course.yml` สารบัญหน้าแรกจึงจะเปลี่ยนเป็นลิงก์ |
| `tested` | ใช่ | เป็น `true` เมื่อทำซ้ำในโปรแกรมครบทุกขั้นตอนแล้ว ถ้าไม่ใช่ เว็บจะแสดงข้อความแจ้งผู้อ่าน |
| `lw_version` | ควรมี | เวอร์ชันที่เขียนอ้างอิง |
| `project` | ไม่ | ชื่อโฟลเดอร์ใน `assets/` เพื่อแสดงลิงก์ไปไฟล์โปรเจกต์ |
| `icon` | ควรมี | ภาพเล็กข้างชื่อบท เลือกชื่อจาก `www/_includes/icon.html` |
| `topic` | เฉพาะบทที่ไม่มี `lesson` | ข้อความเหนือชื่อเรื่อง |
| `image` | ไม่ | ภาพที่แสดงเมื่อแชร์ลิงก์ |
| `sources` | ควรมี | หน้าคู่มือที่ใช้อ้างอิง |

## บทเรียนในหมวด Blender 3D

หมวดนี้แยกจากคอร์ส LightWave หน้ารวมอยู่ที่ `/blender/` (`www/blender.html`) ใช้ front matter แบบเดียวกัน แต่เปลี่ยนสามช่อง

```yaml
section: blender            # ย้ายบทออกจากสารบัญ LightWave ไปหมวด Blender 3D
permalink: /blender/ชื่อบท/
blender_version: "5.3"      # ใช้แทน lw_version
```

`order` เริ่มจาก 101 สคริปต์ที่เล่นซ้ำทุกขั้นตอนของบทอยู่ใน `assets/<project>/build_*.py` รันแล้วได้ไฟล์ `.blend` ใหม่ ถ้าแก้ตัวเลขในบทความ ให้แก้สคริปต์ให้ตรงกันแล้วรันซ้ำ

ยังไม่พร้อมขึ้นเว็บ ให้ใส่ `published: false` แต่ repo นี้เป็น public คนอื่นยังอ่านไฟล์ต้นฉบับบน GitHub ได้

## ใส่ภาพ

วางไฟล์ไว้ที่ `content/images/<ชื่อบทความ>/` แล้วเรียกแบบนี้

```liquid
{% include figure.html src="setup-workspace/menu.png" alt="หน้าต่าง Configure Menus" caption="เพิ่มแท็บ Modern" %}
```

## กล่องข้อความ

ใส่ `markdown="1"` เพื่อให้ Markdown ข้างในทำงาน และเว้นบรรทัดหลังหัวกล่อง

```html
<aside class="note" markdown="1">
<p class="box-title">หัวข้อกล่อง</p>

เนื้อหา
</aside>
```

| class | ใช้เมื่อ |
|---|---|
| `note` | หมายเหตุ |
| `analogy` | เปรียบเทียบให้เห็นภาพ หัวกล่องใช้ `<p class="mini">` |
| `danger` | คำเตือนที่พลาดแล้วงานเสีย |
| `key` | สรุปท้ายบท ใช้กับ `<section>` |

## แก้หน้าตาเว็บ

theme มาจากเว็บ "ก่อนเป็นช่างซ่อมบอร์ด" ไฟล์ `style.css`, `app.js` และ `fonts/` ใน `www/theme/` เป็นสำเนาที่ไม่ได้แก้ ถ้าต้นฉบับเปลี่ยนให้คัดลอกมาทับได้เลย ส่วนที่เพิ่มสำหรับเว็บนี้อยู่ใน `www/theme/site.css`

## เขียนจากหน้าเว็บ GitHub

กด "แก้ไขหน้านี้บน GitHub" ท้ายบทความ หรือเปิดโฟลเดอร์ `content/_tutorials` บน GitHub แล้วเลือก Add file เมื่อ commit ลง `main` เว็บจะอัปเดตเอง ไม่ต้องติดตั้งอะไร

## ดูตัวอย่างก่อนเผยแพร่

ติดตั้ง Ruby ครั้งเดียว

```powershell
winget install RubyInstallerTeam.RubyWithDevKit.3.4
```

เปิด terminal ใหม่ แล้วรันจากโฟลเดอร์ `www`

```powershell
bundle install
```

```powershell
bundle exec jekyll serve --livereload
```

เปิด http://localhost:4000/LightWave-Tutorial/

ถ้าไม่อยากติดตั้ง Ruby ให้ push ขึ้น branch อื่นก่อน ระบบจะ build ให้เพื่อตรวจข้อผิดพลาด แต่จะไม่ขึ้นเว็บจนกว่าจะ merge เข้า `main`

## ตรวจผลและแก้ปัญหา

- สถานะการ build อยู่ที่แท็บ [Actions](https://github.com/jedt3d/LightWave-Tutorial/actions)
- ถ้า build ไม่ผ่าน เว็บเดิมยังอยู่ สาเหตุที่พบบ่อยคือ front matter ผิดรูปแบบ เช่น ชื่อเรื่องที่มี `:` ต้องใส่เครื่องหมายคำพูดครอบ
- ต้องการย้อนกลับ ให้ `git revert` commit นั้นแล้ว push
- Settings > Pages > Source ต้องเป็น **GitHub Actions** (ตั้งไว้แล้ว)
- ถ้าเปลี่ยนชื่อ repo หรือใช้โดเมนของตัวเอง ให้แก้ `url` และ `baseurl` ใน `www/_config.yml`

## ไฟล์ LightWave

- เก็บที่ `assets/<โปรเจกต์>/` โดยตั้งโฟลเดอร์นี้เป็น Content Directory (`Alt+F12`) path ใน scene จะได้ไม่ผูกกับเครื่อง
- ไฟล์ใหญ่ เช่น `.lwo`, `.hdr`, `.exr` เข้า Git LFS อัตโนมัติ เครื่องใหม่ต้องรัน `git lfs install` หนึ่งครั้ง
- ผล render ใน `Renders/` ไม่ถูก commit ภาพที่จะขึ้นเว็บให้ย่อแล้ววางใน `content/images/`
- ห้าม commit ไฟล์ license (`.lwk`) กันไว้ใน `.gitignore` แล้ว
