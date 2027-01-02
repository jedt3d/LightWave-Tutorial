---
title: ตั้งโปรแกรมให้พร้อม
description: ค้นคำสั่งด้วย Ctrl+Space ทำแท็บ Modern ของตัวเอง ตั้งคีย์ลัด และเลือกโฟลเดอร์งาน
icon: workspace
date: 2027-01-02
order: 1
lesson: 0
lw_version: "2026.0"
tested: true
project: beginner-course
image: /content/images/setup-workspace/modern-tab.jpg
sources:
  - { title: Customizing LightWave, url: "https://docs.lightwave3d.com/2026/customize-lightwave.html" }
  - { title: Default Keyboard Shortcuts, url: "https://docs.lightwave3d.com/2026/default-keyboard-shortcuts.html" }
---

บทนี้ยังไม่ปั้นอะไร เราจะจัดโต๊ะทำงานให้เรียบร้อยก่อน ใช้เวลาราว 15 นาที จบแล้วคุณจะมีแท็บเครื่องมือของตัวเองหนึ่งแท็บ คีย์ลัดใหม่สองปุ่ม และโฟลเดอร์งานที่ใช้ตลอดคอร์ส

{% include figure.html src="setup-workspace/modern-tab.jpg" alt="หน้าต่าง Configure Menus ข้างแท็บ Modern ที่มีเครื่องมือสิบตัว" caption="ผลลัพธ์ของบทนี้ แท็บ Modern รวมเครื่องมือปั้นทุกตัวที่คอร์สนี้ใช้บ่อย" %}

## 1. รู้จักสองโปรแกรม

LightWave มาเป็นคู่ และคุณจะสลับไปมาระหว่างสองโปรแกรมนี้ตลอด

| โปรแกรม | ใช้ทำอะไร | บทที่ใช้ |
|---|---|---|
| **Modeler** | ปั้นรูปทรง และตั้งชื่อผิว | 1 ถึง 5 |
| **Layout** | ใส่วัสดุ จัดแสง ตั้งกล้อง และ render | 6 ถึง 10 |

<aside class="analogy" markdown="1">
<p class="mini">นึกภาพแบบนี้</p>

Modeler คือโรงปั้น Layout คือสตูดิโอถ่ายภาพ ของที่ปั้นเสร็จจะถูกยกไปถ่ายในสตูดิโอ
</aside>

เปิด Modeler แล้วดูตามหมายเลข

{% include figure.html src="setup-workspace/modeler.jpg" alt="หน้าจอ Modeler มีหมายเลข 1 ถึง 5" caption="หน้าจอ Modeler 2026 ตอนเพิ่งเปิด ภาพหน้าจอในคอร์สนี้ไม่แสดงเส้นกริดและโมเดลในช่องมุมมอง ของคุณจะเห็น" %}

1. **แถบซ้าย** คำสั่งไฟล์อยู่บน เครื่องมือของแท็บที่เปิดอยู่อยู่ล่าง ตัวอักษรท้ายปุ่มคือคีย์ลัด
2. **แท็บ** เปลี่ยนชุดเครื่องมือทางซ้าย
3. **ช่องมุมมองสี่ช่อง** ปกติคือบน (Top), หลัง (Back), ขวา (Right) และ Perspective
4. **แถบล่าง** เลือกว่าจะจับอะไร จุด (Point) ขอบ (Edge) หรือหน้า (Polygon) และมีปุ่ม Numeric ที่เราจะใช้มากที่สุด
5. **เลเยอร์** ช่องเล็กๆ สิบช่องที่มุมขวาบน ใช้แยกชิ้นงานในไฟล์เดียวกัน

สัญลักษณ์หน้าปุ่มอ่านแบบนี้ `^` คือ Ctrl, `+` คือ Shift และ `*` คือ Alt เช่น `^B` คือ `Ctrl+B`

## 2. ค้นคำสั่งด้วย Ctrl+Space

จำคีย์เดียวนี้ก่อนก็เรียนทั้งคอร์สได้

1. วางเมาส์เหนือช่องมุมมองใดก็ได้ใน Modeler
2. กด `Ctrl+Space`
3. พิมพ์ `bev`
4. ใช้ลูกศรขึ้นลงเลือก แล้วกด `Enter` หรือกด `Esc` เพื่อปิด

{% include figure.html src="setup-workspace/search.jpg" alt="ช่องค้นคำสั่ง พิมพ์ bev เห็นรายการ Bevel หลายตัวพร้อมที่อยู่ในเมนู" caption="ผลค้นหาบอกที่อยู่ในเมนูและคีย์ลัดด้วย ค้นบ่อยๆ ก็จำเมนูได้เอง" %}

ใน Layout ก็ใช้คีย์เดียวกัน วิธีเก่าคือไล่หาทีละแท็บ ซึ่งช้ากว่าและต้องจำว่าคำสั่งอยู่ที่ไหน

## 3. เลือกโฟลเดอร์งาน

LightWave เรียกโฟลเดอร์งานว่า **Content Directory** ถ้าตั้งถูก ย้ายทั้งโฟลเดอร์ไปเครื่องอื่นแล้วไฟล์ยังหากันเจอ

1. สร้างโฟลเดอร์ชื่อ `LW-Course` ไว้ที่ไหนก็ได้
2. ข้างในสร้างอีกสี่โฟลเดอร์ `Objects`, `Scenes`, `Images`, `Renders`
3. เปิด Layout กด `Alt+F12` แล้วเลือกโฟลเดอร์ `LW-Course`
4. ใน Modeler ใช้ Load > Set Content Directory แล้วเลือกโฟลเดอร์เดียวกัน

<aside class="danger" markdown="1">
<p class="box-title">เลือกโฟลเดอร์แม่ ไม่ใช่ Objects</p>

Content Directory ต้องเป็น `LW-Course` ถ้าเลือก `LW-Course/Objects` ฉากจะหาไฟล์ไม่เจอเมื่อเปิดครั้งหน้า
</aside>

## 4. ตั้งค่าที่ควรตั้ง

ใน Modeler กด `O` (ตัว o ธรรมดา ไม่ต้องกด Shift) หน้าต่าง Preferences จะเปิดที่หมวด Modeler

{% include figure.html src="setup-workspace/preferences.jpg" alt="หน้าต่าง Preferences หมวด Modeler แสดง Unit System เป็น SI" caption="Preferences ของ Modeler หมวดอื่นอยู่ในรายการทางซ้าย" %}

1. **Unit System** เป็น `SI` ตามเดิม
2. **Auto Save Objects** เปลี่ยนจาก `Never` เป็นช่วงเวลาที่สบายใจ
3. ปิดหน้าต่าง

คอร์สนี้ไม่ต้องเปลี่ยน Default Unit เพราะเราจะพิมพ์หน่วยทุกครั้ง เช่น `200 mm` แบบนี้ได้ขนาดถูกเสมอไม่ว่าตั้งหน่วยไว้แบบไหน

## 5. ทำแท็บ Modern ของตัวเอง

เครื่องมือที่เราใช้บ่อยกระจายอยู่หลายแท็บ รวมไว้ที่เดียวจะเร็วกว่ามาก คู่มือแนะนำให้เพิ่มแท็บใหม่ ไม่ใช่รื้อเมนูเดิม เพื่อให้ยังทำตามคู่มือและบทเรียนอื่นได้

**สำรองเมนูเดิมก่อน**

1. ใน Modeler กด `Alt+F10` หน้าต่าง Configure Menus จะเปิด
2. กด Save แล้วตั้งชื่อ `factory` ถ้าจัดแล้วพัง กลับมากด Load ไฟล์นี้

**สร้างแท็บ**

{:start="3"}
3. ในรายการขวา คลิก `Main Menu`
4. กด New Group จะได้บรรทัดชื่อ New Group อยู่บนสุดของ Main Menu
5. คลิกบรรทัดนั้น กด Rename พิมพ์ `Modern` แล้วกด OK

**ใส่เครื่องมือ** ทำซ้ำสี่ขั้นนี้ทีละตัว

{:start="6"}
6. พิมพ์ชื่อในช่องค้นหาซ้ายบน แล้วกด `Tab`
7. คลิกชื่อคำสั่งในรายการซ้าย
8. คลิก `Modern` ในรายการขวา
9. กด Add

ตัวที่เพิ่มทีหลังจะอยู่บนสุด ถ้าอยากได้ลำดับเหมือนในภาพ ให้เพิ่มตามตารางนี้จากบนลงล่าง

| พิมพ์ค้นว่า | เลือกคำสั่ง | ใช้ในบท |
|---|---|---|
| `Chamfer` | Chamfer | 1, 2 |
| `Fillet` | Fillet Corners | 4 |
| `Rounder` | Rounder | 4 |
| `Lathe` | Lathe Tool | 2, 3 |
| `Knife` | Knife Tool | 5 |
| `Boolean` | Boolean CSG | 2 |
| `Bevel` | Bevel ในกลุ่ม Polygons | 4 |
| `Extrude` | Extrude Tool | 4 |
| `Rest` | Rest On Ground | 1 |
| `Box` | Box Tool ในกลุ่ม Create | 1, 2, 4, 5 |

{:start="10"}
10. กด Done แล้วคลิกแท็บ Modern ที่ซ้ายสุด ควรเห็นสิบปุ่ม

<aside class="note" markdown="1">
<p class="box-title">ชื่อคำสั่งเป็นสีจาง เพิ่มได้ไหม</p>

ได้ สีจางแปลว่าคำสั่งนั้นมีอยู่ในเมนูแล้วที่อื่น เพิ่มซ้ำในแท็บของเราได้ตามปกติ
</aside>

## 6. เพิ่มคีย์ลัดเฉพาะปุ่มที่ว่าง

Rounder กับ Fillet Corners ไม่มีคีย์ลัดมาให้ ส่วนใน Modeler ปุ่ม `Ctrl+F1` ถึง `Ctrl+F12` ว่างทั้งแถว เราจะใช้สองปุ่มแรก

1. กด `Alt+F9` เปิด Configure Keys
2. กด `Ctrl+F1` รายการขวาจะเลื่อนไปที่ปุ่มนั้นเอง ช่อง Command ต้องว่าง
3. พิมพ์ `Rounder` ในช่องค้นหา กด `Tab` แล้วคลิกคำสั่งทางซ้าย
4. กด Assign ชื่อ Rounder จะไปอยู่หลัง Ctrl-F1
5. ทำซ้ำกับ `Ctrl+F2` และ Fillet Corners
6. กด Done

{% include figure.html src="setup-workspace/keys.jpg" alt="หน้าต่าง Configure Keys เห็น Ctrl-F1 เป็น Rounder และกำลังเลือก Ctrl-F2" caption="Ctrl+F1 ตั้งแล้ว กำลังจะกด Assign ให้ Ctrl+F2" %}

ลองกด `Ctrl+F1` ถ้าหน้าต่าง Numeric ขึ้นหัวว่า `Numeric: Rounder` แปลว่าใช้ได้ กด `Enter` เพื่อวางเครื่องมือ

## 7. สามปุ่มที่ใช้ทุกบท

| ปุ่ม | ทำอะไร |
|---|---|
| `N` | เปิดหน้าต่าง Numeric ไว้พิมพ์ค่าตรงๆ **เปิดค้างไว้ตลอดคอร์ส** |
| `Enter` | ยืนยันและวางเครื่องมือ |
| `Ctrl+Z` | ย้อนกลับ ส่วน `Z` เฉยๆ คือทำซ้ำ |

เลื่อนดูโมเดลด้วยไอคอนสี่ตัวที่มุมขวาบนของแต่ละช่องมุมมอง กดค้างแล้วลาก เรียงจากซ้ายคือเลื่อน หมุน ซูม และขยายเต็มจอ ล้อเมาส์ซูมได้เช่นกัน ถ้าหลงทางกด `A` เพื่อให้เห็นงานทั้งหมด

## ข้อผิดพลาดที่เจอบ่อย

- **กดคีย์ลัดแล้วไม่เกิดอะไร** ดูว่า Caps Lock เปิดอยู่ไหม LightWave แยกตัวเล็กกับตัวใหญ่ คอร์สนี้เขียน `N` หมายถึงกดปุ่ม N เฉยๆ ถ้าต้องกด Shift จะเขียนว่า `Shift+N`
- **ปุ่ม Add หรือ Assign เป็นสีเทา** ต้องเลือกทั้งสองฝั่ง ซ้ายหนึ่งรายการ ขวาหนึ่งรายการ
- **กด Clear ใน Configure Keys** ปุ่มนี้ลบคีย์ลัดทั้งหมด ไม่ใช่ล้างช่องค้นหา

## ตรวจงาน

- กด `Ctrl+Space` พิมพ์ `cham` แล้วเห็น `Modern > Chamfer`
- แท็บ Modern มีสิบปุ่ม
- `Ctrl+F1` เปิด Rounder และ `Ctrl+F2` เปิด Fillet Corners
- โฟลเดอร์ `LW-Course` มีสี่โฟลเดอร์ย่อย และเป็น Content Directory ของทั้งสองโปรแกรม

<aside class="note" markdown="1">
<p class="box-title">ทดสอบแล้วแค่ไหน</p>

แท็บ คีย์ลัด การบันทึกเมนู และช่องค้นหา ทำจริงใน LightWave 2026.0 บน Windows ตามขั้นตอนข้างบน ส่วนแท็บ LW Workspaces คอร์สนี้ไม่ใช้ เพราะปุ่ม Save WorkSpace ใน Modeler ขึ้นข้อผิดพลาดของสคริปต์ในเครื่องที่ทดสอบ การสำรองด้วยปุ่ม Save ใน Configure Menus ใช้ได้ปกติ
</aside>

<section class="key" markdown="1">
- หาคำสั่งไม่เจอ กด `Ctrl+Space`
- เพิ่มของเราในที่ว่าง ไม่รื้อของเดิม
- เปิด Numeric ค้างไว้ และพิมพ์หน่วยทุกครั้ง
</section>

พร้อมแล้วไปปั้นชิ้นแรกกันที่[บทแท่นคอนกรีต]({{ '/tutorials/concrete-plinth/' | relative_url }})
