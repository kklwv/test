import tkinter as tk
from tkinter import colorchooser


class PaintApp:
    def __init__(self, root):
        self.root = root
        self.root.title("绘画面板")
        self.root.geometry("1000x700")

        self.current_color = "#000000"
        self.current_size = 2
        self.eraser_mode = False
        self.last_x = None
        self.last_y = None

        self._build_ui()

    def _build_ui(self):
        toolbar = tk.Frame(self.root, bg="#f8f7f7", padx=10, pady=10)
        toolbar.pack(fill="x")

        tk.Button(toolbar, text="选择颜色", command=self.choose_color).pack(side="left", padx=5)
        tk.Button(toolbar, text="清空画布", command=self.clear_canvas).pack(side="left", padx=5)

        self.eraser_button = tk.Button(toolbar, text="橡皮擦：关", command=self.toggle_eraser)
        self.eraser_button.pack(side="left", padx=5)

        tk.Label(toolbar, text="笔刷大小:").pack(side="left", padx=(10, 5))
        self.size_var = tk.IntVar(value=self.current_size)
        tk.Scale(
            toolbar,
            from_=1,
            to=30,
            orient="horizontal",
            variable=self.size_var,
            command=self.update_size,
        ).pack(side="left", padx=5)

        self.canvas = tk.Canvas(self.root, bg="white", highlightthickness=1, highlightbackground="#cccccc")
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)

    def choose_color(self):
        color = colorchooser.askcolor(title="选择颜色")[1]
        if color:
            self.current_color = color

    def update_size(self, _=None):
        self.current_size = self.size_var.get()

    def toggle_eraser(self):
        self.eraser_mode = not self.eraser_mode
        state = "开" if self.eraser_mode else "关"
        self.eraser_button.config(text=f"橡皮擦：{state}")

    def clear_canvas(self):
        self.canvas.delete("all")

    def start_draw(self, event):
        self.last_x = event.x
        self.last_y = event.y

    def draw(self, event):
        if self.last_x is None or self.last_y is None:
            return

        color = "white" if self.eraser_mode else self.current_color
        self.canvas.create_line(
            self.last_x,
            self.last_y,
            event.x,
            event.y,
            width=self.current_size,
            fill=color,
            capstyle=tk.ROUND,
            smooth=True,
        )
        self.last_x = event.x
        self.last_y = event.y

    def stop_draw(self, _event):
        self.last_x = None
        self.last_y = None


if __name__ == "__main__":
    root = tk.Tk()
    app = PaintApp(root)
    root.mainloop()
