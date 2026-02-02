import math
import time
import sys

RESET = "\x1b[0m"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
CLEAR = "\x1b[2J"
HOME = "\x1b[H"

def fg_rgb(r: int, g: int, b: int) -> str:
    return f"\x1b[38;2;{r};{g};{b}m"

def clamp01(x: float) -> float:
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)

def inside_heart(xx: float, yy: float) -> bool:
    a = (xx * xx + yy * yy - 1.0)
    return (a * a * a - (xx * xx) * (yy * yy * yy)) <= 0.0

def render_frame(width_half=30, y_top=12, y_bottom=-12, sx=0.05, sy=0.12, t=0.0):
    # Single base color (red). We'll only change brightness.
    base_color = (255, 40, 40)

    max_r = math.sqrt((width_half * sx) ** 2 + (y_top * sy) ** 2)

    # Speed of the wavefront (normalized radius per second)
    speed = 0.35  # bigger => faster expansion
    # Thickness of the bright front (normalized units)
    thickness = 0.06
    # Tail length behind the front (normalized units)
    tail = 0.18

    # Wavefront position goes 0->1 and loops
    p = (t * speed) % 1.0

    lines = []
    for y in range(y_top, y_bottom, -1):
        parts = []
        for x in range(-width_half, width_half):
            xx = x * sx
            yy = y * sy

            if inside_heart(xx, yy):
                r = math.sqrt(xx * xx + yy * yy)
                rn = r / max_r  # 0..1

                # Distance from current wavefront
                d = rn - p

                # Brightness profile:
                # - peak at wavefront (d ~ 0)
                # - fades behind it (d < 0) over 'tail'
                # - mostly dark ahead of it (d > 0)
                if abs(d) <= thickness:
                    # very bright at the front
                    bright = 1.0
                elif -tail <= d < -thickness:
                    # fade behind the front
                    bright = 1.0 - ((-d - thickness) / (tail - thickness))
                    bright = clamp01(bright) * 0.85 + 0.15
                else:
                    # background glow (low but not zero)
                    bright = 0.08

                r_col = int(base_color[0] * bright)
                g_col = int(base_color[1] * bright)
                b_col = int(base_color[2] * bright)

                parts.append(f"{fg_rgb(r_col, g_col, b_col)}*{RESET}")
            else:
                parts.append(" ")
        lines.append("".join(parts))
    return "\n".join(lines)

def main():
    fps = 30.0
    dt = 1.0 / fps
    t0 = time.time()

    try:
        sys.stdout.write(HIDE_CURSOR + CLEAR)
        sys.stdout.flush()

        while True:
            t = time.time() - t0
            frame = render_frame(t=t)
            sys.stdout.write(HOME + frame)
            sys.stdout.flush()
            time.sleep(dt)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
