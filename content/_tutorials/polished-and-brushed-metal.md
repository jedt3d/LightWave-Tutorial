---
title: โลหะเงาและโลหะขัดลาย
description: ทำลูกบิดให้เป็นอะลูมิเนียม ขอบเงาวับ ตัวเป็นลายขัดละเอียด โดยไม่ใช้รูปภาพเลย
icon: ball-metal
date: 2027-01-02
order: 8
lesson: 7
lw_version: "2026.0"
tested: true
project: beginner-course
image: /content/images/polished-and-brushed-metal/result.jpg
sources:
  - { title: Principled BSDF, url: "https://docs.lightwave3d.com/2026/principled-bsdf.html" }
  - { title: Projections, url: "https://docs.lightwave3d.com/2026/projections.html" }
  - { title: Node Editor, url: "https://docs.lightwave3d.com/2026/node-editor.html" }
---

ลูกบิดจากบทที่ 2 จะกลายเป็นอะลูมิเนียมในบทนี้ ขอบเงาวับ ตัวกับหน้าเป็นลายขัด เราใช้ Principled BSDF ตัวเดิม แค่เปิดช่องเพิ่ม

{% include figure.html src="polished-and-brushed-metal/result.jpg" alt="ลูกบิดอะลูมิเนียม หน้าบนมีลายขัดเป็นเส้นตรง ขอบเงาวับ" caption="จบบทแล้วจะได้แบบนี้ ลายขัดบนหน้ากับรอบตัว และขอบที่ขัดเงา" %}

<aside class="analogy" markdown="1">
<p class="mini">นึกภาพแบบนี้</p>

ก้นหม้อใหม่มีแถบแสงหมุนตามเวลาเราเอียง นั่นคือรอยขัดเล็กๆ นับพันเส้นลากแสงให้ยืดออกไปทางเดียว เราจะทำแบบนั้นกับลูกบิด
</aside>

## 1. ทำให้เป็นโลหะ

1. เปิด Layout กด `+` แล้วโหลด `02_Knob.lwo`
2. กด `F5` เปิด Surface Editor
3. คลิกชื่อผิวทีละตัว แล้วใส่ค่าตามตาราง

| ผิว | Color | Metallic | Roughness | Anisotropic | Rotation |
|---|---|---|---|---|---|
| `Knob_Side` | `200 202 206` | `100%` | `30%` | `90%` | `0%` |
| `Knob_Face` | `200 202 206` | `100%` | `30%` | `90%` | `0%` |
| `Knob_Edge` | `200 202 206` | `100%` | `8%` | `0%` | ไม่แตะ |
| `Knob_Groove` | `28 28 30` | `0%` | `60%` | `0%` | ไม่แตะ |

Specular ปล่อยไว้ที่ `50%` ทุกผิว

**Metallic** มีแค่สองค่าที่ใช้จริง คือ `0%` กับ `100%` ของในโลกเป็นโลหะหรือไม่เป็น ไม่มีครึ่งๆ

{% include figure.html src="polished-and-brushed-metal/metallic.jpg" alt="ลูกบิดสามแบบ พลาสติกสีเทา โลหะเงา และโลหะด้าน" caption="สีเดียวกันหมด ซ้าย Metallic 0% กลาง Metallic 100% Roughness 5% ขวา Metallic 100% Roughness 40%" %}

**จะเห็น** ตัวซ้ายเป็นสีของตัวเอง ตัวกลางหน้าบนมืดเพราะสะท้อนห้องที่มืด โลหะไม่มีสีเนื้อ มันโชว์แค่ของรอบตัว

ถ้าโลหะดูดำ อย่าเพิ่งไปแก้สี ห้องของคุณยังไม่มีอะไรให้สะท้อน เราจะจัดไฟให้มันในบทที่ 9

## 2. บอกทิศของลายขัด

**Anisotropic** คือค่าที่ยืดแสงสะท้อนให้ยาวไปทางเดียว แต่ LightWave ต้องรู้ก่อนว่าทางไหน เราบอกมันด้วยโหนดจากกลุ่ม **Projections** ต่อเข้าช่อง `Projection`

| ผิว | โหนด | Axis | เพราะอะไร |
|---|---|---|---|
| `Knob_Side` | Cylindrical | Y | ผิวโค้งรอบแกนตั้ง |
| `Knob_Face` | Planar | Y | ผิวเรียบ มองจากข้างบน |

1. เลือก `Knob_Side` แล้วกด **Edit Node Graph**
2. เปิดกลุ่ม **Projections** ทางซ้าย เลือก **Cylindrical** แล้วกด **Add Selected Node(s)**
3. ลากสายจาก `Projection` ของ Cylindrical ไปเข้า `Projection` ของ Principled BSDF
4. ทำซ้ำกับ `Knob_Face` แต่ใช้ **Planar**

Axis เป็น Y มาให้แล้วทั้งคู่ แค่เช็กดู

{% include figure.html src="polished-and-brushed-metal/direction.jpg" alt="หน้าลูกบิดสามแบบ แสงเพี้ยนพุ่งเข้ามุมร่อง แสงยืดตั้งฉากกับร่อง และแสงยืดไปตามร่อง" caption="ยังไม่ใส่รอยขัด ซ้าย ไม่ต่อ Projection กลาง ต่อแล้ว Rotation 0% ขวา Rotation 50%" %}

**จะเห็น** ตัวซ้ายแสงพุ่งไปกองที่มุมร่อง นั่นคือไม่ได้ต่อ Projection พอต่อแล้วแสงเป็นแถบตรงสวย Rotation `50%` จะหมุนแถบไปอีกทาง เราใช้ `0%`

## 3. ใส่รอยขัด

แถบแสงมาแล้ว แต่ผิวยังเนียนเกิน เราจะใช้ Turbulence แบบบีบแบนให้กลายเป็นเส้น

1. อยู่ใน Node Editor ของผิวเดิม เปิด **3D Textures** เพิ่ม **Turbulence**
2. ลากสายจาก `Bump` ของ Turbulence ไปเข้า `Bump` ของ Principled BSDF
3. คลิกแท็บ **Node Flow** คลิก `Turbulence (1)` แล้วใส่ค่าตามตาราง
4. ทำให้ครบทั้งสองผิว

| ผิว | Small Scale | Frequencies | Bump Amplitude | Scale X | Scale Y | Scale Z |
|---|---|---|---|---|---|---|
| `Knob_Side` | `0.5` | `3` | `20%` | `50 mm` | `0.2 mm` | `50 mm` |
| `Knob_Face` | `0.5` | `3` | `20%` | `50 mm` | `50 mm` | `0.2 mm` |

{% include figure.html src="polished-and-brushed-metal/nodes-side.svg" alt="แผนผังโหนด Cylindrical ต่อเข้า Projection และ Turbulence ต่อเข้า Bump" caption="ผังของ Knob_Side ส่วน Knob_Face เหมือนกัน แค่เปลี่ยน Cylindrical เป็น Planar" %}

{% include figure.html src="polished-and-brushed-metal/panels.jpg" alt="แผงค่าของ Cylindrical และ Turbulence" caption="ค่าของ Knob_Side โปรแกรมโชว์ 0.2 mm เป็น 200 um เท่ากัน" %}

Scale คือขนาดของลายในแต่ละทิศ ทิศที่ใส่ `0.2 mm` คือความกว้างของเส้น อีกสองทิศยาว `50 mm` ลายก็เลยยืดเป็นเส้น

- ตัวลูกบิดบีบที่ Y ได้วงรอบตัว เหมือนกลึงมา
- หน้าบนบีบที่ Z ได้เส้นตรงขนานกับร่อง เหมือนลากกระดาษทราย

{% include figure.html src="polished-and-brushed-metal/scratches.jpg" alt="ลูกบิดก่อนและหลังใส่รอยขัด" caption="ซ้าย มีแต่ Anisotropic ขวา เพิ่มรอยขัดแล้ว" %}

**จะเห็น** เส้นละเอียดบนหน้า และแถบแสงข้างตัวแตกเป็นขีดเล็กๆ

<aside class="note" markdown="1">
<p class="box-title">ต้องใช้สองอย่างคู่กัน</p>

Anisotropic ยืดแสง ส่วน Bump ทำให้เห็นเป็นเส้น ถ้ามีแต่ Bump พอกล้องถอยออกไปเส้นจะเล็กจนหาย แล้วผิวกลับมาดูเหมือนโลหะพ่นทราย
</aside>

## 4. บันทึก

เลือกเมนู File > Save > **Save All Objects** เพราะวัสดุอยู่ในไฟล์วัตถุ

## ทำไมไม่ใช้วิธีเก่า

วิธีเก่าคือเอารูปถ่ายโลหะขัดมาแปะ แสงในรูปติดมากับรูป พอหมุนลูกบิดแสงก็ไม่ขยับตาม วิธีนี้ไม่ใช้รูปเลย หมุนของหรือย้ายไฟ แถบแสงก็เปลี่ยนเอง และซูมใกล้แค่ไหนก็ไม่แตก

## ติดตรงไหน แก้ตรงนี้

- **เปิด Anisotropic แล้วไม่เห็นอะไรเปลี่ยน** Roughness ต่ำไป ต้องมีความหยาบบ้าง เราใช้ `30%`
- **แสงเป็นเหลี่ยมหรือพุ่งเข้าจุดเดียว** ยังไม่ได้ต่อ Projection
- **ไม่เห็นเส้นขัดเลย** เช็กหน่วยของ Scale ถ้าพิมพ์ `0.2` เฉยๆ มันคือ 20 ซม.
- **เส้นวิ่งผิดทาง** ค่า `0.2 mm` อยู่ผิดช่อง ตัวใช้ Y หน้าใช้ Z
- **หน้าลูกบิดเป็นเม็ดๆ ตอนเรนเดอร์** ไม่ได้ทำวัสดุผิด มันคือ noise บทที่ 10 แก้ให้

## เช็กงานก่อนไปต่อ

- มีสามผิวที่ Metallic `100%` ร่องเป็น `0%`
- `Knob_Side` กับ `Knob_Face` มีสองสายต่อเข้า Projection และ Bump
- ขอบสะท้อนไฟเป็นรูปชัดๆ เพราะ Roughness แค่ `8%`

## เราลองจริงแค่ไหน

เราทำวัสดุนี้ใน LightWave 2026.0 ตั้งแต่ไฟล์ที่ได้จากบทที่ 2 ใช้ค่าตามตารางทุกตัว แล้วเปิดไฟล์มาอ่านค่าซ้ำ ทุกภาพเรนเดอร์จากไฟล์จริง แต่เราสั่งด้วยสคริปต์ ยังไม่ได้ลองลากสายด้วยเมาส์ ไฟล์ไว้เทียบคือ `02_Knob.lwo` ใน `assets/beginner-course/Objects/Surfaced`

<section class="key" markdown="1">
- Metallic ใช้แค่ 0% หรือ 100%
- Anisotropic ต้องมีโหนด Projection คู่กันเสมอ
- บีบ Scale ทิศเดียว ลายก็กลายเป็นเส้น
</section>

เหลือสองวัสดุที่แสงผ่านเข้าไปข้างในได้ ไปต่อที่[บทแก้วและยางที่แสงซึมผ่าน]({{ '/tutorials/glass-and-rubber/' | relative_url }})
