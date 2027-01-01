# แผนคอร์สเล็ก: LightWave 3D 2026 แบบเริ่มใหม่

**โปรเจกต์เดียวจบทั้งคอร์ส: โหลลูกกวาด** แก้วใส ฝาโลหะ ฉลากกระดาษ เชือกผูกคอโหล และลูกกวาดข้างใน
ผลลัพธ์คือภาพนิ่ง 1 ภาพ และช็อตกล้องเคลื่อนสั้นๆ 1 ช็อต

เลือกฉากนี้เพราะแต่ละชิ้นบังคับให้ใช้เครื่องมือยุคใหม่คนละตัว และจบได้โดยไม่ต้องทำ character

ผู้เรียน: คนที่เริ่มใหม่ หรือเคยใช้ LightWave เก่าแล้วอยากล้างความเคยชิน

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
- สำรอง config ตั้ง Content Directory ของโปรเจกต์ (`Alt+F12`) เข้าใจ Layout, Modeler และ Hub
- ใช้ `Ctrl+Space` แทนการจำเมนู
- สร้างแท็บ "Modern" ใน Layout (`Alt+F10`) โดยเริ่มจาก Advanced Placement ซึ่งค่าเริ่มต้นซ่อนอยู่ใน Utilities > Additional
- กำหนดคีย์ลัดเฉพาะปุ่มที่ว่าง (`Alt+F9`) และไม่ทับปุ่มเดิม ตาม[คำแนะนำของคู่มือ](https://docs.lightwave3d.com/2026/customize-lightwave.html)
- บันทึกหน้าจอเป็น LW Workspaces โดยเก็บ "factory" ไว้ก่อน
- **ผ่านเมื่อ:** เปิด Advanced Placement จากแท็บของตัวเองได้ และสลับกลับหน้าจอเดิมได้

### 1. ปั้นโหลและฝา (Modeler)
- Lathe ทำโหลแบบ**มีความหนาแก้วจริง**, Subpatch, แยก layer, ตั้งชื่อ surface
- Advanced Bevel ทำขอบฝา
- **ผ่านเมื่อ:** โหลเป็น mesh ปิด มีผนังในและนอก ไม่มี polygon กลับด้าน

### 2. เชือก ฉลาก และลูกกวาด (Modeler)
- Cable Maker ทำเชือก แล้วกลับมาแก้เส้นเดิมด้วย Actions > Activate
- ฉลากเป็นแผ่นแบนบนแกน Y แบ่งช่องให้ละเอียด เตรียมไว้ใช้ Surface Wrap
- ลูกกวาด 3 แบบ และ XAtlas UV สำหรับชิ้นที่ต้องใช้ texture
- **ผ่านเมื่อ:** ครบทุกชิ้น ขนาดสมจริง และแก้เชือกหลังวางเครื่องมือแล้วได้

### 3. Material แบบ PBR (Layout)
- Principled BSDF: แก้ว (Transmission + IOR), โลหะ (Metallic = 1), กระดาษ, ลูกกวาด (Subsurface)
- ดูสดด้วย RiPR2 แล้วเทียบกับ VPR
- Surface ถูกบันทึกใน **object** ไม่ใช่ scene ต้อง save object เสมอ
- **ผ่านเมื่อ:** แยกวัสดุทั้ง 4 ได้ชัดภายใต้แสงเดียวกัน

### 4. ใส่ลูกกวาดด้วยฟิสิกส์
- Advanced Placement โหมด **Setup**: โหลเป็น Static + Mesh, ลูกกวาดเป็น Dynamic + ConvexHull
- เปิด Show Collision Shapes ตรวจก่อนกด Play
- ติดฉลากด้วย Surface Wrap
- **ผ่านเมื่อ:** ลูกกวาดกองตามธรรมชาติ ไม่ทะลุแก้ว เปิด scene ใหม่แล้วยังอยู่ที่เดิม
- **ระวัง:** ผลของโหมด Simulation ที่ Bake ไว้[อยู่ในหน่วยความจำเท่านั้น](https://docs.lightwave3d.com/2026/ap.html) ปิด scene แล้วหาย

### 5. แสงและกล้อง
- Environment Light + HDRI (ใช้ `Bryant_Park_2k.hdr` ที่มีใน Content อยู่แล้ว) และ Area Light
- Linear workflow เบื้องต้น, ระยะเลนส์, Depth of Field
- **ผ่านเมื่อ:** เห็นขอบแก้วชัดจากแสงสะท้อน โดยไม่ใช้แสงปลอมช่วย

### 6. Render ภาพนิ่ง
- หา noise จาก buffer แล้วแก้ทีละสาเหตุ, GPU denoiser
- บันทึก EXR พร้อม buffer สำหรับ compositing
- **ผ่านเมื่อ:** ได้ภาพสะอาด และอธิบายได้ว่าเพิ่ม sample ตัวไหนเพราะอะไร

### 7. ช็อตเคลื่อนไหว
- keyframe กล้อง, Graph Editor, motion blur
- Render เป็น image sequence แล้วตรวจใน Asset Browser
- เทียบ native renderer กับโหมด Render ของ RiPR2 เพราะคู่มือระบุว่า GPU denoiser ของ native [ใช้ได้กับภาพนิ่งเท่านั้น](https://docs.lightwave3d.com/2026/render-properties-render.html)
- **ผ่านเมื่อ:** ได้ sequence ที่เล่นลื่นและไม่กะพริบ

## คอร์สต่อไป (ยังไม่อยู่ในคอร์สนี้)

Nodes และ Procedural Geometry · Bullet, Flow, TurbulenceFD · RHiggit และ MotoRig · 3D Camera Tracker · Octane · USD, glTF, Unreal · Python 3

## ต้องตรวจในโปรแกรมตอนเขียนแต่ละบท

แผนนี้มาจากคู่มือ 2026 และไฟล์ติดตั้ง ยังไม่ได้ลองทำในโปรแกรมจริง

- ตำแหน่งเมนูของ Advanced Bevel และ XAtlas UV ใน Modeler (คู่มือไม่ได้ระบุ)
- RiPR2 แสดง instance จาก Advanced Placement ได้ถูกต้องหรือไม่ ถ้าไม่ได้ให้ใช้ VPR
- Surface Wrap กับโหลทรงโค้ง คู่มือเตือนว่าอาจฉีกเมื่อข้ามขอบ
- GPU denoiser กับ animation ในเวอร์ชันนี้ หน้าคู่มือยังอ้าง OptiX 6.5 ซึ่งน่าจะเก่ากว่าของจริง
