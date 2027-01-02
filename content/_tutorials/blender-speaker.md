---
title: ปั้นลำโพงตั้งโต๊ะ
description: กล่องลำโพงขนาดจริง 80 × 120 มม. ตะแกรง 385 รูด้วย Geometry Nodes และปุ่มหมุนลายกันลื่น
section: blender
topic: Blender 3D
icon: speaker
date: 2027-01-02
order: 101
permalink: /blender/speaker/
blender_version: "5.3"
tested: true
project: speaker-blender
sources:
  - { title: "Blender Manual: Boolean Modifier", url: "https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/booleans.html" }
  - { title: "Blender Manual: Geometry Nodes", url: "https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html" }
---

บทนี้ปั้นลำโพงตั้งโต๊ะหนึ่งตัวจากตัวเลข ไม่ต้องกะด้วยตา ทำจบจะได้ชิ้นส่วนแยกครบเหมือนของจริง และภาพเรนเดอร์ ambient occlusion หนึ่งภาพ ส่วนสีและวัสดุจริงไว้ทำต่อภายหลัง

{% include figure.html src="blender-speaker/10-ao.jpg" alt="ลำโพงสีดินเหนียวบนพื้นขาว เห็นตะแกรง ปุ่มหมุน ปุ่มกด และเลข 1" caption="ผลลัพธ์ของบทนี้ เรนเดอร์จากไฟล์ที่ทำตามขั้นตอนด้านล่าง" %}

## ข้อตกลงก่อนเริ่ม

ทุกตัวเลขเป็นมิลลิเมตร ด้านหน้าของลำโพงหันไปทาง −Y คำสั่งที่ใช้ซ้ำทั้งบทมีห้าแบบ

| ในบทเขียนว่า | ให้ทำ |
|---|---|
| **กล่อง** ขนาด, ตำแหน่ง | `Shift+A` > Mesh > Cube แล้วกด `N` พิมพ์ Location กับ Dimensions ในแท็บ Item จากนั้น `Ctrl+A` > Scale |
| **ทรงกระบอก** Ø, ยาว, ตำแหน่ง | `Shift+A` > Mesh > Cylinder แล้วพิมพ์ค่าในกล่อง Adjust Last Operation มุมล่างซ้าย ช่อง Radius ใส่ครึ่งหนึ่งของ Ø |
| **ลบมุม** | Add Modifier > Generate > Bevel ใส่ Amount ตามที่บอก Segments 3 |
| **`I` หรือ `E`** ค่า | กดปุ่ม คลิกยืนยัน แล้วพิมพ์ค่าใน Adjust Last Operation ถ้าต้องทำหลายครั้ง ให้พิมพ์ค่าให้เสร็จก่อนเริ่มครั้งถัดไป |
| **เจาะด้วย** ชื่อ | Add Modifier > Generate > Boolean เลือก Difference, Object เป็นชื่อนั้น, Solver เป็น Manifold |

ตั้งชื่อวัตถุตามที่เขียนไว้ (`F2`) และเพิ่ม modifier ตามลำดับที่อ่าน

<aside class="note" markdown="1">
<p class="box-title">พิมพ์ค่าให้ครบก่อนคลิกที่อื่น</p>

กล่อง Adjust Last Operation หายไปทันทีที่เริ่มคำสั่งใหม่ ถ้าหายให้กด `F9` เพื่อเรียกคืน
</aside>

## 1. เตรียมไฟล์

1. File > New > General แล้วลบทุกอย่างในฉาก (`A` แล้ว `X`)
2. Scene Properties > Units ตั้ง Unit System เป็น Metric และ Length เป็น Millimeters
3. กด `N` > View ตั้ง Clip Start เป็น 1 mm ไม่อย่างนั้นโมเดลจะโดนตัดเมื่อซูมใกล้ ค่านี้แยกตามหน้าต่าง ถ้าเปลี่ยน workspace ต้องตั้งใหม่
4. ใน Outliner สร้าง collection ชื่อ `Speaker` และ `Cutters` ไว้ใต้ Scene Collection แล้วลบ `Collection` อันเดิมที่ว่างอยู่

ชิ้นส่วนจริงเก็บใน `Speaker` ส่วนรูปทรงที่ใช้เจาะเก็บใน `Cutters` ก่อนเพิ่มวัตถุทุกครั้ง ให้คลิก collection ที่ถูกต้องใน Outliner ก่อน

## 2. เปลือกบนและฐาน

ทั้งสองชิ้นเริ่มจากกล่องตัน ลบหน้าที่ไม่ใช้ แล้วให้ Solidify สร้างความหนา

**เปลือกบน** (คลิก `Speaker`)

1. กล่อง `P01_Shell` ขนาด 80 × 76 × 84 ตำแหน่ง 0, 0, 78
2. กด `Tab` แล้ว `3` เลือกหน้าด้านหน้า ด้านหลัง และด้านล่าง กด `X` > Faces แล้ว `Tab` ออก
3. Add Modifier > Generate > Solidify ใส่ Thickness 2 ติ๊ก Even Thickness
4. ลบมุม 0.4

**ฐาน**

1. กล่อง `P03_Base` ขนาด 80 × 78 × 36 ตำแหน่ง 0, −1, 18
2. ใน Edit Mode ลบหน้าด้านบนและด้านหลัง
3. กด `Ctrl+R` ตัดกลางตามแนวหน้า-หลังหนึ่งเส้น แล้วพิมพ์ Median X แบบ Global เป็น 0 ใน `N`
4. `Ctrl+R` อีกเส้นตามแนวซ้าย-ขวา ให้ Median Y แบบ Global เป็น 0 (ไม่ใช่กึ่งกลางพอดี เพราะกล่องเยื้องอยู่ 1 มม.) สองเส้นนี้ไว้แบ่งสีภายหลัง
5. Solidify 2 ติ๊ก Even Thickness แล้วลบมุม 0.4

{% include figure.html src="blender-speaker/02-shells.jpg" alt="เปลือกบนเปิดหน้าหลังวางบนฐานที่เปิดด้านบน" caption="ผนังหนา 2 มม. ทั้งสองชิ้น" %}

## 3. เจาะฐานและฝาบน

คลิก `Cutters` แล้วสร้างตัวเจาะ

| ชื่อ | รูปทรง | ตำแหน่ง | หมุน |
|---|---|---|---|
| `CUT_Controls` | ทรงกระบอก Ø6.4 ยาว 10, Vertices 64 | −20, −39, 17 | X 90° |
| `hole` | เหมือนกัน | 18, −39, 17 | X 90° |
| `CUT_Pads` | ทรงกระบอก Ø7.2 ยาว 2.4, Vertices 64 | −32, −32, 0 | – |
| `CUT_Top` | ทรงกระบอก Ø1 ยาว 1.6, Vertices 16 | 2.2, 0, 120 | – |

1. เลือก `hole` แล้ว `Shift` คลิก `CUT_Controls` กด `Ctrl+J` ให้เหลือวัตถุเดียวชื่อ `CUT_Controls`
2. ที่ `CUT_Pads` เพิ่ม modifier Mirror เปิดแกน X และ Y แล้วเลือก Mirror Object เป็น `P03_Base`
3. เข้า Edit Mode ของ `CUT_Top` เพิ่มทรงกระบอกขนาดเดิมอีกสามอันที่ −2.2, 0, 120 และ 0, 2.2, 120 และ 0, −2.2, 120
4. ที่ `P03_Base` เจาะด้วย `CUT_Controls` แล้วเจาะด้วย `CUT_Pads`
5. ที่ `P01_Shell` เจาะด้วย `CUT_Top`

{% include figure.html src="blender-speaker/03-holes.jpg" alt="ฐานลำโพงกับตัวเจาะสีแดงสองอันที่ด้านหน้า" caption="สีแดงคือตัวเจาะใน Cutters" %}

<aside class="note" markdown="1">
<p class="box-title">ทำไมต้อง Manifold</p>

Solver นี้เร็วและให้ผิวปิดสนิท แต่ทุกวัตถุที่เข้ามาต้องเป็นก้อนปิดเหมือนกัน ถ้าผลลัพธ์หายหรือไม่เปลี่ยน ให้หาตัวเจาะที่มีรูรั่วก่อน
</aside>

## 4. แผ่นหน้าและแผ่นหลัง

1. คลิก `Speaker` สร้างกล่อง `P02_Grille` ขนาด 80 × 2 × 84 ตำแหน่ง 0, −39, 78 ลบมุม 0.4
2. กล่อง `P04_Rear` ขนาด 80 × 2 × 120 ตำแหน่ง 0, 39, 60 ลบมุม 0.4
3. คลิก `Cutters` แล้วสร้างทรงกระบอกสามอัน ทุกอันยาว 6 หมุน X 90°

| ชื่อ | Ø | Vertices | ตำแหน่ง | Mirror |
|---|---|---|---|---|
| `CUT_Fix_Front` | 2.4 | 32 | −33, −39, 43 | แกน X และ Z, Mirror Object `P02_Grille` |
| `CUT_Fix_Rear` | 2.4 | 32 | −34, 39, 6 | แกน X และ Z, Mirror Object `P04_Rear` |
| `CUT_Socket` | 8.4 | 64 | 26, 39, 20 | – |

{:start="4"}
4. ที่ `P02_Grille` เจาะด้วย `CUT_Fix_Front`
5. ที่ `P04_Rear` เจาะด้วย `CUT_Fix_Rear` แล้ว `CUT_Socket`

## 5. ตะแกรง 385 รู

Array สองแกนให้ตารางสี่เหลี่ยม แต่ตะแกรงนี้เรียงสลับแถวและตัดขอบเป็นวงกลม Geometry Nodes ทำทั้งหมดในครั้งเดียว และแก้ระยะรูทีหลังได้

1. ใน `Cutters` เพิ่ม Cube หนึ่งก้อน ตำแหน่ง 0, −39, 78 หมุน X 90° ตั้งชื่อ `CUT_Grille` ไม่ต้องแก้ขนาด เพราะโหนดจะสร้างรูปทรงใหม่แทน
2. เปิด Geometry Nodes workspace แล้วกด New
3. ลบ Group Input แล้วต่อโหนดตามภาพ

{% include figure.html src="blender-speaker/05-nodes.svg" alt="ผังโหนด ตาราง 25 คูณ 25 เลื่อนแถวคี่ ลบจุดนอกวงกลม แล้ววางทรงกระบอก" caption="ต่อช่องที่มีตัวอักษรเดียวกันเข้าด้วยกัน (A ถึง A) ตัวเลขสีเหลืองคือค่าที่ต้องพิมพ์ ช่องอื่นใช้ค่าเริ่มต้น" %}

| กลุ่มโหนด | ทำอะไร |
|---|---|
| Grid | จุด 25 × 25 ห่างกัน 2.8 ในแนวนอน และ 2.425 ในแนวตั้ง (Size X 67.2 mm, Size Y 58.2 mm) |
| Position > Separate XYZ > Divide > Round > Floored Modulo > Multiply > Combine XYZ > Set Position (Offset) | หาเลขแถวจาก Y แล้วเลื่อนแถวคี่ไป 1.4 ตามแกน X |
| Position > Length > Greater Than > Delete Geometry (Point) | ลบจุดที่ห่างศูนย์กลางเกิน 29.2 |
| Cylinder > Instance on Points > Realize Instances | วางทรงกระบอก Ø1.6 ยาว 6 ลงทุกจุด แล้วแปลงเป็น mesh จริง |

ช่องใน Math และ Compare ไม่มีหน่วย จึงต้องพิมพ์เป็นเมตร: Divide 0.002425, Floored Modulo 2, Multiply 0.0014 และ Compare 0.0292

กลับไปที่ `P02_Grille` แล้วเจาะด้วย `CUT_Grille`

{% include figure.html src="blender-speaker/05-grille.jpg" alt="แผ่นหน้าที่มีรูเรียงเป็นวงกลมและรูสกรูสี่มุม" caption="นับได้ 385 รู ถ้าได้น้อยกว่านี้ให้ตรวจค่าในโหนด Compare" %}

## 6. ปุ่มหมุนลายกันลื่น

ลายเพชรมาจากคำสั่งเดียวที่ใช้สองครั้ง คือ Poke Faces

1. คลิก `Speaker` สร้างทรงกระบอก `P05_Knob` Ø21.1 ยาว 10.6, Vertices 60 ตำแหน่ง −20, −46, 17 หมุน X 90°
2. ใน Edit Mode กด `Ctrl+R` ที่ผิวข้าง ตั้ง Number of Cuts เป็น 9 แล้วคลิกขวาเพื่อไม่ให้เลื่อน
3. กด `3` เลือกหน้าผิวข้างทั้งหมด (เลือกทุกหน้าแล้วกด `Shift` คลิกฝาหน้าและฝาหลังออก)
4. Face > Poke Faces ค่า Poke Offset 0
5. Face > Triangles to Quads ใส่ Max Face Angle 40° และ Max Shape Angle 40° ผิวจะกลายเป็นตารางเพชร
6. Face > Poke Faces อีกครั้ง คราวนี้ Poke Offset 0.46 mm
7. เลือกฝาหน้าและฝาหลัง กด `I` ใส่ Thickness 0.6 และ Depth 0.7
8. คลิก `Cutters` สร้างทรงกระบอก `CUT_Knob_Bore` Ø6.2 ยาว 16, Vertices 64 ตำแหน่ง −20, −40, 17 หมุน X 90° แล้วเจาะ `P05_Knob` ด้วยตัวนี้

{% include figure.html src="blender-speaker/06-knob.jpg" alt="ปุ่มหมุนสามขั้น ตารางสี่เหลี่ยม ตารางเพชร และลายแหลม" caption="หลังข้อ 2, หลังข้อ 5 และผลสุดท้าย" %}

## 7. ชิ้นส่วนกลมที่เหลือ

เริ่มจากตัวเจาะ `CUT_Button_Bore` ใน `Cutters` เป็นทรงกระบอก Ø6.2 ยาว 10, Vertices 64 ตำแหน่ง 18, −42, 17 หมุน X 90°

ที่เหลืออยู่ใน `Speaker` เป็นทรงกระบอก Vertices 64 ยกเว้นที่บอกไว้

| ชื่อ | Ø × ยาว | ตำแหน่ง | หมุน | modifier |
|---|---|---|---|---|
| `P06_Button` | 14 × 7 | 18, −45.5, 17 | X 90° | ลบมุม 0.6 แล้วเจาะด้วย `CUT_Button_Bore` |
| `P07_Collar` | 20 × 2 | 18, −41, 17 | X 90° | ลบมุม 0.3 แล้วเจาะด้วย `CUT_Controls` |
| `P08_Driver` | 52 × 3, Vertices 96 | 0, −36.5, 78 | X 90° | ลบมุม 0.3 |
| `P09_Connector` | 8 × 6 | 26, 43, 20 | X 90° | ลบมุม 0.3 |
| `P11_Pads` | 7 × 1.2 | −32, −32, 0.6 | – | ลบมุม 0.2 แล้ว Mirror แกน X, Y รอบ `P03_Base` |

**ขั้วต่อ `P09_Connector`**: ใน Edit Mode เลือกฝาหลัง (+Y) กด `I` Thickness 2.2 แล้ว `E` พิมพ์ −4.5

**ดอกลำโพง `P08_Driver`**: ใน Edit Mode

1. เลือกฝาหลัง (+Y) กด `I` Thickness 2.4 แล้ว `E` พิมพ์ 19
2. เลือกฝาหน้า (−Y) แล้วกด `I` หกครั้งต่อกัน ใส่ค่าตามนี้

| ครั้งที่ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Thickness | 3 | 0.5 | 4 | 11.2 | 2.5 | 2.5 |
| Depth | 0 | −1.4 | 0 | −3.6 | 1.2 | 0.5 |

{% include figure.html src="blender-speaker/07-round.jpg" alt="ดอกลำโพง ปุ่มหมุน และปุ่มกด ลอยอยู่กับฐาน" caption="ดอกลำโพงทั้งตัวมาจากทรงกระบอกเดียวกับ Inset" %}

## 8. สกรูแปดตัว

1. ใน `Speaker` สร้างทรงกระบอก `P10_Screws_Front` Ø4.4 ยาว 1.2, Vertices 32 ตำแหน่ง −33, −40.6, 43 หมุน X 90°
2. ใน Edit Mode เลือกฝาหลัง (+Y) กด `I` Thickness 1.1 แล้ว `E` พิมพ์ 2
3. ลบมุม 0.2 แต่ใช้ Segments 2
4. ใน `Cutters` สร้างกล่อง `CUT_Cross_1` ขนาด 2.4 × 1.2 × 0.55 และ `CUT_Cross_2` ขนาด 0.55 × 1.2 × 2.4 ทั้งคู่อยู่ที่ −33, −41.2, 43 แล้วเจาะหัวสกรูด้วยทั้งสองกล่อง
5. เลือกสกรู แล้ว Object > Convert > Mesh เพื่อรวม modifier เป็นรูปทรงจริง
6. กด `Alt+D` แล้ว `Esc` ตั้งชื่อตัวใหม่ `P10_Screws_Rear` พิมพ์ Location −34, 40.6, 6 และ Rotation 90°, 0°, 180°
7. ตัวหน้าเพิ่ม Mirror แกน X, Z รอบ `P02_Grille` ตัวหลังเพิ่ม Mirror แกน X, Z รอบ `P04_Rear`

{% include figure.html src="blender-speaker/08-screw.jpg" alt="สกรูหัวกลมมีร่องกากบาท" caption="สกรูตัวเดียว กลายเป็นแปดตัวด้วย Linked Duplicate กับ Mirror" %}

## 9. เครื่องหมายบนผิว

เครื่องหมายเป็นแผ่นแบน ลอยจากผิว 0.05 มม. จึงเปลี่ยนสีได้โดยไม่ต้องทำ texture ตรวจให้แน่ใจว่าเลือก `Speaker` อยู่ ไม่อย่างนั้นทุกแผ่นจะหายไปพร้อม `Cutters` ตอนเรนเดอร์

แผ่นสี่เหลี่ยมใช้ Mesh > Plane แล้วพิมพ์ขนาดที่ `N` > Dimensions แผ่นกลมใช้ Mesh > Circle ตั้ง Vertices 32 และ Fill Type เป็น N-Gon

| ชื่อ | รูปทรง | ตำแหน่ง | หมุน |
|---|---|---|---|
| `MARK_LED_1` | วงกลม Ø2 | −26.5, −40.05, 31 | X 90° |
| `MARK_LED_2` | วงกลม Ø2 | 10, −40.05, 31 | X 90° |
| `MARK_Dot` | วงกลม Ø0.9 | 18, −40.05, 3.5 | X 90° |
| `MARK_Knob` | วงกลม Ø1 | −25.5, −52.05, 11.5 | X 90° |
| `MARK_Tick_1` | แผ่น 0.6 × 2.2 | 18, −40.05, 31.5 | X 90° |
| `MARK_Tick_2` | แผ่น 0.6 × 1.4 | −8, −40.05, 7.5 | X 90° |
| `MARK_Strike` | แผ่น 21.4 × 1.2 | 40.06, 18, 18.5 | X 90°, Z 90° |

**เลข 1 และไอคอนปิดเสียง** อยู่ด้านขวา (+X) แต่ละอันเริ่มจาก Circle ที่ Vertices 6, Radius 5, Fill Type N-Gon, ตำแหน่ง 40.05, 0, 0, หมุน Y 90° แล้ว `Ctrl+A` > Rotation จากนั้นใน Edit Mode คลิกจุดทีละจุดวนไปทางเดียว และพิมพ์ค่า Global Y, Z ใน `N` (X คงไว้ที่ 40.05)

| จุดที่ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| `MARK_One` Y | −16.15 | −16.15 | −22.65 | −21.95 | −17.45 | −17.45 |
| `MARK_One` Z | 10.2 | 27.4 | 23.1 | 22.05 | 25 | 10.2 |
| `MARK_Mute` Y | 23.4 | 23.5 | 16 | 12.7 | 12.7 | 16 |
| `MARK_Mute` Z | 28.9 | 8.5 | 13.4 | 14.2 | 22.7 | 22.5 |

ที่ `MARK_Mute` เลือกหน้าเดียวที่มี กด `I` Thickness 1.2 แล้ว `X` > Faces จะเหลือเป็นเส้นกรอบ

{% include figure.html src="blender-speaker/09-markings.jpg" alt="ลำโพงประกอบครบ มีเลข 1 และไอคอนปิดเสียงที่ด้านขวา" caption="ประกอบครบทุกชิ้น" %}

## 10. ผิวเรียบและสีดินเหนียว

1. เลือก `P05_Knob` แล้ว Object > Shade Auto Smooth ใส่ Angle 14° เพื่อให้ลายเพชรยังคม
2. เลือก `P06` ถึง `P11` แล้ว Shade Auto Smooth ที่ 35° ใช้ 35° เพราะ Bevel สาม Segments ทำให้ขอบเอียงพอดี 30° ถ้าตั้ง 30° บางขอบจะคมบางขอบจะเรียบ
3. ให้ material ใหม่แต่ละชิ้น แก้เฉพาะ Base Color ให้ช่อง R, G, B เท่ากัน

| ค่า | ชิ้นส่วน |
|---|---|
| 0.7 | `P06_Button` |
| 0.62 | `P01_Shell`, `P02_Grille`, `P03_Base`, `P04_Rear` |
| 0.5 | มุมหน้าขวาของ `P03_Base` (ดูด้านล่าง) |
| 0.4 | สกรู |
| 0.35 | `P08_Driver` |
| 0.3 | `P05_Knob`, `P07_Collar`, `P09_Connector` |
| 0.25 | `P11_Pads` |
| 0.15 | `MARK_LED_1`, `MARK_LED_2` |
| 0.03 | เครื่องหมายอื่นทั้งหมด |

ที่ฐาน กด `+` เพิ่มช่อง material ที่สอง กด New ตั้งสี 0.5 แล้วเข้า Edit Mode เลือกทุกหน้าที่อยู่ขวา (X > 0) และหน้า (Y < 0) ของเส้นที่ตัดไว้ในขั้นที่ 2 แล้วกด Assign

## 11. เรนเดอร์ ambient occlusion

Ambient occlusion คือความมืดตามซอกที่แสงรอบทิศเข้าไม่ถึง ใช้ตรวจรูปทรงก่อนลงวัสดุได้ดี เพราะไม่มีไฟหรือเงาสะท้อนมาหลอกตา วิธีนี้ใช้ฉากขาวและปิดการสะท้อนต่อ

1. คลิก Scene Collection เพิ่ม Plane ขนาด 10 m ที่ 0, 0, 0 เป็นพื้น ใส่ material สี 0.8
2. เพิ่ม Camera ที่ 1627, −1570, 867 หมุน 70.2°, 0°, 46.1° ตั้ง Focal Length 365 mm แล้วกด `Ctrl+Numpad 0` ให้เป็นกล้องหลัก
3. World Properties ตั้ง Color เป็นขาว (1, 1, 1) Strength 1
4. Render Properties เลือก Cycles ตั้ง Render Max Samples 256 เปิด Denoise
5. Light Paths > Max Bounces > Total เป็น 0
6. Color Management ตั้ง View เป็น Standard และ Exposure 0.2
7. Output Properties ตั้ง Resolution 1200 × 1500
8. ใน Outliner ปิดรูปตาและรูปกล้องของ `Cutters` (ถ้าไม่เห็นรูปกล้อง เปิดจากปุ่ม Filter)
9. กด `F12`

## ตรวจงาน

<section class="key" markdown="1">
วัดเฉพาะ `P01` ถึง `P04` รวมกันต้องได้ 80 × 80 × 120 ถ้าไม่ตรง ให้ดูว่าลืม `Ctrl+A` > Scale ที่ชิ้นไหน เพราะ Bevel และ Solidify ใช้ scale ของวัตถุด้วย
</section>

ขั้นตอนทั้งหมดผ่านการเล่นซ้ำใน Blender 5.3.0 ด้วยคำสั่งเดียวกับในเมนู ทุกชิ้นออกมาปิดสนิทและขนาดตรง แต่เป็นการสั่งด้วยสคริปต์ ไม่ใช่การคลิกเมาส์ สคริปต์ `build_speaker.py` อยู่ในโฟลเดอร์เดียวกับไฟล์ `.blend` เปิดเทียบได้ถ้าติดขัด
