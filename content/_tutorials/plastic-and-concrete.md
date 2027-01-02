---
title: พลาสติกและคอนกรีต
description: เปลี่ยนกล่องเป็นพลาสติกและแท่นเป็นคอนกรีต ด้วยวัสดุตัวเดียวคือ Principled BSDF
icon: ball-plastic
date: 2027-01-02
order: 7
lesson: 6
lw_version: "2026.0"
tested: true
project: beginner-course
image: /content/images/plastic-and-concrete/result.jpg
sources:
  - { title: Principled BSDF, url: "https://docs.lightwave3d.com/2026/principled-bsdf.html" }
  - { title: Surface Editor, url: "https://docs.lightwave3d.com/2026/surface-editor.html" }
  - { title: Node Editor, url: "https://docs.lightwave3d.com/2026/node-editor.html" }
---

โมเดลเรายังเป็นสีเทาทุกชิ้น บทนี้ย้ายมาที่ **Layout** แล้วเปลี่ยนกล่องเป็นพลาสติก เปลี่ยนแท่นเป็นคอนกรีต ใช้วัสดุตัวเดียวทั้งสองอย่าง ชื่อ **Principled BSDF**

{% include figure.html src="plastic-and-concrete/result.jpg" alt="กล่องพลาสติกสีส้มฝาสีครีมวางบนแท่นคอนกรีตที่มีรูพรุนเล็กๆ" caption="จบบทแล้วจะได้แบบนี้ กล่องจากบทที่ 4 วางบนแท่นจากบทที่ 1" %}

<aside class="analogy" markdown="1">
<p class="mini">นึกภาพแบบนี้</p>

Principled BSDF เหมือนโต๊ะเครื่องปรุงที่มีทุกขวด พลาสติก คอนกรีต โลหะ แก้ว ยาง ใช้โต๊ะเดียวกันหมด ต่างกันแค่เปิดขวดไหน วันนี้เราเปิดสามขวด
</aside>

## 1. โหลดของเข้า Layout

1. เปิด Layout เช็กว่า Content Directory ชี้ไปที่ `LW-Course` ตามที่ตั้งไว้ในบทที่ 0
2. กด `+` (Load Object) เลือก `04_Box.lwo` แล้วทำซ้ำกับ `01_Plinth.lwo`
3. กด `F5` เปิด **Surface Editor**

**จะเห็น** ชื่อผิวทางซ้ายตรงกับที่ตั้งไว้ใน Modeler คือ `Box_Body`, `Box_Lid` และ `Plinth_Concrete` ช่อง Material เขียนว่า Principled BSDF ทุกตัว

## 2. พลาสติก

คลิกชื่อผิวทางซ้าย แล้วใส่ค่าตามตาราง ช่องอื่นไม่ต้องแตะ

| ผิว | Color | Roughness | Specular |
|---|---|---|---|
| `Box_Body` | `214 88 44` | `35%` | `50%` |
| `Box_Lid` | `236 230 218` | `35%` | `50%` |

{% include figure.html src="plastic-and-concrete/surface.jpg" alt="หน้าต่าง Surface Editor เลือกผิว Box_Body แสดงค่า Color 214 88 44 Roughness 35 Specular 50" caption="1 เลือกผิว 2 สามช่องที่ใช้ ที่เหลือเป็นค่าที่มากับโปรแกรม" %}

แต่ละช่องทำอะไร

| ช่อง | ทำอะไร |
|---|---|
| Color | สีเนื้อของวัสดุ |
| Roughness | ความหยาบที่เล็กจนตามองไม่เห็น เลขน้อย เงาสะท้อนคม เลขมาก เงาสะท้อนเบลอจนดูด้าน |
| Specular | เงาสะท้อนแรงแค่ไหน พลาสติกกับของทั่วไปใช้ 50% ได้เลย |

{% include figure.html src="plastic-and-concrete/roughness.jpg" alt="กล่องเดียวกันสามแบบ เงาสะท้อนบนฝาคมที่สุดทางซ้ายและหายไปทางขวา" caption="Roughness 5%, 35% และ 80% ค่าอื่นเท่ากันหมด ดูแถบสะท้อนบนฝา" %}

**จะเห็น** ที่ 5% ไฟสะท้อนเป็นแผ่นขอบคมบนฝา ที่ 35% เหลือแสงนุ่มๆ ตามขอบ ที่ 80% แทบไม่เห็นเงาสะท้อน

อยากให้พลาสติกดูแพงหรือดูถูก ลองปรับ Roughness ก่อน อย่าเพิ่งไปเปลี่ยนสี

<aside class="note" markdown="1">
<p class="box-title">อย่าใช้สีขาว 255</p>

ของขาวจริงๆ ไม่ได้สะท้อนแสงกลับมาครบร้อย ฝากล่องเลยใช้แค่ 236 ถ้าใช้ 255 ผิวจะสว่างจนแบน มองไม่ค่อยเห็นเงา
</aside>

## 3. คอนกรีต เริ่มจากค่าพื้น

เลือก `Plinth_Concrete` แล้วใส่ค่าตามตาราง

| ผิว | Color | Roughness | Specular |
|---|---|---|---|
| `Plinth_Concrete` | `117 115 107` | `75%` | `30%` |

**จะเห็น** แท่นสีเทาด้านๆ แต่เรียบเหมือนกระดาษแข็ง ยังขาดรอยด่างกับรูพรุน

## 4. ต่อโหนดสองตัว

**โหนด** คือกล่องเล็กๆ ที่ส่งค่าผ่านสายไปเข้าช่องของวัสดุ แทนที่จะเป็นสีเดียวทั้งก้อน เราให้ลายเป็นคนบอกสี

1. เลือก `Plinth_Concrete` แล้วกดปุ่ม **Edit Node Graph**
2. เปิดกลุ่ม **3D Textures** ทางซ้าย เลือก **Turbulence** แล้วกด **Add Selected Node(s)**
3. ทำแบบเดียวกันกับ **Crust**
4. ลากสายสองเส้นตามตาราง

   | จาก | ไปเข้า |
   |---|---|
   | `Color` ของ Turbulence | `Color` ของ Principled BSDF |
   | `Bump` ของ Crust | `Bump` ของ Principled BSDF |

{% include figure.html src="plastic-and-concrete/nodes.svg" alt="แผนผังโหนด Turbulence ต่อเข้า Color และ Crust ต่อเข้า Bump ของ Principled BSDF" caption="ลากแค่สองสาย ส่วนสาย Material มีมาให้แล้ว" %}

Turbulence ทำรอยด่าง ส่วน Crust ทำเม็ดเล็กๆ ที่เดี๋ยวเราจะกลับค่าให้เป็นรู

## 5. บอกขนาดจริงของลาย

ขั้นนี้สำคัญสุดในบท ลายใหม่ทุกตัวมีขนาด 1 เมตร แต่แท่นเรากว้างแค่ 20 ซม. ถ้าไม่แก้จะแทบไม่เห็นลายเลย

1. คลิกแท็บ **Node Flow** ทางซ้ายบน
2. คลิกชื่อโหนดเพื่อดูค่า ถ้าแผงค่าไม่ขึ้น กดลูกศรมุมขวาบนของหน้าต่าง
3. ใส่ค่าตามตาราง ช่องที่ไม่มีในตารางไม่ต้องแตะ

**Turbulence (1)** รอยด่าง

| ช่อง | ค่า |
|---|---|
| Bg Color | `77 74 69` |
| Fg Color | `117 115 107` |
| Small Scale | `0.6` |
| Contrast | `0%` |
| Frequencies | `6` |
| Scale X, Y, Z | `40 mm` ทั้งสามช่อง |

**Crust (1)** รูพรุน

| ช่อง | ค่า |
|---|---|
| Width | `20%` |
| Contrast | `50%` |
| Bump Amplitude | `-300%` |
| Scale X, Y, Z | `15 mm` ทั้งสามช่อง |
| Rotation H | `30` |
| Rotation P | `20` |
| Rotation B | `15` |

{% include figure.html src="plastic-and-concrete/panels.jpg" alt="แผงค่าของโหนด Turbulence และ Crust" caption="ซ้าย Turbulence ขวา Crust ช่อง Rotation ของ Crust อยู่ในแท็บถัดจาก Position" %}

- **Bump Amplitude ติดลบ** กลับเม็ดนูนให้เป็นรูบุ๋ม
- **Rotation** เอียงลาย รูจะได้ไม่เรียงเป็นแถวตรงกับขอบแท่น

{% include figure.html src="plastic-and-concrete/concrete.jpg" alt="ผิวแท่นสี่แบบ เรียบ มีด่าง มีด่างและรู และลายขนาดผิด" caption="จากซ้าย ค่าพื้น เพิ่มรอยด่าง เพิ่มรู ส่วนภาพสุดท้ายคือลืมแก้ Scale ปล่อยไว้ 1 m เลยเหลือรอยบุ๋มยักษ์รอยเดียว" %}

**จะเห็น** รอยด่างจางๆ กว้างราว 3 ถึง 4 ซม. กับรูเล็กกระจายทั่วผิว ใน Surface Editor ช่อง Color จะจางลง แปลว่ามีสายคุมอยู่ แก้ตัวเลขตรงนั้นไม่มีผลแล้ว

<aside class="note" markdown="1">
<p class="box-title">Bump ไม่ได้เจาะจริง</p>

Bump แค่หลอกแสงให้ดูเหมือนมีรู ตัวโมเดลยังเรียบเท่าเดิม เหมาะกับของเล็กกว่า 1 มม. แบบรูพรุนนี้ ถ้าอยากได้รูใหญ่ที่เห็นตรงขอบ ต้องปั้นจริง แบบร่องลูกบิดในบทที่ 2
</aside>

## 6. บันทึกวัสดุ

วัสดุเก็บอยู่ใน **ไฟล์วัตถุ** ไม่ใช่ไฟล์ฉาก ถ้าบันทึกแต่ฉากแล้วปิด สีที่ทำมาหายหมด

1. เลือกเมนู File > Save > **Save All Objects**

**จะเห็น** พอโหลด `04_Box.lwo` ในฉากใหม่ สียังอยู่

## ทำไมไม่ใช้วิธีเก่า

ตำรารุ่นก่อนให้ปรับ Diffuse, Specularity, Glossiness และ Reflection แยกกัน ตั้งขัดกันเองได้ง่ายมาก จนผิวสว่างกว่าแสงที่ตกลงมา Principled BSDF คุมตรงนี้ให้ เปลี่ยนไฟแล้วยังดูจริง ช่องที่ต้องจำก็น้อยกว่า และในรุ่น 2026 ผิวใหม่ทุกอันใช้ตัวนี้มาให้อยู่แล้ว

## ติดตรงไหน แก้ตรงนี้

- **ไม่เห็นลายเลย หรือเห็นรอยบุ๋มยักษ์รอยเดียว** Scale ยังเป็น 1 m เช็กทั้งสองโหนด
- **พิมพ์ 15 แล้วลายหาย** ลืมหน่วย โปรแกรมอ่านเป็น 15 เมตร
- **รูกลายเป็นเม็ดนูน** Bump Amplitude ต้องติดลบ
- **เปิดงานวันรุ่งขึ้นแล้วเป็นสีเทา** บันทึกแต่ฉาก ไม่ได้ Save All Objects

## เช็กงานก่อนไปต่อ

- ผิวกล่องทั้งสองใช้ Roughness 35% และ Specular 50%
- คอนกรีตมีสองสายต่อเข้า Color และ Bump
- Scale เป็น 40 mm และ 15 mm ไม่ใช่ 1 m

## เราลองจริงแค่ไหน

เราใส่ค่าทุกช่องในไฟล์จริงด้วย LightWave 2026.0 แล้วเปิด Surface Editor กับ Node Editor ดู ตรงกับตารางทุกช่อง ทุกภาพเรนเดอร์จากไฟล์นั้น แต่เราสั่งด้วยสคริปต์ ยังไม่ได้ลองลากสายด้วยเมาส์ ไฟล์ไว้เทียบคือ `01_Plinth.lwo` และ `04_Box.lwo` ใน `assets/beginner-course/Objects/Surfaced`

<section class="key" markdown="1">
- Color, Roughness, Specular แค่สามช่องนี้ก็ทำของได้เกินครึ่งบ้าน
- เพิ่มลายเมื่อไหร่ ใส่ Scale ตามขนาดจริงทุกครั้ง
- วัสดุอยู่ในไฟล์วัตถุ ต้อง Save All Objects
</section>

ชิ้นต่อไปสะท้อนทุกอย่างรอบตัว ไปที่[บทโลหะเงาและโลหะขัดลาย]({{ '/tutorials/polished-and-brushed-metal/' | relative_url }})
