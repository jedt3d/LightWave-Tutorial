---
title: เรนเดอร์ภาพนิ่ง
description: หาว่า noise มาจากไหน แก้เฉพาะจุดนั้น แล้วบันทึกเป็น EXR
icon: picture
date: 2027-01-02
order: 11
lesson: 10
lw_version: "2026.0"
tested: true
project: beginner-course
image: /content/images/final-render/result.jpg
sources:
  - { title: Removing Noise Workflow, url: "https://docs.lightwave3d.com/2026/removing-noise-workflow.html" }
  - { title: "Render Properties - Buffers", url: "https://docs.lightwave3d.com/2026/render-properties-buffers.html" }
  - { title: "Render Properties - Output", url: "https://docs.lightwave3d.com/2026/render-properties-output.html" }
---

บทสุดท้ายของคอร์สพื้นฐาน เราจะล้างเม็ด noise ออกจากฉากเดิม แล้วเก็บเป็นไฟล์ที่เอาไปแต่งต่อได้

{% include figure.html src="final-render/result.jpg" alt="ภาพสินค้าห้าชิ้นบนแท่นคอนกรีต เนื้อภาพเนียน" caption="ภาพจบของคอร์สนี้" %}

## Noise มาจากไหน

โปรแกรมคิดแสงแต่ละจุดด้วยการสุ่มยิงเส้นแสงออกไป ยิงน้อยก็เดาพลาด จุดข้างกันเลยสว่างไม่เท่ากัน เราเห็นเป็นเม็ด

ยิงเพิ่มก็หาย แต่เรนเดอร์นานขึ้น ที่ต้องรู้คือเพิ่มตรงไหน

<aside class="analogy" markdown="1">
<p class="mini">นึกภาพแบบนี้</p>

ไฟห้องน้ำเสีย เราเปลี่ยนหลอดในห้องน้ำ ไม่ได้เปลี่ยนทั้งบ้าน noise ก็เหมือนกัน หาห้องให้เจอก่อน
</aside>

## 1. แยกภาพดูเป็นชั้น

Buffer คือภาพที่แยกแสงออกมาดูทีละแบบ

1. เปิด `Beginner_Studio.lws` แล้วบันทึกเป็น `Beginner_Final.lws`
2. กด `Ctrl+P` ไปแท็บ **Buffers**
3. พิมพ์ `direct` ในช่อง Search
4. คลิกช่อง **Render** หน้าห้าชื่อนี้ คือ `Diffuse_Direct`, `Diffuse_Indirect`, `SSS_Direct`, `Specular_Direct` และ `Specular_Indirect`

{% include figure.html src="final-render/buffer-list.jpg" alt="แท็บ Buffers ติ๊กห้าชื่อไว้" caption="พิมพ์ direct แล้วรายการสั้นลง หาง่ายกว่าเลื่อนดูทั้งหมด" %}

{:start="5"}
5. กด `F9` ถ้าโปรแกรมถามว่า Turn on Image Viewer? ตอบ **Yes**
6. เรนเดอร์เสร็จกด `Enter` ปิดหน้าต่าง Render Status
7. ใน Image Viewer เปิดเมนู **Buffer** มุมขวาบน แล้วเลือกดูทีละชั้น

{% include figure.html src="final-render/buffers.jpg" alt="สี่ buffer แสดง noise ที่หน้าลูกบิด ยางลบ ข้างลูกบิด และข้างกล่อง" caption="1 Specular_Direct 2 SSS_Direct 3 Specular_Indirect 4 Diffuse_Indirect เราเร่งความสว่างให้ดูง่าย ของจริงจะมืดกว่านี้" %}

**จะเห็น** เม็ดแต่ละที่อยู่คนละชั้นกันเลย เจอเม็ดในชั้นไหน ก็ไปแก้ค่าของชั้นนั้น

| เห็นเม็ดใน Buffer | ในฉากนี้คือ | ไปเพิ่มที่ |
|---|---|---|
| `Specular_Direct` | หน้าลูกบิด | Samples ของไฟ |
| `Diffuse_Direct` | ขอบเงา | Samples ของไฟ |
| `SSS_Direct` | ยางลบ | Subsurface Scattering Samples |
| `Specular_Indirect` | ข้างลูกบิด | Reflection Samples |
| `Diffuse_Indirect` | ข้างกล่อง | Rays ของ GI |

## 2. แก้ทีละจุด

เริ่มที่ไฟ กด `Shift+L` เลือกทีละดวง กด `P` แล้วแก้ช่อง **Samples** ในกรอบ Area ด้านล่าง

| ไฟ | Samples เดิม | ใส่ |
|---|---|---|
| `Key` | `4` | `16` |
| `Rim` | `4` | `16` |
| `Top` | `4` | `16` |

ข้างบนมีช่อง Volumetric Samples ด้วย คนละตัวกัน ไม่ต้องแตะ

ต่อด้วย `Ctrl+P` แก้สามค่านี้

| แท็บ | ช่อง | เดิม | ใส่ |
|---|---|---|---|
| Render | Subsurface Scattering Samples | `1` | `16` |
| Render | Reflection Samples | `1` | `8` |
| Global Illumination | Rays | `1` | `16` |

{% include figure.html src="final-render/samples.jpg" alt="แท็บ Render และ Global Illumination หลังใส่ค่า" caption="ซ้าย แท็บ Render ขวา แท็บ Global Illumination" %}

ลองเรนเดอร์หลังแก้แต่ละค่า จะเห็นว่าหายทีละที่ ที่อื่นไม่ขยับ

{% include figure.html src="final-render/steps.jpg" alt="ภาพเดียวกันห้าขั้น noise หายทีละชิ้น" caption="จากซ้าย ยังไม่แก้, ไฟ, Subsurface, Reflection, Rays" %}

| ทำถึง | ที่เนียนขึ้น | เวลา |
|---|---|---|
| ยังไม่แก้ | | 12 วินาที |
| Samples ของไฟ | หน้าลูกบิด | 32 วินาที |
| Subsurface Scattering Samples | ยางลบ | 47 วินาที |
| Reflection Samples | ข้างลูกบิด | 55 วินาที |
| Rays | ข้างกล่อง | 59 วินาที |

## 3. เก็บงานด้วยกล้อง

เหลือเม็ดละเอียดทั่วภาพ อันนี้ค่อยเพิ่มที่กล้อง กด `Shift+C` แล้ว `P`

| ช่อง | เดิม | ใส่ |
|---|---|---|
| Maximum Samples | `8` | `16` |

Adaptive Sampling ติ๊กไว้อยู่แล้ว โปรแกรมจะยิงเพิ่มเฉพาะตรงที่ยังไม่เนียน

ทำไมไม่เพิ่มที่กล้องอย่างเดียวให้จบ เพราะมันเพิ่มทุกอย่างพร้อมกัน เราลองแล้ว ใช้เวลาพอกัน แต่เม็ดยังอยู่

{% include figure.html src="final-render/compare.jpg" alt="เทียบภาพยังไม่แก้ เพิ่มที่กล้องอย่างเดียว และแก้เฉพาะจุด" caption="จากซ้าย ยังไม่แก้ 12 วินาที, Maximum Samples 64 อย่างเดียว 95 วินาที, แก้เฉพาะจุดตามบทนี้ 93 วินาที" %}

## 4. บันทึกเป็น EXR

PNG เก็บความสว่างได้แค่ถึงขาวสุด เกินกว่านั้นตัดทิ้ง EXR เก็บไว้หมด ไฮไลต์ในภาพนี้สว่างกว่าขาวสุดเกือบ 8 เท่า เอาไปลดแสงทีหลังรายละเอียดยังอยู่

1. กด `Ctrl+P` ไปแท็บ **Output**
2. คลิกแถว **Final_Render** และเช็กว่ามีเครื่องหมายถูกในช่อง Save
3. ตั้งค่าด้านล่าง

   | ช่อง | เลือก |
   |---|---|
   | File Format | `LW_OpenEXR_RGBHALF(.exr)` |
   | Color Space | `Linear` |

{:start="4"}
4. ดูช่อง **Preview** ว่าไฟล์จะไปอยู่โฟลเดอร์ไหน ถ้าไม่ใช่ที่ที่ต้องการ เอาติ๊ก Use Preferences Output Path ออก แล้วเลือกที่ช่อง Base Save Path

{% include figure.html src="final-render/output.jpg" alt="แท็บ Output แถว Final_Render เป็น Linear และ OpenEXR" caption="Save ติ๊กแค่ Final_Render พอ ชั้นอื่นมีไว้ส่อง" %}

{:start="5"}
5. ไปแท็บ **General** ใส่ตามตาราง ไม่งั้นโปรแกรมจะเรนเดอร์ 121 เฟรม

   | Start Frame | End Frame |
   |---|---|
   | `0` | `0` |

{:start="6"}
6. เลือก File > Save > **Save Scene**
7. กด `F10` แล้วตอบสองคำถาม

   | โปรแกรมถาม | ตอบ |
   |---|---|
   | Do you want to set the render end frame to the slider end frame (120)? | **No** |
   | Auto Frame Advance is on. Turn off render display? | **No** |

**จะเห็น** ไฟล์ `Final_Render_000.exr` ในโฟลเดอร์ตามช่อง Preview

`F9` โชว์ภาพอย่างเดียว ไม่เก็บไฟล์ จะเอาไฟล์ต้องกด `F10`

อยากได้ภาพไว้โพสต์ด้วย กลับไปแท็บ Output เปลี่ยนตามตาราง แล้วกด `F10` อีกรอบ

| ช่อง | เลือก |
|---|---|
| File Format | `LW_PNG24(.png)` |
| Color Space | `(Default)` |

## ทำไมไม่ใช้วิธีเก่า

ตำราเก่าบอกให้เพิ่ม Antialiasing ไปเรื่อยๆ จนเนียน นั่นคือการเพิ่มที่กล้องอย่างเดียวแบบรูปกลางข้างบน ตอนนี้เรามี buffer ให้ดู เลยรู้ว่าต้องเพิ่มตรงไหน

## ติดตรงไหน แก้ตรงนี้

- **เพิ่มค่าแล้วไม่เนียนขึ้นเลย** แก้ผิดชั้น กลับไปดู buffer ว่าเม็ดอยู่ชั้นไหน
- **หน้าลูกบิดยังเป็นเส้นๆ** นั่นคือรอยขัดจากบทที่ 7 ไม่ใช่ noise
- **Image Viewer มีแต่ Final Render กับ Alpha** ยังไม่ได้ติ๊กในแท็บ Buffers หรือเปิดภาพเก่าอยู่
- **กด F10 แล้วหาไฟล์ไม่เจอ** ดูช่อง Preview ในแท็บ Output
- **เรนเดอร์ไม่จบสักที** ตอบ Yes ในคำถามแรก กด `Esc` แล้วใส่ End Frame เป็น `0` ใหม่
- **EXR เปิดแล้วมืด** โปรแกรมที่เปิดอ่านเป็นภาพธรรมดา ตั้งให้มันอ่านเป็น Linear

## เช็กงานก่อนไปต่อ

- ยางลบกับข้างกล่องเนียน ไม่มีเม็ดดำ
- มีไฟล์ `.exr` ในโฟลเดอร์จริง
- บันทึกฉากแล้ว เปิดมาใหม่ค่ายังอยู่

## เราลองจริงแค่ไหน

เราใส่ค่าทุกช่องในหน้าต่างจริงของ Layout 2026.0 กด F9 ดู buffer แล้วกด F10 ได้ไฟล์ EXR ขนาด 1200 x 800 จากนั้นเรนเดอร์ไฟล์ฉากที่แจกอีกครั้ง ได้ภาพตรงกันทุกพิกเซล ทั้งหมดสั่งด้วยสคริปต์ ไม่ได้ใช้เมาส์เอง

เวลาในตารางวัดจากตัวเรนเดอร์ที่ไม่เปิดหน้าจอ กดในโปรแกรมช้ากว่า ภาพสุดท้ายใช้ 142 วินาที เครื่องคนอื่นไม่เท่านี้ ให้ดูว่าต่างกันกี่เท่าก็พอ

ที่ยังไม่ได้ลองคือการเลือก Base Save Path เอง กับการเอา EXR ไปเปิดในโปรแกรมแต่งภาพ ส่วนไฟล์ PNG ลองกับตัวเรนเดอร์ที่ไม่เปิดหน้าจอ

ไฟล์ไว้เทียบคือ `Beginner_Final.lws` ใน `assets/beginner-course/Scenes` ตอนเปิดให้ตั้ง Content Directory ไปที่ `assets/beginner-course`

<section class="key" markdown="1">
- ดู buffer ก่อน แล้วเพิ่มเฉพาะค่าของชั้นที่มีเม็ด
- กล้องไว้เก็บงานตอนท้าย
- F9 ไว้ดู F10 ไว้เก็บไฟล์
</section>

ครบแล้ว จากกล่องใบเดียวในบทที่ 1 มาเป็นภาพสินค้าทั้งชุด ลองย้ายไฟหรือเปลี่ยนสีกล่องแล้วเรนเดอร์ใหม่ดู หรือกลับไปเลือกงานอื่นที่[หน้าสารบัญ]({{ '/' | relative_url }})
