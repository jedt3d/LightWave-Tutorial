# LightWave-Tutorial

บทเรียน LightWave 3D 2026 ภาษาไทย เน้นเครื่องมือและ workflow ยุคใหม่

เว็บไซต์: https://jedt3d.github.io/LightWave-Tutorial/

## โครงสร้าง

| โฟลเดอร์ | เก็บอะไร |
|---|---|
| `content/` | เนื้อหาทั้งหมดที่ไม่ใช่ตัวเว็บและไม่ใช่ไฟล์ LightWave |
| `content/_tutorials/` | บทความที่ขึ้นเว็บ (Markdown) |
| `content/_data/course.yml` | สารบัญคอร์สบนหน้าแรก |
| `content/images/` | ภาพประกอบบนเว็บ แยกโฟลเดอร์ตามบทความ |
| `content/docs/` | เอกสารทำงานภายใน ไม่ขึ้นเว็บ |
| `www/` | เว็บและ CMS (Jekyll): theme, layout, CSS, ค่าตั้ง |
| `assets/` | โปรเจกต์ LightWave 3D และ Blender หนึ่งโฟลเดอร์ต่อหนึ่งโปรเจกต์ (ของ Blender ลงท้ายด้วย `-blender`) ไฟล์ใหญ่เก็บด้วย Git LFS |

`CLAUDE.md`, `LICENSE`, `README.md` และ `.github/` ต้องอยู่ที่ root เพราะเครื่องมือค้นหาจากตรงนั้น

แผนคอร์ส: [content/docs/tutorial-plan.md](content/docs/tutorial-plan.md)

วิธีเขียนและเผยแพร่บทความ: [content/docs/publishing.md](content/docs/publishing.md)

ฟอนต์ Trirong และ IBM Plex ใช้สัญญาอนุญาต SIL Open Font License 1.1 (ดู `www/theme/fonts/`)
