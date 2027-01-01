# แผนคอร์ส: LightWave 3D 2026 แบบเริ่มใหม่

**ปั้นของง่ายๆ ห้าชิ้น ใส่วัสดุหกแบบ แล้วถ่ายเป็นภาพ product shot หนึ่งภาพ**

ผู้เรียน: คนที่เริ่มใหม่ หรือเคยใช้ LightWave เก่าแล้วอยากล้างความเคยชิน

ขอบเขต: hard surface และ subdivision แบบง่ายเท่านั้น ไม่มีงาน organic เช่นคนหรือสัตว์

## ห้าชิ้น หกวัสดุ

| ชิ้นงาน | ขนาดที่เสนอ | วัสดุ | เทคนิคปั้น |
|---|---|---|---|
| แท่นวาง | 200 x 140 x 40 mm | คอนกรีต | Box, Chamfer |
| ลูกบิด | เส้นผ่านศูนย์กลาง 50 mm หนา 30 mm | หน้าโลหะขัดลาย (anisotropic) และขอบโลหะขัดเงา | Lathe, Chamfer, Boolean |
| แก้วน้ำ | ปากกว้าง 75 mm สูง 95 mm ผนัง 3 mm | แก้ว | Lathe แบบมีผนังในและนอก |
| กล่องมีฝา | 60 x 60 x 45 mm | พลาสติก | Fillet Corners, Extrude, Boolean, Rounder |
| ยางลบ | 55 x 22 x 12 mm | ยางที่แสงซึมผ่าน (SSS) | Subpatch |

ขนาดเป็นค่าที่กำหนดเองเพื่อให้ได้สัดส่วนสมจริง ไม่ได้วัดจากของจริง

ภาพอ้างอิงของลูกบิด: [ปุ่ม selector ของแอมป์ Marantz Model 1040](https://commons.wikimedia.org/wiki/File:Input_selector_and_tape_monitor_knobs_on_Marantz_Model_1040_audio_amplifier.jpg) ถ่ายโดย liwi.s สัญญาอนุญาต CC BY-SA 2.0 เห็นลายขัดแบบวงกลมบนหน้าปุ่มและลายขัดแบบเส้นตรงบนแผงในภาพเดียว อีกสี่ชิ้นยังไม่ได้เลือกภาพ

## หลักการ: ทิ้งอะไร ใช้อะไรแทน

| งาน | วิธีเก่า | วิธีที่สอน | เหตุผล |
|---|---|---|---|
| หาคำสั่ง | ไล่เมนูทีละแท็บ | `Ctrl+Space` แล้วพิมพ์ชื่อ | ค้นได้ทุกคำสั่งในเมนูหลัก |
| Material | Standard, Specular + Glossiness | [Principled BSDF](https://docs.lightwave3d.com/2026/principled-bsdf.html) | คู่มือ[ไม่แนะนำ Standard แล้ว](https://docs.lightwave3d.com/2026/pre-pbr-whats-changed.html) |
| แสง | ตั้งเป็น % และปรับ falloff เอง | หน่วย Lux, Area Light, Environment Light + HDRI | falloff ถูกบังคับตามจริงตั้งแต่ 2018 |
| ดูภาพ | กด `F9` ซ้ำๆ | RiPR2 หรือ VPR ใน viewport | เห็นผลทันทีขณะปรับ |
| ลบ noise | เพิ่ม AA อย่างเดียว | ดู buffer หาต้นเหตุ แล้วเพิ่ม sample เฉพาะจุด | [Removing Noise Workflow](https://docs.lightwave3d.com/2026/removing-noise-workflow.html) |
| ลบเหลี่ยม | Bevel ซ้ำหลายรอบ | [Advanced Bevel](https://docs.lightwave3d.com/2026/advanced-bevel.html) | คุม profile ด้วยเส้นโค้ง |
| เชือก สายไฟ | Rail Extrude | [Cable Maker](https://docs.lightwave3d.com/2026/cable-maker.html) | กลับมาแก้ภายหลังได้ |
| UV | Atlas เดิม | [XAtlas UV](https://docs.lightwave3d.com/2026/x-atlas-uv.html) | รักษาสัดส่วนและจัดพื้นที่ดีกว่า |
| ติดฉลาก | Anchor หรือทำ UV เฉพาะ | [Surface Wrap](https://docs.lightwave3d.com/2026/surface-wrap.html) | ทำงานเดียวกันแต่ง่ายกว่ามาก |
| วางของจำนวนมาก | Clone แล้วจัดมือ | [Advanced Placement](https://docs.lightwave3d.com/2026/ap.html) | ให้ฟิสิกส์จัดวางให้ |
| Rigid body | HardFX | Advanced Placement หรือ Bullet | [Bullet แทน FX เดิมเกือบหมด](https://docs.lightwave3d.com/2026/fx-dynamics.html) |
| ควัน เมฆ | HyperVoxels | Volumetric Primitive, OpenVDB | [HyperVoxels เป็น legacy](https://docs.lightwave3d.com/2026/hypervoxels.html) |
| Network render | ScreamerNet | NRC | [ScreamerNet เลิกแนะนำแล้ว](https://docs.lightwave3d.com/2026/screamernet.html) |
| Script | LScript, Python 2.7 | Python 3.13 | LScript ไม่มีฟีเจอร์ใหม่มาตั้งแต่ LW 10 |

**ของเก่าที่ยังต้องรู้:** ParticleFX Emitter (Bullet ไม่มีตัวแทน), Subpatch, Graph Editor และคีย์ลัดมาตรฐาน

## บทเรียน

### 0. ตั้งโปรแกรมให้พร้อม
- สำรอง config แล้วตั้ง `assets/material-study` เป็น Content Directory (`Alt+F12`) เข้าใจ Layout, Modeler และ Hub
- ใช้ `Ctrl+Space` แทนการจำเมนู
- สร้างแท็บ "Modern" (`Alt+F10`) รวมเครื่องมือที่คอร์สใช้ เช่น Advanced Bevel, Rounder และ XAtlas UV
- กำหนดคีย์ลัดเฉพาะปุ่มที่ว่าง (`Alt+F9`) และไม่ทับปุ่มเดิม ตาม[คำแนะนำของคู่มือ](https://docs.lightwave3d.com/2026/customize-lightwave.html)
- บันทึกหน้าจอเป็น LW Workspaces โดยเก็บ "factory" ไว้ก่อน
- **ผ่านเมื่อ:** เปิดเครื่องมือจากแท็บของตัวเองได้ และสลับกลับหน้าจอเดิมได้

### 1. แท่นคอนกรีต
- Box ตามขนาดจริงผ่าน Numeric panel, ตั้งชื่อ surface, วางบนพื้นด้วย Rest On Ground (`F3`)
- Chamfer (`Ctrl+B`) ลบมุมเล็กน้อย และอธิบายว่าขอบที่ไม่ลบมุมเลยจะไม่รับแสง
- **ผ่านเมื่อ:** ขนาดถูกต้อง และเห็นเส้นแสงบนขอบใน viewport

### 2. ลูกบิดอะลูมิเนียม
- วาดเส้น profile แล้ว [Lathe](https://docs.lightwave3d.com/2026/lathe-tool.html), Chamfer ขอบหน้า
- Boolean (`Shift+B`) เจาะร่องชี้ตำแหน่ง ชิ้นที่ใช้ตัดต้องเป็น solid ปิด
- แยก surface หน้าปุ่ม ขอบ และข้างปุ่ม เตรียมไว้ใช้วัสดุคนละแบบ
- **ผ่านเมื่อ:** รูปทรงตรงกับภาพอ้างอิง และไม่มีรอยแตกของ shading รอบร่อง

### 3. แก้วน้ำ
- Lathe โดย profile วนครบทั้งผนังนอก ก้นหนา และผนังใน
- **ผ่านเมื่อ:** เป็น mesh ปิด มีความหนาจริง และไม่มี polygon กลับด้าน

### 4. กล่องพลาสติกมีฝา
- Fillet Corners บนรูปสี่เหลี่ยม แล้ว Extrude เป็นตัวกล่องและฝา
- Boolean ทำช่องด้านใน, [Rounder](https://docs.lightwave3d.com/2026/rounder-tool.html) ลบขอบ
- เทียบผลกับ [Advanced Bevel](https://docs.lightwave3d.com/2026/advanced-bevel.html) หนึ่งขอบ
- **ผ่านเมื่อ:** ฝากับกล่องมีร่องห่างเท่ากันทุกด้าน

### 5. ยางลบ
- กล่องหยาบ เปิด Subpatch (`Tab`) แล้วเพิ่มเส้นตัดใกล้ขอบเพื่อคุมความคม
- **ผ่านเมื่อ:** สลับ `Tab` แล้วรูปทรงยังอ่านว่าเป็นยางลบ และใช้ polygon น้อย

### 6. พลาสติกและคอนกรีต
- พื้นฐาน [Principled BSDF](https://docs.lightwave3d.com/2026/principled-bsdf.html): Color, Roughness, Specular, Metallic = 0
- พลาสติก: ปรับ Roughness แล้วเทียบกับการเพิ่ม Clearcoat
- คอนกรีต: Seamless Texture node ลดรอยต่อซ้ำ และใส่ Bump
- Surface ถูกบันทึกใน **object** ไม่ใช่ scene ต้อง save object เสมอ
- **ผ่านเมื่อ:** แยกพลาสติกกับคอนกรีตได้แม้ปรับเป็นสีเดียวกัน

### 7. โลหะเงาและโลหะขัดลาย
- โลหะ: Metallic = 1 สีของโลหะมาจาก Color
- รอยขีดข่วนละเอียด: ใช้ texture คุม Roughness และ Bump
- ลายขัด: Anisotropy ต้องมี Roughness อยู่บ้างจึงจะเห็นผล
- **ระวัง:** Anisotropy ต้องต่อ node เข้าช่อง Projection ไม่อย่างนั้นจะเห็นเหลี่ยมแปลกๆ ใน render
- Rotation 0% ลายไปตามเส้นโค้งของวัตถุ 50% ตั้งฉาก
- **ผ่านเมื่อ:** หน้าปุ่มมีแถบแสงหมุนรอบจุดศูนย์กลางเหมือนภาพอ้างอิง ส่วนขอบสะท้อนคมแบบโลหะเงา

### 8. แก้วและยางที่แสงซึมผ่าน
- แก้ว: Transparency และ Refraction Index
- แก้วสี: Transmittance กับ Transmittance Distance ต้องเปิด Volumetrics ไม่อย่างนั้นจะไม่มีสี
- ยาง: Subsurface ให้สีจาก Color ส่วน Subsurface Color คือระยะที่แสงแต่ละสีซึมเข้าไป คูณกับ Distance
- **ระวัง:** ถ้า Distance ใหญ่กว่าวัตถุ จะมองไม่เห็น SSS เลย
- **ผ่านเมื่อ:** ขอบบางของยางลบสว่างกว่าตรงกลางเมื่อมีแสงจากด้านหลัง

### 9. จัดฉาก แสง และกล้อง
- วางห้าชิ้นบนแท่นหรือรอบแท่น ฉากหลังโค้งไร้รอยต่อ
- Area Light เป็น softbox และ Environment Light + HDRI (`Bryant_Park_2k.hdr` ที่มีอยู่แล้ว) หน่วย Lux
- จัดแสงให้วัสดุ: แก้วต้องเห็นขอบ โลหะต้องมีอะไรให้สะท้อน ยางต้องมีแสงหลัง
- ระยะเลนส์แบบภาพสินค้า และ Depth of Field
- **ผ่านเมื่อ:** แยกวัสดุทั้งหกออกได้จากภาพเดียว

### 10. Render ภาพนิ่ง
- หา noise จาก buffer แล้วแก้ทีละสาเหตุ จากนั้นจึงใช้ GPU denoiser
- บันทึก EXR พร้อม buffer สำหรับ compositing
- **ผ่านเมื่อ:** ได้ภาพสะอาด และอธิบายได้ว่าเพิ่ม sample ตัวไหนเพราะอะไร

## คอร์สต่อไป (ยังไม่อยู่ในคอร์สนี้)

ช็อตกล้องเคลื่อน · โหลลูกกวาดด้วย Advanced Placement, Surface Wrap และ Cable Maker · Nodes และ Procedural Geometry · Bullet, Flow, TurbulenceFD · RHiggit และ MotoRig · 3D Camera Tracker · Octane · USD, glTF, Unreal · Python 3

## ต้องตรวจในโปรแกรมตอนเขียนแต่ละบท

แผนนี้มาจากคู่มือ 2026 และไฟล์ติดตั้ง ยังไม่ได้ลองทำในโปรแกรมจริง

- ตำแหน่งเมนูของ Advanced Bevel และ XAtlas UV ใน Modeler (คู่มือไม่ได้ระบุ)
- ต้องต่อ node ตัวไหนเข้า Projection จึงได้ลายขัดแบบวงกลมบนหน้าลูกบิด
- RiPR2 แสดง Anisotropy, SSS และการหักเหได้ตรงกับ render จริงแค่ไหน ถ้าไม่ตรงให้ใช้ VPR
- ค่า Distance ของ SSS ที่เหมาะกับยางลบขนาด 12 mm
- GPU denoiser หน้าคู่มือยังอ้าง OptiX 6.5 ซึ่งน่าจะเก่ากว่าของจริง
