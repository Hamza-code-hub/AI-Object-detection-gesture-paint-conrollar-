"""
╔══════════════════════════════════════════════════════════╗
║         AI Virtual Painter — Real-Time Hand Drawing       ║
║         Built with OpenCV + MediaPipe + NumPy             ║
╚══════════════════════════════════════════════════════════╝

Controls:
  - Raise INDEX FINGER only  → Drawing mode
  - Raise INDEX + MIDDLE     → Selection / Hover mode
  - Click color buttons (top bar) to switch colors
  - Click CLEAR button to wipe the canvas
"""

import cv2
import mediapipe as mp
import numpy as np
import time

# ─────────────────────────────────────────────
#  1. CONFIGURATION — Tweak these as you like
# ─────────────────────────────────────────────

WEBCAM_INDEX    = 0          # 0 = default webcam
FRAME_WIDTH     = 1280
FRAME_HEIGHT    = 720
BRUSH_THICKNESS = 15
ERASER_THICKNESS = 60

# Top UI bar height in pixels
HEADER_H = 120

# Color palette: (B, G, R) — OpenCV uses BGR
COLORS = {
    "RED"    : (0,   0,   220),
    "BLUE"   : (220, 80,  0  ),
    "GREEN"  : (0,   200, 60 ),
    "YELLOW" : (0,   220, 220),
    "PURPLE" : (200, 0,   180),
    "ERASER" : (0,   0,   0  ),   # will erase
    "CLEAR"  : None,               # special action
}

# Order and positions of buttons (will be computed dynamically)
BUTTON_ORDER = ["RED", "BLUE", "GREEN", "YELLOW", "PURPLE", "ERASER", "CLEAR"]

# ─────────────────────────────────────────────
#  2. BUTTON LAYOUT — build button definitions
# ─────────────────────────────────────────────

def build_buttons(frame_w, header_h):
    """
    Compute (x1, y1, x2, y2) for each toolbar button, evenly spaced.
    Returns a list of dicts: {name, color, rect}
    """
    n        = len(BUTTON_ORDER)
    margin   = 12
    btn_w    = (frame_w - margin * (n + 1)) // n
    btn_h    = header_h - margin * 2
    buttons  = []

    for i, name in enumerate(BUTTON_ORDER):
        x1 = margin + i * (btn_w + margin)
        y1 = margin
        x2 = x1 + btn_w
        y2 = y1 + btn_h
        buttons.append({"name": name, "color": COLORS[name], "rect": (x1, y1, x2, y2)})

    return buttons


# ─────────────────────────────────────────────
#  3. DRAWING HELPERS
# ─────────────────────────────────────────────

def draw_toolbar(frame, buttons, active_color, header_h):
    """
    Render the dark header bar and all color / action buttons.
    """
    # Dark translucent banner
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (frame.shape[1], header_h), (25, 25, 35), -1)
    cv2.addWeighted(overlay, 0.85, frame, 0.15, 0, frame)

    # Title text
    cv2.putText(frame, "AI Virtual Painter",
                (frame.shape[1] - 260, header_h - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (180, 180, 180), 1, cv2.LINE_AA)

    for btn in buttons:
        x1, y1, x2, y2 = btn["rect"]
        name  = btn["name"]
        color = btn["color"]

        if name == "CLEAR":
            # Special: white button with red label
            cv2.rectangle(frame, (x1, y1), (x2, y2), (240, 240, 240), -1)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (100, 100, 100), 2)
            cv2.putText(frame, "CLEAR", (x1 + 8, y1 + 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 200), 2, cv2.LINE_AA)

        elif name == "ERASER":
            cv2.rectangle(frame, (x1, y1), (x2, y2), (200, 200, 200), -1)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (80, 80, 80), 2)
            cv2.putText(frame, "ERASER", (x1 + 4, y1 + 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.48, (50, 50, 50), 2, cv2.LINE_AA)

        else:
            # Color swatch button
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, -1)

            # Highlight active selection with white border
            border_color = (255, 255, 255) if color == active_color else (60, 60, 60)
            border_thick = 3 if color == active_color else 1
            cv2.rectangle(frame, (x1, y1), (x2, y2), border_color, border_thick)

            # Label
            cv2.putText(frame, name, (x1 + 6, y1 + 28),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.48, (255, 255, 255), 1, cv2.LINE_AA)

            # Active indicator dot
            if color == active_color:
                cx = (x1 + x2) // 2
                cv2.circle(frame, (cx, y2 - 14), 5, (255, 255, 255), -1)


def get_finger_positions(hand_landmarks, w, h):
    """
    Extract pixel coords of key fingertip landmarks from MediaPipe.
    Returns dict with finger name → (x, y).
    Landmark indices: thumb=4, index=8, middle=12, ring=16, pinky=20
    Base of index=5, base of middle=9
    """
    lm = hand_landmarks.landmark
    def px(idx): return int(lm[idx].x * w), int(lm[idx].y * h)

    return {
        "index_tip"  : px(8),
        "middle_tip" : px(12),
        "index_mcp"  : px(5),   # knuckle of index
        "middle_mcp" : px(9),   # knuckle of middle
        "thumb_tip"  : px(4),
        "ring_tip"   : px(16),
        "pinky_tip"  : px(20),
        "wrist"      : px(0),
    }


def fingers_up(hand_landmarks):
    """
    Returns a list [thumb, index, middle, ring, pinky] where
    1 = finger extended, 0 = finger curled.
    Works for right hand; mirror logic for left if needed.
    """
    lm = hand_landmarks.landmark
    tips    = [4, 8, 12, 16, 20]
    bases   = [3, 6, 10, 14, 18]   # joint just below tip
    status  = []

    # Thumb: compare x (horizontal) — tip further right than base = up
    if lm[tips[0]].x < lm[bases[0]].x:
        status.append(1)
    else:
        status.append(0)

    # Other 4 fingers: tip higher (smaller y) than base = extended
    for tip, base in zip(tips[1:], bases[1:]):
        if lm[tip].y < lm[base].y:
            status.append(1)
        else:
            status.append(0)

    return status  # [thumb, index, middle, ring, pinky]


def point_in_rect(px, py, rect):
    """Return True if point (px,py) is inside rectangle (x1,y1,x2,y2)."""
    x1, y1, x2, y2 = rect
    return x1 < px < x2 and y1 < py < y2


# ─────────────────────────────────────────────
#  4. STATUS OVERLAY — mode + brush indicator
# ─────────────────────────────────────────────

def draw_status(frame, mode, draw_color, brush_size, fps, header_h):
    """
    Draw a small HUD in the bottom-left corner.
    """
    h, w = frame.shape[:2]
    bx, by = 18, h - 110
    cv2.rectangle(frame, (bx - 8, by - 8), (bx + 230, h - 18), (20, 20, 30), -1)
    cv2.rectangle(frame, (bx - 8, by - 8), (bx + 230, h - 18), (60, 60, 80), 1)

    mode_color = (0, 255, 180) if mode == "DRAWING" else (255, 200, 0)
    cv2.putText(frame, f"Mode : {mode}", (bx, by + 22),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, mode_color, 2, cv2.LINE_AA)

    cv2.putText(frame, f"Color: ", (bx, by + 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1, cv2.LINE_AA)
    swatch_x = bx + 72
    cv2.rectangle(frame, (swatch_x, by + 34), (swatch_x + 30, by + 56),
                  draw_color if draw_color else (200, 200, 200), -1)

    cv2.putText(frame, f"Brush: {brush_size}px", (bx, by + 78),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1, cv2.LINE_AA)

    cv2.putText(frame, f"FPS  : {fps:.0f}", (bx, by + 102) if by + 102 < h else (bx, h - 12),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (150, 150, 150), 1, cv2.LINE_AA)


# ─────────────────────────────────────────────
#  5. MAIN APPLICATION
# ─────────────────────────────────────────────

def main():
    # ── 5a. Camera setup ──────────────────────
    cap = cv2.VideoCapture(WEBCAM_INDEX)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,  FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    if not cap.isOpened():
        print("[ERROR] Cannot open webcam. Check WEBCAM_INDEX in config.")
        return

    # Read one frame to get actual resolution (may differ from requested)
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Could not read from webcam.")
        cap.release()
        return

    h, w = frame.shape[:2]
    print(f"[INFO] Camera resolution: {w}x{h}")

    # ── 5b. Build UI buttons ──────────────────
    buttons = build_buttons(w, HEADER_H)

    # ── 5c. Persistent canvas (black, same size as frame) ──
    canvas = np.zeros((h, w, 3), dtype=np.uint8)

    # ── 5d. MediaPipe Hands setup ─────────────
    mp_hands   = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils
    mp_styles  = mp.solutions.drawing_styles

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=1,           # one hand is plenty for painting
        min_detection_confidence=0.75,
        min_tracking_confidence=0.65,
    )

    # ── 5e. State variables ───────────────────
    draw_color    = COLORS["RED"]   # currently selected brush color
    prev_x, prev_y = None, None     # last drawn point (for smooth lines)
    mode          = "SELECTION"     # "DRAWING" or "SELECTION"
    cooldown_time = 0               # debounce button clicks

    # FPS tracking
    fps_prev_time = time.time()
    fps = 0

    print("[INFO] Virtual Painter running. Press 'Q' to quit.")

    # ── 5f. Main loop ─────────────────────────
    while True:
        ret, frame = cap.read()
        if not ret:
            print("[WARN] Frame read failed — skipping.")
            continue

        # Flip horizontally so it acts like a mirror (feels natural)
        frame = cv2.flip(frame, 1)

        # ── FPS calculation ──────────────────
        curr_time = time.time()
        fps = 1 / max(curr_time - fps_prev_time, 1e-6)
        fps_prev_time = curr_time

        # ── Convert to RGB for MediaPipe ─────
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        # ── Reset previous draw point if no hand ──
        if not results.multi_hand_landmarks:
            prev_x, prev_y = None, None
            mode = "SELECTION"

        # ── Hand detected ─────────────────────
        if results.multi_hand_landmarks:
            for hand_lm in results.multi_hand_landmarks:

                # Draw skeleton overlay on frame
                mp_drawing.draw_landmarks(
                    frame, hand_lm,
                    mp_hands.HAND_CONNECTIONS,
                    mp_styles.get_default_hand_landmarks_style(),
                    mp_styles.get_default_hand_connections_style(),
                )

                # Get finger states and positions
                f_status = fingers_up(hand_lm)
                positions = get_finger_positions(hand_lm, w, h)

                ix, iy = positions["index_tip"]   # index fingertip coords
                mx, my = positions["middle_tip"]  # middle fingertip coords

                index_up  = f_status[1]
                middle_up = f_status[2]

                # ── MODE DETECTION ────────────────────────
                # Two fingers up = selection / hover mode
                # One finger up  = drawing mode
                if index_up and middle_up:
                    mode = "SELECTION"
                    prev_x, prev_y = None, None  # break line continuity

                    # Check if hovering over toolbar buttons
                    if iy < HEADER_H and curr_time > cooldown_time:
                        for btn in buttons:
                            if point_in_rect(ix, iy, btn["rect"]):
                                if btn["name"] == "CLEAR":
                                    canvas = np.zeros((h, w, 3), dtype=np.uint8)
                                    cooldown_time = curr_time + 0.8  # 0.8s debounce
                                else:
                                    draw_color = btn["color"]
                                    cooldown_time = curr_time + 0.4

                    # Draw hover cursor (two-finger mode)
                    cv2.circle(frame, (ix, iy), 12, (255, 255, 0), 2)
                    cv2.circle(frame, (mx, my), 12, (255, 255, 0), 2)

                elif index_up and not middle_up:
                    mode = "DRAWING"

                    # Don't draw inside the toolbar zone
                    if iy > HEADER_H:
                        thickness = (ERASER_THICKNESS if draw_color == COLORS["ERASER"]
                                     else BRUSH_THICKNESS)

                        if prev_x is None or prev_y is None:
                            # First point — just remember it
                            prev_x, prev_y = ix, iy
                        else:
                            if draw_color == COLORS["ERASER"]:
                                # Erase by drawing black on canvas
                                cv2.line(canvas, (prev_x, prev_y), (ix, iy),
                                         (0, 0, 0), thickness)
                            else:
                                cv2.line(canvas, (prev_x, prev_y), (ix, iy),
                                         draw_color, thickness)
                            prev_x, prev_y = ix, iy

                    else:
                        # Finger moved into toolbar — stop drawing
                        prev_x, prev_y = None, None

                    # Draw fingertip cursor ring
                    tip_color = (200, 200, 200) if draw_color == COLORS["ERASER"] else draw_color
                    cv2.circle(frame, (ix, iy), BRUSH_THICKNESS // 2 + 4, tip_color, 2)
                    cv2.circle(frame, (ix, iy), 4, (255, 255, 255), -1)

                else:
                    # No recognized gesture → idle
                    mode = "SELECTION"
                    prev_x, prev_y = None, None

        # ── 5g. Merge canvas with live frame ──
        # Wherever canvas is non-black, overlay it on the frame
        canvas_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
        _, canvas_mask = cv2.threshold(canvas_gray, 5, 255, cv2.THRESH_BINARY)
        canvas_mask_inv = cv2.bitwise_not(canvas_mask)

        # Black out canvas area on live frame, then add canvas strokes
        frame_bg = cv2.bitwise_and(frame, frame, mask=canvas_mask_inv)
        canvas_fg = cv2.bitwise_and(canvas, canvas, mask=canvas_mask)
        frame = cv2.add(frame_bg, canvas_fg)

        # ── 5h. Draw UI on top ────────────────
        draw_toolbar(frame, buttons, draw_color, HEADER_H)
        brush_sz = ERASER_THICKNESS if draw_color == COLORS["ERASER"] else BRUSH_THICKNESS
        draw_status(frame, mode, draw_color, brush_sz, fps, HEADER_H)

        # Divider line below toolbar
        cv2.line(frame, (0, HEADER_H), (w, HEADER_H), (80, 80, 100), 2)

        # ── 5i. Show window ───────────────────
        cv2.imshow("AI Virtual Painter  |  Q to quit", frame)

        # ── 5j. Key bindings ─────────────────
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q'):
            print("[INFO] Quitting...")
            break
        elif key == ord('c') or key == ord('C'):
            canvas = np.zeros((h, w, 3), dtype=np.uint8)
            print("[INFO] Canvas cleared.")
        elif key == ord('s') or key == ord('S'):
            fname = f"painting_{int(time.time())}.png"
            cv2.imwrite(fname, canvas)
            print(f"[INFO] Canvas saved as {fname}")

    # ── 5k. Cleanup ───────────────────────────
    cap.release()
    hands.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
