import tkinter as tk
from PIL import Image, ImageTk
import math, time


WIDTH, HEIGHT = 600, 600
CENTER = (WIDTH // 2, HEIGHT // 2)
BG_COLOR = "#111111"

# Load Sharingan design (PNG)
img = Image.open("itachi_sharingan.png").resize((400, 400))

class SharinganCanvas:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0)
        self.canvas.pack()

        # Glow aura behind
        self.glow_item = self.canvas.create_oval(
            CENTER[0]-250, CENTER[1]-250,
            CENTER[0]+250, CENTER[1]+250,
            fill="#ff8080", outline=""
        )

        # Sharingan image on top
        self.tk_img = ImageTk.PhotoImage(img)
        self.item = self.canvas.create_image(CENTER[0], CENTER[1], image=self.tk_img)

        # Famous line (English + Japanese), initially invisible
        self.text_item = self.canvas.create_text(
            CENTER[0], HEIGHT-30,
            text="“You are already under my genjutsu.”\n君はもう私の幻術の中だ",
            fill="#111111", font=("Helvetica", 16, "bold"), justify="center"
        )
        self.text_alpha = 0  # start fully transparent

        # Rotation variables
        self.angle = 0
        self.rotation_speed = 10.0   # start fast
        self.target_speed = 5.0     # settle speed

        self.animate()

    def animate(self):
        # Decelerate from high speed to target speed
        if self.rotation_speed > self.target_speed:
            self.rotation_speed -= 0.05

        # Rotate Sharingan image
        self.angle = (self.angle + self.rotation_speed) % 360
        rotated = img.rotate(self.angle)
        self.tk_img = ImageTk.PhotoImage(rotated)
        self.canvas.itemconfig(self.item, image=self.tk_img)

        # Glow pulse faster at high speed, slower later
        pulse_rate = 4 if self.rotation_speed > 4 else 2
        glow_intensity = int(128 + 127 * math.sin(time.time() * pulse_rate))
        glow_color = f"#ff{glow_intensity:02x}{glow_intensity:02x}"
        self.canvas.itemconfig(self.glow_item, fill=glow_color)

        # Fade in text gradually
        if self.text_alpha < 255:
            self.text_alpha += 3  # increase brightness
            gray = f"#{self.text_alpha:02x}{self.text_alpha:02x}{self.text_alpha:02x}"
            self.canvas.itemconfig(self.text_item, fill=gray)

        self.root.after(30, self.animate)

# ---------- Run ----------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Itachi's Mangekyō Sharingan")
    root.configure(bg=BG_COLOR)
    app = SharinganCanvas(root)
    root.mainloop()
