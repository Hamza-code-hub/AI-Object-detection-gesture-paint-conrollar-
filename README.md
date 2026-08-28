<!-- BANNER -->
<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=AI%20Virtual%20Painter&fontSize=70&fontColor=fff&animation=twinkling&fontAlignY=35&desc=Paint%20Without%20Touching%20a%20Thing%20🎨&descAlignY=55&descSize=20"/>

<!-- TYPING ANIMATION -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&pause=1000&color=A855F7&center=true&vCenter=true&width=700&lines=Real-time+Hand+Tracking+Drawing+App;Built+with+Python+%7C+OpenCV+%7C+MediaPipe;No+Mouse.+No+Stylus.+Just+Your+Hand.+%F0%9F%96%90%EF%B8%8F;Computer+Vision+%2B+Creative+Expression+%E2%9C%A8" alt="Typing SVG" />

<br/><br/>


<!-- BADGES ROW 1 -->
<p>
  <img src="https://img.shields.io/badge/Python-3.9--3.11-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>
  <img src="https://img.shields.io/badge/MediaPipe-Hands-FF6F00?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>
</p>

<!-- BADGES ROW 2 -->
<p>
  <img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/github/stars/YOUR_USERNAME/AI_Virtual_Painter?style=for-the-badge&color=yellow&logo=github"/>
</p>

<!-- QUICK LINKS -->
<p>
  <a href="#-demo"><img src="https://img.shields.io/badge/🎬-Watch Demo-purple?style=flat-square"/></a>
  &nbsp;
  <a href="#%EF%B8%8F-installation--setup"><img src="https://img.shields.io/badge/⚡-Quick Start-blue?style=flat-square"/></a>
  &nbsp;
  <a href="#-how-it-works"><img src="https://img.shields.io/badge/🧠-How It Works-orange?style=flat-square"/></a>
  &nbsp;
  <a href="#%EF%B8%8F-roadmap"><img src="https://img.shields.io/badge/🗺️-Roadmap-green?style=flat-square"/></a>
</p>

</div>

---

## 📚 Table of Contents

<details open>
<summary>Click to expand</summary>

- [🎯 About The Project](#-about-the-project)
- [✨ Features](#-features)
- [🎬 Demo](#-demo)
- [🧠 How It Works](#-how-it-works)
- [🛠️ Tech Stack](#%EF%B8%8F-tech-stack)
- [📁 Project Structure](#-project-structure)
- [⚙️ Installation & Setup](#%EF%B8%8F-installation--setup)
- [▶️ Running the App](#%EF%B8%8F-running-the-app)
- [🖐️ Gesture Controls](#%EF%B8%8F-gesture-controls)
- [🎨 Color Palette](#-color-palette)
- [🔧 Configuration](#-configuration)
- [🗺️ Roadmap](#%EF%B8%8F-roadmap)
- [🐛 Troubleshooting](#-troubleshooting)
- [📹 Demo Recording Tips](#-demo-recording-tips)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)

</details>

---

## 🎯 About The Project

<img align="right" width="280" src="https://media.giphy.com/media/LaVp0AyqR5bGsC5Cbm/giphy.gif"/>

**AI Virtual Painter** is a computer vision project that transforms any webcam into an interactive drawing canvas. Using real-time hand tracking powered by **MediaPipe**, the app detects 21 hand landmarks and maps your finger movements to brush strokes — all without touching a single physical input device.

Whether you're exploring gesture-based interfaces, building a portfolio project, or just having fun with CV — this app is a fantastic starting point.

> **"The best interface is no interface."** — This project takes that literally.

### Why This Project?
- 🔬 Explores the intersection of **AI**, **Computer Vision** & **UX**
- 🧪 Hands-on practice with **MediaPipe** & **OpenCV**
- 🎓 Beginner-friendly — single file, fully commented code
- 🚀 Perfect **portfolio project** to stand out on LinkedIn & GitHub

<br clear="right"/>

---

## ✨ Features

<div align="center">

```
╔══════════════════════════════════════════════════════════════╗
║                    FEATURE HIGHLIGHTS                        ║
╠══════════════╦═══════════════════════════════════════════════╣
║  🎨 Draw      ║  Freehand drawing with index finger          ║
║  ✌️  Select   ║  Two-finger gesture for color toolbar        ║
║  🌈 Colors    ║  5 vibrant colors + eraser, switchable live  ║
║  🧹 Clear     ║  Wipe canvas via gesture or keypress         ║
║  💾 Save      ║  Export to PNG with one keypress             ║
║  ⚡ Real-Time ║  21-point hand tracking at 720p HD           ║
║  🔧 Config    ║  Brush size, eraser, resolution all tweakable║
╚══════════════╩═══════════════════════════════════════════════╝
```

</div>

---

## 🎬 Demo

<div align="center">

> 📌 **Replace the block below with your own screen recording or GIF!**  
> Record a short demo and add it to the repo as `demo.gif`.

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│         🎥  [ Your Demo GIF Goes Here ]             │
│                                                     │
│   Replace this block with:                         │
│   ![Demo](demo.gif)                                 │
│                                                     │
│   Tip: Use ShareX or OBS Studio to record it!      │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 🔴 Live Preview Walkthrough

| Step | What Happens |
|:---:|:---|
| 1️⃣ | App launches → webcam feed appears with **color toolbar** at the top |
| 2️⃣ | Raise ✌️ two fingers → enter **Selection Mode** → hover over a color |
| 3️⃣ | Lower to ☝️ one finger → enter **Draw Mode** → draw freely |
| 4️⃣ | Hover over **ERASER** to erase, **CLEAR** to reset entire canvas |
| 5️⃣ | Press `S` to save your artwork as a timestamped `.png` file |

</div>

---

## 🧠 How It Works

<div align="center">

```
┌──────────────────────────────────────────────────────────────────┐
│                     PROCESSING PIPELINE                          │
└──────────────────────────────────────────────────────────────────┘

  📷 Webcam Frame
        │
        ▼
  ┌──────────────┐
  │  OpenCV      │  ← Capture & flip frame (BGR format)
  │  VideoCapture│
  └──────┬───────┘
         │
         ▼
  ┌──────────────────┐
  │  MediaPipe Hands │  ← Detect 21 hand landmarks in real-time
  │  (RGB conversion)│     Each joint = x, y, z coordinates
  └──────┬───────────┘
         │
         ▼
  ┌──────────────────┐
  │  Gesture Logic   │  ← Fingers up? Index only → Draw Mode
  │  (Finger Counter)│     Index + Middle up  → Select Mode
  └──────┬───────────┘
         │
         ▼
  ┌──────────────────────────────────────┐
  │         Mode Dispatcher              │
  ├─────────────────┬────────────────────┤
  │   DRAW MODE     │   SELECT MODE      │
  │  Track tip of   │  Check if finger   │
  │  index finger   │  hovers a toolbar  │
  │  → draw line on │  button → update   │
  │    canvas array │  active color      │
  └────────┬────────┴────────────────────┘
           │
           ▼
  ┌──────────────────┐
  │  Canvas Overlay  │  ← NumPy mask blends canvas onto webcam feed
  │  (NumPy masking) │     Black pixels → transparent, colors → opaque
  └──────┬───────────┘
         │
         ▼
  🖥️  Final Frame displayed via cv2.imshow()
```

</div>

### 🖐️ MediaPipe 21-Point Hand Skeleton

```
                    8   12  16  20       ← Fingertips
                    |   |   |   |
                7   11  15  19
                |   |   |   |
            6   10  14  18
            |   |   |   |
        5   9   13  17
         \  |   |   |
          4  \  |   |
          |   2-3   |
          3    \    |
          |     \   |
          2      1--0  ← Wrist
          |
          0
```

> **Drawing uses landmark `8`** (index fingertip). Selection checks both `8` and `12` (middle tip) to detect the ✌️ gesture.

---

## 🛠️ Tech Stack

<div align="center">

| Technology | Version | Purpose |
|:---:|:---:|:---|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | 3.9 – 3.11 | Core language |
| ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white) | 4.x | Webcam capture, frame rendering, drawing primitives |
| ![MediaPipe](https://img.shields.io/badge/MediaPipe-FF6F00?style=flat-square&logo=google&logoColor=white) | 0.10.x | Real-time 21-point hand landmark detection |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) | latest | Canvas array management, pixel masking & blending |

</div>

---

## 📁 Project Structure

```
📦 AI_Virtual_Painter/
│
├── 🐍 virtual_painter.py             ← Main app (single file, fully runnable)
├── 📄 requirements.txt               ← Python dependencies
├── 📖 README.md                      ← You are here!
│
│   (Generated at runtime)
├── 🖼️  canvas_YYYYMMDD_HHMMSS.png   ← Saved when you press S
└── 🗂️  venv/                         ← Virtual environment (gitignored)
```

---

## ⚙️ Installation & Setup

### ✅ Prerequisites

| Requirement | Version | Check |
|:---:|:---:|:---:|
| Python | 3.9 – 3.11 | `python --version` |
| pip | latest | `pip --version` |
| Webcam | any | Physical device |

---

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Virtual_Painter.git
cd AI_Virtual_Painter
```

### 2️⃣ Create a Virtual Environment

```bash
# Create the environment
python -m venv venv

# ── Activate ──────────────────────────────────────────
# Windows (CMD)
venv\Scripts\activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ **Python 3.12 users:** MediaPipe 0.10.x isn't compatible yet.  
> Recreate the venv with: `py -3.11 -m venv venv` (Windows) or `python3.11 -m venv venv`

---

## ▶️ Running the App

<table>
<tr>
<th>💻 Terminal</th>
<th>🖥️ VS Code</th>
</tr>
<tr>
<td>

```bash
python virtual_painter.py
```

</td>
<td>

1. `File → Open Folder → AI_Virtual_Painter`  
2. `Ctrl+Shift+P` → **Python: Select Interpreter** → `venv`  
3. Open `virtual_painter.py` → Press **`F5`**

</td>
</tr>
</table>

> A window titled **`AI Virtual Painter | Q to quit`** will launch with your live webcam feed and color toolbar.

---

## 🖐️ Gesture Controls

<div align="center">

### ✋ Hand Modes

| Gesture | Mode | What It Does |
|:---:|:---:|:---|
| ☝️ Index finger only | `DRAW MODE` | Tracks fingertip → paints colored stroke on canvas |
| ✌️ Index + Middle up | `SELECT MODE` | Hover toolbar to pick color or clear canvas |

### 🎨 Toolbar Actions *(in Select Mode)*

| Hover Target | Action |
|:---:|:---|
| 🔴 🔵 🟢 🟡 🟣 Color buttons | Switch active brush color |
| ⬛ ERASER | Switch to eraser (paints black) |
| 🗑️ CLEAR | Instantly wipe the entire canvas |

### ⌨️ Keyboard Shortcuts

| Key | Action |
|:---:|:---|
| `S` | 💾 Save canvas as timestamped `.png` |
| `C` | 🧹 Clear canvas |
| `Q` | 🚪 Quit the application |

</div>

---

## 🎨 Color Palette

<div align="center">

| Swatch | Name | BGR Value | Hex Equivalent |
|:---:|:---:|:---:|:---:|
| 🔴 | **RED** | `(0, 0, 220)` | `#DC0000` |
| 🔵 | **BLUE** | `(220, 80, 0)` | `#0050DC` |
| 🟢 | **GREEN** | `(0, 200, 60)` | `#3CC800` |
| 🟡 | **YELLOW** | `(0, 220, 220)` | `#DCDC00` |
| 🟣 | **PURPLE** | `(200, 0, 180)` | `#B400C8` |
| ⬛ | **ERASER** | `(0, 0, 0)` | Paints black to erase |

> 💡 **Custom color tip:** OpenCV uses **BGR** (not RGB). To add a color like orange `#FF8000`, use `(0, 128, 255)`.

</div>

---

## 🔧 Configuration

Tune everything at the top of `virtual_painter.py`:

```python
# ─────────────────────────────────────────────────────────────
#  ⚙️  CONFIGURATION  —  Tweak these values to your liking
# ─────────────────────────────────────────────────────────────

WEBCAM_INDEX     = 0     # 🎥 Try 1 or 2 for external webcam
BRUSH_THICKNESS  = 15    # 🖌️  Stroke width in pixels  (range: 5–40)
ERASER_THICKNESS = 60    # 🧹 Eraser radius in pixels  (range: 30–120)
FRAME_WIDTH      = 1280  # 📐 Camera width  (use 640 for faster perf)
FRAME_HEIGHT     = 720   # 📐 Camera height (use 480 for faster perf)

# ─────────────────────────────────────────────────────────────
```

| Setting | Lower Value Effect | Higher Value Effect |
|---|---|---|
| `BRUSH_THICKNESS` | Fine detail strokes | Bold, thick strokes |
| `ERASER_THICKNESS` | Precise spot erasing | Wipe large areas fast |
| `FRAME_WIDTH/HEIGHT` | ⚡ Better performance | 🖼️ Higher visual quality |

---

## 🗺️ Roadmap

> Have an idea? [Open an issue](https://github.com/YOUR_USERNAME/AI_Virtual_Painter/issues) or submit a PR!

- [x] 🎨 Freehand drawing with index finger
- [x] ✌️ Two-finger selection mode
- [x] 🌈 Multi-color toolbar
- [x] 💾 Save canvas as PNG
- [x] ⌨️ Keyboard shortcuts (S / C / Q)
- [ ] 🖊️ Adjustable brush size via pinch gesture
- [ ] 🔷 Shape drawing mode (circle, rectangle, line)
- [ ] 📝 Text annotation overlay
- [ ] 🎞️ Record drawing session as GIF/video
- [ ] 🤲 Two-hand support (draw + control simultaneously)
- [ ] 🌐 Web version via Flask + WebSockets
- [ ] 📱 Mobile port via Kivy or BeeWare

---

## 🐛 Troubleshooting

<details>
<summary><b>🔍 Click to expand all solutions</b></summary>

<br/>

| ❗ Problem | ✅ Solution |
|---|---|
| 📷 **Camera not opening** | Change `WEBCAM_INDEX = 1` or `2`; ensure no other app is using the camera |
| ❌ **ModuleNotFoundError: mediapipe** | Confirm venv is active, then run `pip install -r requirements.txt` |
| 🐌 **Laggy / choppy drawing** | Set `FRAME_WIDTH = 640` and `FRAME_HEIGHT = 480` in config |
| 🖐️ **Hand not detected** | Improve room lighting; move your hand slower; ensure full hand is in frame |
| 🐍 **Python 3.12 mediapipe crash** | Recreate venv using Python 3.10 or 3.11 |
| 🪟 **PowerShell activation blocked** | Run: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| 🎨 **Drawing lags behind finger** | Reduce `BRUSH_THICKNESS`; lower camera resolution |
| 💾 **Save not working** | Check write permissions on the project folder |

</details>

---

## 📹 Demo Recording Tips

<details>
<summary><b>📸 Click to expand — How to record a viral portfolio video</b></summary>

<br/>

### 🛠️ Setup Checklist
- [ ] 💡 Front-facing light (window or desk lamp) — eliminate hand shadows
- [ ] 🖼️ Clean background — plain wall or tidy bookshelf
- [ ] 🎬 Install [OBS Studio](https://obsproject.com/) (free) for screen + webcam overlay
- [ ] 📐 Set OBS canvas to **1280×720** or **1920×1080**
- [ ] 🔇 Mute mic if you'll add music or voiceover in post-production

### 🎥 Shot Composition
1. **Wide shot** — show full hand + painting window side by side
2. **Zoom in** — draw something recognisable (your name, a smiley, a landscape)
3. **Color switch mid-draw** — let viewers see the selection mechanic live
4. **CLEAR + redraw** — demonstrate the reset flow to wrap the demo

### 🎙️ 30–60 Second Script
```
0:00 → "I built a painter you control with just your hand — no touch, no mouse."
0:05 → Show ✌️ selection mode + hover over color toolbar
0:12 → Switch to ☝️ draw mode → write your name or draw a shape
0:25 → Erase a section with eraser, switch color, continue drawing
0:40 → Hover CLEAR → canvas wipes → quick fresh drawing
0:55 → "Built with Python, OpenCV & MediaPipe. GitHub link in comments ⬇️"
```

### 📣 Post Strategy for LinkedIn
| Tip | Details |
|---|---|
| 📝 Captions | Fix LinkedIn's auto-generated captions for accuracy |
| 🔗 First comment | GitHub link + `#ComputerVision #Python #OpenCV #MediaPipe #AI` |
| 📅 Best time to post | **Tuesday–Thursday, 8–10 AM** your local time |
| 🖼️ Thumbnail | Screenshot of colorful drawing overlaid on your webcam feed |
| 🎵 Background music | Add a lo-fi beat in post for higher watch time |

</details>

---

## 🤝 Contributing

Contributions make the open-source community an amazing place to learn and build. Any contribution is **greatly appreciated**!

```bash
# 1. Fork the project on GitHub

# 2. Clone your fork
git clone https://github.com/YOUR_USERNAME/AI_Virtual_Painter.git

# 3. Create your feature branch
git checkout -b feature/AmazingFeature

# 4. Commit your changes (use conventional commits!)
git commit -m "✨ feat: add AmazingFeature"

# 5. Push to your fork
git push origin feature/AmazingFeature

# 6. Open a Pull Request on GitHub 🎉
```

### 🐞 Found a Bug?
[Open an Issue](https://github.com/YOUR_USERNAME/AI_Virtual_Painter/issues) and include:
- Your OS & Python version
- Steps to reproduce
- Expected vs actual behaviour
- Screenshots or error logs if available

---

## 📜 License

Distributed under the **MIT License** — free to use, modify, and distribute with attribution.

```
MIT License

Copyright (c) 2025 YOUR_NAME

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software to use, copy, modify, merge, publish, and/or distribute it,
subject to the conditions in the LICENSE file.
```

See [`LICENSE`](LICENSE) for the full text.

---

<!-- FOOTER WAVE -->
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=120&section=footer"/>

<div align="center">

### 🌟 Found this useful? Drop a star — it takes 1 second and means a lot!

<a href="https://github.com/YOUR_USERNAME/AI_Virtual_Painter">
  <img src="https://img.shields.io/github/stars/YOUR_USERNAME/AI_Virtual_Painter?style=social" alt="Stars"/>
</a>
&nbsp;&nbsp;
<a href="https://github.com/YOUR_USERNAME/AI_Virtual_Painter/fork">
  <img src="https://img.shields.io/github/forks/YOUR_USERNAME/AI_Virtual_Painter?style=social" alt="Forks"/>
</a>

<br/><br/>

*Made with ❤️, Python, and way too much caffeine ☕*

**Fork it · Star it · Extend it · Make it yours.**

</div>
