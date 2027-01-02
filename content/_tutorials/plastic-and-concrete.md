---
title: พลาสติกและคอนกรีต
description: พื้นฐาน Principled BSDF สี ความหยาบ เงาสะท้อน และผิวขรุขระ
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

ถึงตอนนี้โมเดลยังเป็นสีเทาทุกชิ้น บทนี้ย้ายมาที่ **Layout** แล้วเปลี่ยนกล่องให้เป็นพลาสติก กับแท่นให้เป็นคอนกรีต โดยใช้วัสดุตัวเดียวคือ **Principled BSDF**

{% include figure.html src="plastic-and-concrete/result.jpg" alt="กล่องพลาสติกสีส้มฝาสีครีมวางบนแท่นคอนกรีตที่มีรูพรุนเล็กๆ" caption="ผลลัพธ์ของบทนี้ กล่องจากบทที่ 4 วางบนแท่นจากบทที่ 1" %}

<aside class="analogy" markdown="1">
<p class="mini">นึกภาพแบบนี้</p>

Principled BSDF เหมือนโต๊ะผสมอาหารที่มีขวดเครื่องปรุงครบ พลาสติก คอนกรีต โลหะ แก้ว ยาง ใช้โต๊ะเดียวกันหมด ต่างกันที่เปิดขวดไหน วันนี้เราเปิดแค่สามขวด
</aside>

## 1. โหลดของเข้า Layout

1. เปิด Layout แล้วตรวจว่า Content Directory ชี้ไปที่ `LW-Course` ตามที่ตั้งไว้ในบทที่ 0
2. กด `+` (Load Object) เลือก `04_Box.lwo` แล้วทำซ้ำกับ `01_Plinth.lwo`
3. กด `F5` เปิด **Surface Editor**

**ควรเห็น** รายชื่อผิวทางซ้ายตรงกับที่ตั้งใน Modeler คือ `Box_Body`, `Box_Lid` และ `Plinth_Concrete` ช่อง Material เขียนว่า Principled BSDF ทุกตัว

## 2. พลาสติก

คลิกชื่อผิวทางซ้าย แล้วใส่ค่าตามตาราง ช่องอื่นไม่ต้องแตะ

| ผิว | Color | Roughness | Specular |
|---|---|---|---|
| `Box_Body` | `214 88 44` | `35%` | `50%` |
| `Box_Lid` | `236 230 218` | `35%` | `50%` |

{% include figure.html src="plastic-and-concrete/surface.jpg" alt="หน้าต่าง Surface Editor เลือกผิว Box_Body แสดงค่า Color 214 88 44 Roughness 35 Specular 50" caption="1 เลือกผิว 2 สามช่องที่ใช้ ที่เหลือเป็นค่าเริ่มต้น" %}

แต่ละช่องคุมอะไร

- **Color** สีเนื้อของวัสดุ
- **Roughness** ความหยาบระดับที่ตามองไม่เห็น เลขน้อยเงาสะท้อนคม เลขมากเงาสะท้อนเบลอจนเหมือนด้าน
- **Specular** ความแรงของเงาสะท้อน พลาสติกและของทั่วไปใช้ 50% ได้เลย

{% include figure.html src="plastic-and-concrete/roughness.jpg" alt="กล่องเดียวกันสามแบบ เงาสะท้อนบนฝาคมที่สุดทางซ้ายและหายไปทางขวา" caption="Roughness 5%, 35% และ 80% ค่าอื่นเท่ากันหมด ดูแถบสะท้อนบนฝา" %}

**ควรเห็น** ที่ 5% เห็นแสงไฟเป็นแผ่นขอบคมบนฝา ที่ 35% เหลือเป็นแสงนุ่มตามขอบ ที่ 80% แทบไม่เห็นเงาสะท้อน

อยากให้พลาสติกดูแพงหรือถูก ให้ปรับ Roughness ก่อนเสมอ ไม่ใช่เปลี่ยนสี

<aside class="note" markdown="1">
<p class="box-title">อย่าใช้สีขาว 255</p>

ของขาวในโลกจริงไม่สะท้อนแสงครบร้อย ฝากล่องจึงใช้ 236 ถ้าใช้ 255 ผิวจะสว่างแบนและเก็บรายละเอียดเงาไม่อยู่
</aside>

## 3. คอนกรีต ค่าพื้น

เลือก `Plinth_Concrete` แล้วใส่

- Color `117 115 107`
- Roughness `75%`
- Specular `30%`

**ควรเห็น** แท่นสีเทาด้าน แต่เรียบเหมือนกระดาษแข็ง สิ่งที่ขาดคือด่างกับรูพรุน

## 4. ต่อโหนดสองตัว

**โหนด** คือกล่องเล็กๆ ที่ส่งค่าผ่านสายไปเข้าช่องของวัสดุ แทนที่จะเป็นสีเดียวทั้งก้อน เราจะให้ลายมาเป็นคนบอกสี

1. เลือก `Plinth_Concrete` แล้วกดปุ่ม **Edit Node Graph**
2. ในรายการซ้ายเปิด **3D Textures** เลือก **Turbulence** แล้วกด **Add Selected Node(s)**
3. ทำแบบเดียวกันกับ **Crust**
4. ลากสายจาก `Color` ของ Turbulence ไปที่ `Color` ของ Principled BSDF
5. ลากสายจาก `Bump` ของ Crust ไปที่ `Bump` ของ Principled BSDF

{% include figure.html src="plastic-and-concrete/nodes.svg" alt="แผนผังโหนด Turbulence ต่อเข้า Color และ Crust ต่อเข้า Bump ของ Principled BSDF" caption="แผนผังการต่อ มีแค่สองสายที่ต้องลาก สาย Material มีมาให้แล้ว" %}

Turbulence ทำด่างสี Crust ทำเม็ดเล็กๆ ซึ่งเราจะกลับค่าให้เป็นรู

## 5. ใส่ขนาดจริงให้ลาย

ขั้นนี้สำคัญที่สุดของบท ลายใหม่ทุกตัวมีขนาด 1 เมตร แต่แท่นของเรากว้าง 20 ซม. ถ้าไม่แก้จะแทบไม่เห็นลายเลย

คลิกแท็บ **Node Flow** ทางซ้ายบน แล้วคลิกชื่อโหนดเพื่อดูค่า ถ้าแผงค่าไม่ขึ้น ให้กดลูกศรมุมขวาบนของหน้าต่าง

| ช่อง | Turbulence (1) | Crust (1) |
|---|---|---|
| Bg Color | `77 74 69` | ไม่แตะ |
| Fg Color | `117 115 107` | ไม่แตะ |
| Small Scale | `0.6` | ไม่มี |
| Width | ไม่มี | `20%` |
| Contrast | `0%` | `50%` |
| Frequencies | `6` | ไม่มี |
| Bump Amplitude | ไม่แตะ | `-300%` |
| Scale X, Y, Z | `40 mm` ทั้งสาม | `15 mm` ทั้งสาม |
| Rotation H, P, B | ไม่แตะ | `30`, `20`, `15` |

{% include figure.html src="plastic-and-concrete/panels.jpg" alt="แผงค่าของโหนด Turbulence และ Crust" caption="ซ้าย Turbulence ขวา Crust ช่อง Rotation ของ Crust อยู่ในแท็บถัดจาก Position" %}

- **Bump Amplitude ติดลบ** กลับเม็ดนูนให้เป็นรูบุ๋ม
- **Rotation** เอียงลายไม่ให้รูเรียงเป็นแถวตรงกับขอบแท่น

{% include figure.html src="plastic-and-concrete/concrete.jpg" alt="ผิวแท่นสี่แบบ เรียบ มีด่าง มีด่างและรู และลายขนาดผิด" caption="จากซ้าย ค่าพื้น เพิ่มด่าง เพิ่มรู และภาพสุดท้ายคือลืมแก้ Scale ปล่อยไว้ 1 m เหลือรอยบุ๋มยักษ์รอยเดียว" %}

**ควรเห็น** ด่างจางๆ กว้างราว 3 ถึง 4 ซม. กับรูเล็กกระจายทั่วผิว และใน Surface Editor ช่อง Color กลายเป็นสีจาง แปลว่ามีสายคุมอยู่ แก้ตัวเลขตรงนั้นไม่มีผลแล้ว

<aside class="note" markdown="1">
<p class="box-title">Bump ไม่ได้เจาะจริง</p>

Bump หลอกให้แสงตกเหมือนมีรู รูปทรงยังเรียบเท่าเดิม เหมาะกับรายละเอียดเล็กกว่า 1 มม. แบบรูพรุนนี้ ถ้าต้องการรูใหญ่ที่เห็นตรงขอบ ต้องปั้นจริงอย่างร่องลูกบิดในบทที่ 2
</aside>

## 6. บันทึกวัสดุ

วัสดุเก็บอยู่ใน **ไฟล์วัตถุ** ไม่ใช่ไฟล์ฉาก บันทึกแต่ฉากแล้วปิด สีที่ทำมาจะหายหมด

1. เลือกเมนู File > Save > **Save All Objects**

**ควรเห็น** โหลด `04_Box.lwo` ในฉากใหม่แล้วสียังอยู่

## ทำไมไม่ใช้วิธีเก่า

ตำรารุ่นก่อนจะให้ปรับ Diffuse, Specularity, Glossiness และ Reflection แยกกัน ซึ่งตั้งขัดกันเองได้ง่ายจนผิวสว่างเกินแสงที่ตกลงมา Principled BSDF คุมพลังงานให้ เปลี่ยนไฟแล้วยังดูสมจริง จึงมีช่องต้องจำน้อยกว่า และในรุ่น 2026 เป็นวัสดุเริ่มต้นของผิวใหม่อยู่แล้ว

## ข้อผิดพลาดที่เจอบ่อย

- **ไม่เห็นลายเลย หรือเห็นรอยบุ๋มยักษ์รอยเดียว** Scale ยังเป็น 1 m ตรวจทั้งสองโหนด
- **พิมพ์ 15 แล้วลายหาย** ลืมหน่วย โปรแกรมอ่านเป็น 15 เมตร
- **รูกลายเป็นเม็ดนูน** Bump Amplitude ต้องติดลบ
- **เปิดงานวันรุ่งขึ้นแล้วเป็นสีเทา** บันทึกแต่ฉาก ไม่ได้ Save All Objects

## ตรวจงาน

- ผิวกล่องทั้งสองใช้ Roughness 35% และ Specular 50%
- คอนกรีตมีสองสายต่อเข้า Color และ Bump
- Scale เป็น 40 mm และ 15 mm ไม่ใช่ 1 m

**ทดสอบแล้วแค่ไหน** ค่าทุกช่องใส่ในไฟล์จริงด้วย LightWave 2026.0 เปิด Surface Editor และ Node Editor ตรวจแล้วตรงกับตาราง และทุกภาพ render จากไฟล์นั้น แต่ใส่ค่าและต่อโหนดด้วยสคริปต์ ไม่ได้ลากสายด้วยเมาส์ ไฟล์เทียบคือ `01_Plinth.lwo` และ `04_Box.lwo` ใน `assets/beginner-course/Objects/Surfaced`

<section class="key" markdown="1">
- Color, Roughness, Specular สามช่องนี้ทำของได้เกินครึ่งบ้าน
- ใส่ Scale ตามขนาดจริงทุกครั้งที่เพิ่มลาย
- วัสดุอยู่ในไฟล์วัตถุ ต้อง Save All Objects
</section>

ชิ้นต่อไปสะท้อนทุกอย่างรอบตัว ไปที่[บทโลหะเงาและโลหะขัดลาย]({{ '/tutorials/polished-and-brushed-metal/' | relative_url }})
