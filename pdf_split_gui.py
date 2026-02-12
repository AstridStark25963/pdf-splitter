import fitz  # PyMuPDF
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

def split_pdf(input_pdf: Path, parts: int):
    if parts < 2:
        raise ValueError("分割份数必须 >= 2")
    src = fitz.open(input_pdf)
    out = fitz.open()

    for page in src:
        width, height = page.rect.width, page.rect.height
        slice_h = height / parts

        # 从上到下的矩形
        boxes = [
            fitz.Rect(0, (parts - i - 1) * slice_h, width, (parts - i) * slice_h)
            for i in range(parts)
        ]

        for box in boxes:
            new_page = out.new_page(width=width, height=slice_h)
            new_page.show_pdf_page(
                rect=fitz.Rect(0, 0, width, slice_h),
                docsrc=src,
                pno=page.number,
                clip=box,
            )
    # 输出文件名
    output_pdf = input_pdf.with_name(f"{input_pdf.stem}_split_{parts}.pdf")
    out.save(output_pdf)
    out.close()
    src.close()
    return output_pdf

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PDF 等分切割")
        self.resizable(False, False)
        self.pdf_path = tk.StringVar()
        self.parts = tk.IntVar(value=3)
        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 10, "pady": 5}

        frm = ttk.Frame(self)
        frm.grid(row=0, column=0, sticky="nsew", **pad)

        # 文件选择
        ttk.Label(frm, text="选择 PDF 文件:").grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frm, textvariable=self.pdf_path, width=45)
        entry.grid(row=1, column=0, sticky="we", **pad)
        ttk.Button(frm, text="浏览...", command=self.browse_file).grid(row=1, column=1, sticky="e")

        # 分割份数
        ttk.Label(frm, text="分割份数 (>=2):").grid(row=2, column=0, sticky="w")
        spin = ttk.Spinbox(frm, from_=2, to=20, textvariable=self.parts, width=5)
        spin.grid(row=2, column=1, sticky="w")

        # 输出按钮
        ttk.Button(frm, text="输出", command=self.run_split).grid(row=3, column=0, columnspan=2, pady=10)

    def browse_file(self):
        file_path = filedialog.askopenfilename(
            title="选择 PDF 文件",
            filetypes=[("PDF 文件", "*.pdf")],
        )
        if file_path:
            self.pdf_path.set(file_path)

    def run_split(self):
        path_str = self.pdf_path.get().strip()
        if not path_str:
            messagebox.showwarning("提示", "请先选择 PDF 文件")
            return
        try:
            parts = int(self.parts.get())
        except ValueError:
            messagebox.showerror("错误", "分割份数必须是整数")
            return
        if parts < 2:
            messagebox.showerror("错误", "分割份数必须 >= 2")
            return

        pdf_path = Path(path_str)
        if not pdf_path.exists():
            messagebox.showerror("错误", "文件不存在")
            return

        try:
            output_pdf = split_pdf(pdf_path, parts)
            messagebox.showinfo("完成", f"输出文件:\n{output_pdf}")
        except Exception as e:
            messagebox.showerror("错误", f"处理失败: {e}")

if __name__ == "__main__":
    app = App()
    app.mainloop()