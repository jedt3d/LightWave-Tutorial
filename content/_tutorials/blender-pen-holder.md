---
title: ปั้นที่เสียบปากกาสามขา
description: ตัวถังจาก Convex Hull ขาจากแถบแบนแผ่นเดียว แล้วทำซ้ำสามขาด้วย Collection Instance
section: blender
topic: Blender 3D
icon: penholder
date: 2027-01-02
order: 102
permalink: /blender/pen-holder/
blender_version: "5.3"
tested: true
project: pen-holder-blender
sources:
  - { title: "Blender Manual: Solidify Modifier", url: "https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html" }
  - { title: "Blender Manual: Boolean Modifier", url: "https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/booleans.html" }
---

บทนี้ปั้นที่เสียบปากกาที่หน้าตาเหมือนหุ่นยนต์สามขา จุดสำคัญคือปั้นขาแค่ข้างเดียว อีกสองข้างเป็น instance แก้ต้นแบบครั้งเดียวเปลี่ยนทั้งสามขา ทำจบจะได้ภาพ ambient occlusion หนึ่งภาพ ส่วนวัสดุจริงไว้ทำต่อภายหลัง

{% include figure.html src="blender-pen-holder/11-ao.jpg" alt="ที่เสียบปากกาสามขาสีดินเหนียว มีปากกาหนึ่งด้าม" caption="ผลลัพธ์ของบทนี้ เรนเดอร์จากไฟล์ที่ทำตามขั้นตอนด้านล่าง" %}

## ข้อตกลงก่อนเริ่ม

ทุกตัวเลขเป็นมิลลิเมตร ด้านหน้าคือ −Y และแกนกลางของงานอยู่ที่ X = 0, Y = 0

| ในบทเขียนว่า | ให้ทำ |
|---|---|
| **กล่อง** ขนาด, ตำแหน่ง | `Shift+A` > Mesh > Cube แล้วกด `N` พิมพ์ Location, Rotation และ Dimensions ในแท็บ Item จากนั้น `Ctrl+A` > Scale |
| **ทรงกระบอก** Ø, ยาว, ตำแหน่ง | `Shift+A` > Mesh > Cylinder แล้วพิมพ์ค่าในกล่อง Adjust Last Operation มุมล่างซ้าย ช่อง Radius ใส่ครึ่งหนึ่งของ Ø |
| **ลบมุม** | Add Modifier > Generate > Bevel ใส่ Amount ตามที่บอก Segments 3 |
| **เจาะด้วย** ชื่อ | Add Modifier > Generate > Boolean เลือก Difference, Object เป็นชื่อนั้น, Solver เป็น Manifold |
| **รวมกับ** ชื่อ | เหมือนเจาะ แต่เลือก Union |
| **`I` หรือ `E`** ค่า | กดปุ่ม คลิกยืนยัน แล้วพิมพ์ค่าใน Adjust Last Operation |

ตั้งชื่อวัตถุตามที่เขียนไว้ (`F2`) และเพิ่ม modifier ตามลำดับที่อ่าน

## 1. เตรียมไฟล์

1. File > New > General แล้วลบทุกอย่างในฉาก (`A` แล้ว `X`)
2. Scene Properties > Units ตั้ง Unit System เป็น Metric และ Length เป็น Millimeters
3. กด `N` > View ตั้ง Clip Start เป็น 1 mm
4. ใน Outliner สร้าง collection ชื่อ `Body`, `Leg` และ `Cutters` ไว้ใต้ Scene Collection แล้วลบ `Collection` อันเดิมที่ว่างอยู่

ก่อนเพิ่มวัตถุทุกครั้ง ให้คลิก collection ที่ถูกต้องใน Outliner ก่อน ขั้นที่ 10 จะทำซ้ำทุกอย่างที่อยู่ใน `Leg` จึงต้องไม่มีของอื่นปน

## 2. ตัวถังจากทรงกระบอกหกอัน

ตัวถังเป็นสามเหลี่ยมมุมมนที่ด้านข้างโค้งนิดๆ วิธีที่เร็วที่สุดคือวางทรงกระบอกหกอัน แล้วให้ Convex Hull หุ้มให้

1. คลิก `Body` สร้างทรงกระบอก `Body` Ø20.4 ยาว 40.8, Vertices 64 ตำแหน่ง 0, 10.85, 49.7
2. กด `Tab` เข้า Edit Mode แล้วเพิ่มทรงกระบอกขนาดเดิมอีกห้าอัน Z 49.7 ทุกอัน

| | มุม 2 | มุม 3 | ข้าง 1 | ข้าง 2 | ข้าง 3 |
|---|---|---|---|---|---|
| X | −9.4 | 9.4 | 0 | 5.48 | −5.48 |
| Y | −5.43 | −5.43 | −6.33 | 3.17 | 3.17 |

{:start="3"}
3. กด `A` แล้ว Mesh > Convex Hull

{% include figure.html src="blender-pen-holder/02-cylinders.jpg" alt="ทรงกระบอกหกอันซ้อนกันเป็นสามเหลี่ยม" caption="ก่อนสั่ง Convex Hull" %}

**ร่องรอบฐาน**

1. กด `Ctrl+R` รอบตัวถังหนึ่งเส้น พิมพ์ Median Z แบบ Global เป็น 33.6 แล้วทำอีกเส้นที่ 34.7 ตัดทีละเส้น เพราะถ้าตัดพร้อมกันจะพิมพ์ค่าแยกกันไม่ได้
2. เลือกวงหน้าแคบระหว่างสองเส้น (`Alt` คลิกในโหมดหน้า)
3. กด `Alt+E` > Extrude Faces Along Normals พิมพ์ −1
4. ออกจาก Edit Mode แล้ว `Ctrl+A` > Location เพื่อย้าย origin มาที่แกนกลาง

## 3. รูปากกาและเลข 03

1. คลิก `Cutters` สร้างทรงกระบอก `CUT_Pen_Holes` Ø13 ยาว 40, Vertices 64 ตำแหน่ง 0, 10.85, 54 แล้วเข้า Edit Mode เพิ่มอีกสองอันที่ −9.4, −5.43, 54 และ 9.4, −5.43, 54
2. ที่ `Body` เจาะด้วย `CUT_Pen_Holes` แล้วลบมุม 0.6 ตามลำดับนี้ Bevel จะมนขอบรูให้ด้วย
3. ใน `Cutters` เพิ่ม Text ตำแหน่ง 4.6, −16.13, 44.6 หมุน 90°, 0°, 5.5° ตั้งชื่อ `CUT_Number` แล้วแก้ข้อความเป็น 03
4. ใน Object Data Properties ตั้ง Size 0.014 (ช่องนี้ไม่มีหน่วย จึงพิมพ์เป็นเมตร), Offset −0.25 mm, Extrude 0.6 mm และ Alignment เป็น Center ทั้งแนวนอนและแนวตั้ง (Middle)
5. Object > Convert > Mesh แล้วเข้า Edit Mode กด `A`, `M` > By Distance ใส่ 0.01 mm
6. ที่ `Body` เจาะด้วย `CUT_Number` ให้อยู่ล่างสุด

{% include figure.html src="blender-pen-holder/03-body.jpg" alt="ตัวถังสามเหลี่ยมมุมมน มีสามรูและเลข 03" caption="Bevel อยู่หลังรูแต่ก่อนตัวเลข ตัวเลขจึงยังคม" %}

<aside class="note" markdown="1">
<p class="box-title">อย่าข้าม By Distance</p>

ตัวอักษรที่แปลงเป็น mesh มีจุดซ้อนที่ขอบ ผิวจึงไม่ปิด และ Solver แบบ Manifold ต้องการผิวปิด
</aside>

## 4. คอ ชาม วงแหวน และปากกา

เริ่มจากตัวเจาะ `CUT_Ring` ใน `Cutters` เป็นทรงกระบอก Ø25.8 ยาว 8, Vertices 96 ตำแหน่ง 0, 0, 20.9 แล้วสร้างที่เหลือใน `Body`

| ชื่อ | รูปทรง | ตำแหน่ง | modifier |
|---|---|---|---|
| `Neck` | ทรงกระบอก Ø25.6 ยาว 10.4, Vertices 64 | 0, 0, 24.4 | ลบมุม 0.3 |
| `Bowl` | UV Sphere รัศมี 11.9, Segments 64, Rings 32 | 0, 0, 19.9 | – |
| `Ring` | ทรงกระบอก Ø34 ยาว 3, Vertices 96 | 0, 0, 20.9 | เจาะด้วย `CUT_Ring` แล้วลบมุม 0.4 |
| `Pen` | ทรงกระบอก Ø10.5 ยาว 138.8, Vertices 64 | −9.4, −5.43, 103.6 | ลบมุม 0.8 |

**ปลอกปากกา**: ใน Edit Mode ของ `Pen` ตัด `Ctrl+R` ที่ Global Z 160 และ 161 เลือกวงหน้าระหว่างกลาง `Alt+E` > Extrude Faces Along Normals −0.3 แล้วเลือกเฉพาะฝาบนสุดที่ Z 173 กด `S` `Shift+Z` พิมพ์ 0.94

**หมุนตัวถัง**: เลือก `CUT_Pen_Holes`, `CUT_Number`, `Pen` แล้ว `Shift` คลิก `Body` เป็นตัวสุดท้าย กด `Ctrl+P` > Object (Keep Transform) จากนั้นพิมพ์ Rotation Z ของ `Body` เป็น −54° รู ตัวเลข และปากกาจะหมุนตาม

{% include figure.html src="blender-pen-holder/04-core.jpg" alt="ตัวถังบนคอ วงแหวน และชามครึ่งทรงกลม" caption="แกนกลางของงาน" %}

## 5. แผ่นขาจากแถบเดียว

เทคนิคนี้จะใช้สามครั้ง: วาดแถบครึ่งซ้ายขวา ให้ Mirror เติมอีกครึ่ง และให้ Solidify เติมความหนา

1. คลิก `Leg` แล้ว `Shift+A` > Mesh > Grid ตั้ง X Subdivisions 1, Y Subdivisions 4, Size 20 mm ตำแหน่ง 0, 0, 0 ตั้งชื่อ `Leg`
2. กด `Numpad 7` มองจากบน จะเห็นห้าแถว แถวละสองจุด เข้า Edit Mode แล้วพิมพ์ตำแหน่ง Global ตามตาราง แถวที่ 1 คือแถวบนสุดในภาพ (+Y) จุดซ้ายใช้ X = 0 เสมอ จุดขวาใช้ X ในตาราง

| แถว | X จุดขวา | Y ทั้งคู่ | Z ทั้งคู่ |
|---|---|---|---|
| 1 | 7.2 | −32 | 60.2 |
| 2 | 11 | −36.6 | 56.1 |
| 3 | 11.2 | −50 | 44.2 |
| 4 | 10.8 | −51.4 | 36 |
| 5 | 8 | −47.4 | 6.8 |

{:start="3"}
3. เพิ่ม Mirror แกน X แล้ว Solidify ใส่ Thickness 5.2 ติ๊ก Even Thickness
4. Object > Convert > Mesh
5. ใน Edit Mode กด `2` เลือกขอบยาวของหน้านอก ข้างละสี่เส้น รวมแปดเส้น กด `Ctrl+B` ตั้ง Width 1.65, Segments 1
6. เพิ่ม Bevel ใส่ Amount 0.35, Segments 2, Angle 10°

{% include figure.html src="blender-pen-holder/05-leg.jpg" alt="แผ่นขาสามขั้น แถบแบน แผ่นหนา และแผ่นลบมุม" caption="หลังข้อ 2 (เปิด Mirror), หลังข้อ 4 และหลังข้อ 6" %}

<aside class="note" markdown="1">
<p class="box-title">ความหนาต้องพอกเข้าด้านใน</p>

ถ้า Solidify พอกออกด้านนอก แปลว่าทิศของหน้ากลับด้าน เข้า Edit Mode กด `A` แล้ว Mesh > Normals > Flip
</aside>

## 6. แผ่นเข่าและหลุมรับ

ทำแถบแบบเดียวกันอีกสองแถบ คราวนี้ Y Subdivisions 3 ได้สี่แถว

| แถว | `Insert` X, Y, Z | `CUT_Pocket` X, Y, Z |
|---|---|---|
| 1 | 4.3, −46.56, 47.25 | 4.65, −46.3, 47.5 |
| 2 | 4.3, −50, 44.2 | 4.65, −50, 44.2 |
| 3 | 4.3, −51.4, 36 | 4.65, −51.4, 36 |
| 4 | 3.1, −50.59, 30.06 | 3.5, −50.54, 29.7 |

1. `Insert` อยู่ใน `Leg`: Mirror แกน X, Solidify Thickness 2.8, Offset 0.5, Even Thickness แล้ว Bevel Amount 0.7, Segments 1
2. `CUT_Pocket` อยู่ใน `Cutters`: Mirror แกน X, Solidify Thickness 4.8, Offset 0.667, Even Thickness
3. ที่ `Leg` เจาะด้วย `CUT_Pocket`

Offset ที่เป็นบวกทำให้ความหนาล้นออกทั้งสองฝั่งของแถบ แผ่นเข่าจึงจมในขาเล็กน้อยและนูนพ้นผิว

## 7. ช่อง ร่อง และเส้นบนขา

สร้างกล่องสี่ก้อนใน `Cutters` ทุกก้อนหมุน X 41.6° ให้ขนานกับหน้าเอียงของขา

| ชื่อ | ขนาด | ตำแหน่ง |
|---|---|---|
| `CUT_Panel` | 9.2 × 10.1 × 1 | 0, −40.09, 53 |
| `slot` | 5.4 × 0.6 × 1 | 0, −45.36, 48.32 |
| `line1` | 0.4 × 8.1 × 0.9 | 0.65, −32.83, 59.44 |
| `line2` | 0.4 × 8.1 × 0.9 | −0.65, −32.83, 59.44 |

1. เลือกทั้งสี่ก้อน ให้ `CUT_Panel` เป็นตัวสุดท้าย กด `Ctrl+J`
2. เพิ่ม Plane `CUT_Frame` ตำแหน่ง 0, −49.16, 19.65 หมุน X 97.8° Dimensions 8.05 × 9.65 แล้ว `Ctrl+A` > Scale
3. ใน Edit Mode กด `A` แล้ว `Ctrl+Shift+B` (ลบมุมที่จุด) Width 1.3, Segments 4
4. กด `3` เลือกหน้าเดียวที่มี กด `I` Thickness 0.65 แล้ว `X` > Faces เหลือเป็นกรอบ
5. กด `A` แล้ว Mesh > Bisect ลากเส้นผ่านกรอบ จากนั้นพิมพ์ใน Adjust Last Operation ให้ Plane Point X เป็น 1.6 และ Plane Normal เป็น 1, 0, 0 ทำซ้ำที่ X = −1.6 แล้วลบหน้าที่อยู่ระหว่างกลาง เหลือเป็นวงเล็บสองข้าง
6. เพิ่ม Solidify Thickness 1, Offset 0, Even Thickness
7. ที่ `Leg` เจาะด้วย `CUT_Panel` แล้ว `CUT_Frame`

{% include figure.html src="blender-pen-holder/07-details.jpg" alt="แผ่นขามีช่องสี่เหลี่ยม ร่องเส้นคู่ และร่องรูปวงเล็บ" caption="สีแดงคือตัวเจาะ" %}

## 8. เท้า ส้น และหูยึด

ชิ้นที่จะรวมเข้ากับขาเก็บใน `Cutters` เหมือนกัน เพราะไม่ต้องแสดงเอง

1. กล่อง `ADD_Foot` ขนาด 13 × 5.5 × 7.4 ตำแหน่ง 0, −45.75, 3.7 ใน Edit Mode เลือกหน้าล่าง กด `S` แล้วตั้ง Scale X 0.72, Y 0.7 จากนั้นลบมุม 0.4
2. กล่อง `ADD_Heel` ขนาด 6.8 × 6.1 × 6.2 ตำแหน่ง 0, −42, 5.3 ลบมุม 0.5
3. ทรงกระบอก `ADD_Boss` Ø8.6 ยาว 7.4, Vertices 48 ตำแหน่ง 0, −36.4, 42.6 หมุน Y 90° ใน Edit Mode เพิ่ม Cube ตั้ง Size 1 mm, Location 0, −45.5, 40 กด `S` แล้ว `Enter` พิมพ์ Scale 7.4, 2, 10 ใน Adjust Last Operation แล้วกด `A` และ Mesh > Convex Hull
4. ทรงกระบอก `CUT_Bolts` Ø3.2 ยาว 20, Vertices 32 ตำแหน่ง 0, −36.4, 42.6 หมุน Y 90° ทำอีกอันชื่อ `low` ที่ 0, −32.4, 27.2 แล้วเลือก `low` ตามด้วย `CUT_Bolts` กด `Ctrl+J`
5. กล่อง `CUT_Gap` ขนาด 4.4 × 20 × 12 ตำแหน่ง 0, −34.3, 42
6. ที่ `ADD_Boss` เจาะด้วย `CUT_Gap` แล้ว `CUT_Bolts`
7. ที่ `Leg` รวมกับ `ADD_Foot`, `ADD_Heel` และ `ADD_Boss`

{% include figure.html src="blender-pen-holder/08-leg.jpg" alt="ด้านหลังของขา เห็นหูยึดสองข้างและเท้า" caption="ขาจากด้านใน" %}

## 9. ข้อต่อ แขน และน็อต

**ข้อต่อ** (`Link` อยู่ใน `Leg` ที่เหลืออยู่ใน `Cutters`) ทรงกระบอกทุกอันใช้ Vertices 48 หมุน Y 90°

1. `Link` Ø6.6 ยาว 4.1 ที่ 0, −36.4, 42.6 ใน Edit Mode เพิ่มทรงกระบอก Ø5 ยาว 4.1 ที่ 0, −32.4, 27.2 กด `A` แล้ว Convex Hull
2. `ADD_Fork` Ø8.6 ยาว 7.4 ที่ 0, −32.4, 27.2 ใน Edit Mode เพิ่ม Ø5.2 ยาว 7.4 ที่ 0, −34.2, 34.2 กด `A` แล้ว Convex Hull
3. กล่อง `CUT_Fork` ขนาด 4.3 × 15 × 10 ตำแหน่ง 0, −29.8, 27.2
4. ที่ `Link` รวมกับ `ADD_Fork` แล้วเจาะด้วย `CUT_Fork` และ `CUT_Bolts`

**แขน** ใช้เทคนิคแถบเป็นครั้งที่สาม

1. ใน `Leg` สร้าง Grid `Arm` แบบ X Subdivisions 1, Y Subdivisions 4 แล้วพิมพ์ค่าตามตาราง
2. เพิ่ม Mirror แกน X, Subdivision Surface (Viewport 3, Render 3) และ Solidify Thickness 2.6, Offset 0, Even Thickness
3. ใน `Cutters` สร้างทรงกระบอก `ADD_Knuckle` Ø7 ยาว 3.9, Vertices 48 ที่ 0, −32.4, 27.2 หมุน Y 90°
4. ที่ `Arm` รวมกับ `ADD_Knuckle` แล้วเจาะด้วย `CUT_Bolts`

| แถว | X จุดขวา | Y ทั้งคู่ | Z ทั้งคู่ |
|---|---|---|---|
| 1 | 7 | −14 | 20.9 |
| 2 | 4.8 | −17 | 20.9 |
| 3 | 2.6 | −20.5 | 21.8 |
| 4 | 1.95 | −25 | 24.8 |
| 5 | 1.95 | −31 | 26.9 |

**น็อต**

1. ใน `Leg` สร้างทรงกระบอก `Bolt_Upper` Ø6.4 ยาว 4, Vertices 48 ที่ 5.7, −36.4, 42.6 หมุน Y 90°
2. ใน Edit Mode เลือกฝาด้านใน (−X) กด `I` Thickness 1.7 แล้ว `E` พิมพ์ 3
3. ลบมุม 0.4
4. ใน `Cutters` สร้างทรงกระบอก `CUT_Hex` Ø3.5 ยาว 4, Vertices 6 ที่ 7.9, −36.4, 42.6 หมุน Y 90° แล้วเจาะน็อตด้วยตัวนี้
5. Object > Convert > Mesh แล้วเพิ่ม Mirror แกน X เลือก Mirror Object เป็น `Leg`
6. กด `Alt+D` แล้ว `Esc` ตั้งชื่อ `Bolt_Lower` พิมพ์ Location 5.7, −32.4, 27.2 Mirror ติดมาด้วยอยู่แล้ว

{% include figure.html src="blender-pen-holder/09-joint.jpg" alt="ข้อต่อสองชั้นกับน็อตหัวหกเหลี่ยมและแขนโค้ง" caption="ข้อต่อหนึ่งชุด" %}

<aside class="note" markdown="1">
<p class="box-title">Mirror เชื่อมจุดที่ใกล้กันเอง</p>

ค่า Merge เริ่มต้นคือ 1 มม. ซึ่งใหญ่มากสำหรับงานชิ้นเล็ก ถ้าก้านน็อตสองฝั่งยาวจนเกือบชนกัน จุดจะถูกรวมแล้วผิวเปิด บทนี้จึงใช้ก้านยาว 3
</aside>

## 10. ผิวเรียบ สีดินเหนียว และอีกสองขา

1. เลือก `Leg` และ `Insert` แล้ว Object > Shade Auto Smooth ที่ 20° ชิ้นอื่นทั้งหมดใน `Body` และ `Leg` ใช้ 35° เพราะ Bevel สาม Segments ทำให้ขอบเอียงพอดี 30° ถ้าตั้ง 30° บางขอบจะคมบางขอบจะเรียบ
2. ให้ material ใหม่แต่ละชิ้น แก้เฉพาะ Base Color ให้ช่อง R, G, B เท่ากัน ถ้ามีช่องว่างอยู่แล้วในรายการ ให้ใช้ช่องนั้น

| ค่า | ชิ้นส่วน |
|---|---|
| 0.7 | `Body`, `Neck`, `Bowl`, `Leg` |
| 0.33 | `Ring`, `Link`, `Arm` |
| 0.2 | `Insert` |
| 0.12 | `Pen` |
| 0.1 | น็อต |

{:start="3"}
3. คลิก Scene Collection แล้ว `Shift+A` > Collection Instance > `Leg` ตำแหน่ง 0, 0, 0 หมุน Z 120° ตั้งชื่อ `Leg_2`
4. ทำอีกครั้ง หมุน Z 240° ตั้งชื่อ `Leg_3`

{% include figure.html src="blender-pen-holder/10-legs.jpg" alt="ที่เสียบปากกาครบสามขา" caption="ลองแก้ Amount ของ Bevel ที่ Leg แล้วดูอีกสองขาเปลี่ยนตาม" %}

## 11. เรนเดอร์ ambient occlusion

Ambient occlusion คือความมืดตามซอกที่แสงรอบทิศเข้าไม่ถึง ใช้ตรวจรูปทรงก่อนลงวัสดุได้ดี วิธีนี้ใช้ฉากขาวและปิดการสะท้อนต่อ

1. คลิก Scene Collection เพิ่ม Plane ขนาด 10 m ที่ 0, 0, 0 เป็นพื้น ใส่ material สี 0.8
2. เพิ่ม Camera ที่ −275.8, −473.7, 363.6 หมุน 62.15°, 0°, −30° ตั้ง Focal Length 102 mm แล้วกด `Ctrl+Numpad 0` ให้เป็นกล้องหลัก
3. World Properties ตั้ง Color เป็นขาว (1, 1, 1) Strength 1
4. Render Properties เลือก Cycles ตั้ง Render Max Samples 256 เปิด Denoise
5. Light Paths > Max Bounces > Total เป็น 0
6. Color Management ตั้ง View เป็น Standard และ Exposure 0.1
7. Output Properties ตั้ง Resolution 1200 × 1500
8. ใน Outliner ปิดรูปตาและรูปกล้องของ `Cutters` (ถ้าไม่เห็นรูปกล้อง เปิดจากปุ่ม Filter)
9. กด `F12`

## ตรวจงาน

<section class="key" markdown="1">
ขาแตะพื้นที่ Z = 0 ปากตัวถังอยู่ที่ Z = 70.1 และปลายปากกาอยู่ที่ Z = 173 ถ้าขาลอยหรือจม ให้ตรวจตาราง Z ในขั้นที่ 5 และตำแหน่งของ `ADD_Foot`
</section>

ขนาดทั้งหมดวัดจากภาพถ่ายโดยถือว่าตัวถังกว้าง 38 มม. ส่วนที่ภาพมองไม่เห็นเป็นการประมาณ ถ้าจะทำของจริงให้วัดจากชิ้นงานก่อน

ขั้นตอนทั้งหมดผ่านการเล่นซ้ำใน Blender 5.3.0 ด้วยคำสั่งเดียวกับในเมนู และทุกชิ้นออกมาปิดสนิท แต่เป็นการสั่งด้วยสคริปต์ ไม่ใช่การคลิกเมาส์ สคริปต์ `build_pen_holder.py` อยู่ในโฟลเดอร์เดียวกับไฟล์ `.blend` เปิดเทียบได้ถ้าติดขัด
