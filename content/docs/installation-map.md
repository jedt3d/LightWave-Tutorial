# LightWave 3D 2026: แผนผังการติดตั้ง

สำรวจจากเครื่องจริงเมื่อ 2027-01-02 · LightWave 2026.0.0 (build วันที่ 15 มิ.ย. 2026)

## ตำแหน่งหลัก

| อะไร | อยู่ที่ไหน |
|---|---|
| โปรแกรม | `C:\Program Files\LightWaveDigital\LightWave_2026.0.0` (1.7 GB) |
| ค่าตั้งของผู้ใช้ | `%USERPROFILE%\.LightWaveDigital\LightWave\2026.0` |
| Content Directory | `%USERPROFILE%\Documents\LightWave3D_Content` |
| เวอร์ชัน 2024.2 (ไม่ใช้ในคอร์สนี้) | `C:\Program Files\LightWaveDigital\LightWave_2024.2.0` |

ReadMe เขียน path เป็น `.LightWave Digital` (มีเว้นวรรค) แต่โฟลเดอร์จริงคือ `.LightWaveDigital`

## โปรแกรมใน `bin\`

| ไฟล์ | หน้าที่ |
|---|---|
| `Modeler.exe` | สร้างและแก้ mesh, UV, vertex map |
| `Layout.exe` | จัดฉาก ทำ material แสง animation simulation และ render |
| `Hub.exe` | ซิงก์ object ระหว่าง Modeler กับ Layout (สลับด้วย `F12`) |
| `AssetBrowser.exe` | ดูและเปิด scene, object, ภาพ, render sequence |
| `ChronoSculpt.exe` | ปั้นแก้ mesh cache ตามเวลา |
| `nrc_controller.exe`, `nrc_tasker.exe` | network render รุ่นปัจจุบัน (แทน ScreamerNet) |
| `lwsn.exe` | render node แบบ command line |

## โฟลเดอร์ใน `support\`

| โฟลเดอร์ | เนื้อหา |
|---|---|
| `plugins\` | เครื่องมือเกือบทั้งหมด แบ่งตามหมวด (ดูตารางถัดไป) |
| `presets\` | preset ของ Surface, Cable, Construct, LD_Presets ฯลฯ |
| `python\`, `modules\` | Python 3.13 และ 2.7 พร้อม `lwsdk` |
| `genoma\` | rig สำเร็จรูปของ Genoma |
| `3rdparty_support\` | After Effects, GoZ, Godot, Unity |
| `layouts\keymaps\` | มีแค่ `LightWave9.xml` ซึ่งเป็น keymap เก่า |

SDK อยู่ที่ `sdk\lwsdk2026.0.zip`

### ปลั๊กอินที่คอร์สนี้ใช้

| ปลั๊กอิน | ไฟล์ |
|---|---|
| Advanced Bevel | `plugins\model\Adv_bevel.p` |
| Cable Maker / Pipe Maker | `plugins\model\CableMaker.p` |
| XAtlas UV | `plugins\model\xatlas_uv.p` |
| Advanced Placement | `plugins\animate\AdvancedPlacement.p` |
| Surface Wrap | `plugins\utility\lwSurfaceWrap.p` |
| RiPR2 | `plugins\RiPR\RiPR2.p` |
| Octane 2026.2 Prime | `plugins\octane_2026_2_prime\` |

## ไฟล์ config

| ไฟล์ | เก็บอะไร |
|---|---|
| `LW2026.0-64.CFG` | ค่าตั้ง Layout, path, resolution preset |
| `LW2026.0-64.menus.cfg` | เมนู Layout |
| `LW2026.0-64.keys.cfg` | คีย์ลัด Layout |
| `LWM2026.0-64*.cfg` | ชุดเดียวกันของ Modeler **ยังไม่มี** เพราะ Modeler 2026 ยังไม่เคยถูกเปิดและปิดบนเครื่องนี้ |
| `licenses\LICENSE.LWK` | license (ห้าม commit ขึ้น git) |

ก่อนปรับแต่งเมนูหรือคีย์ลัด ให้ปิด Layout, Modeler และ Hub แล้วสำรองโฟลเดอร์ `2026.0` ทั้งโฟลเดอร์

Shortcut มี option เสริม: `-0` ไม่ใช้ Hub, `-i` แยกขาดจากกัน, `-c"<path>"` ย้ายที่เก็บ config (ใช้ทำชุด config สำหรับเรียนโดยไม่แตะชุดทำงานจริงได้)

## ฮาร์ดแวร์เครื่องนี้

RTX 3080 Ti × 2, i7-14700K, RAM 64 GB ผ่านข้อกำหนดของ RiPR2 (RTX 20 ขึ้นไป) ส่วน Octane Prime ที่แถมมาใช้ GPU ได้ตัวเดียว

## คู่มือ

- **ไม่มี PDF ในชุดติดตั้ง** และ PDF ล่าสุดในหน้าดาวน์โหลดทางการเป็นของ [2020.0.2](https://www.lightwave3d.com/information-pages/downloads/) จึงไม่ควรใช้
- ใช้คู่มือออนไลน์ [LightWave 2026](https://docs.lightwave3d.com/2026/index_topic.html) (1,319 หน้า)
- บางหน้ายังไม่เสร็จ เช่น [OpenColor IO](https://docs.lightwave3d.com/2026/ocio.html) และ [Fiber FX](https://docs.lightwave3d.com/2026/fiber-fx2.html) ขึ้นว่า "Coming soon" ส่วนบางหน้ายังอ้างข้อมูลเวอร์ชันเก่า ต้องเทียบกับโปรแกรมจริงเสมอ
