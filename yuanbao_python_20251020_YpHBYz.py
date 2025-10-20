import fitz  # PyMuPDF库
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading

def extract_images_from_pdf(pdf_path, output_folder):
    """
    从PDF中提取所有图片并保存到指定文件夹
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    doc = fitz.open(pdf_path)
    img_count = 0
    
    for page_num in range(doc.page_count):
        page = doc.load_page(page_num)
        image_list = page.get_images(full=True)
        
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            
            # 根据图片类型保存
            image_ext = base_image["ext"]
            img_filename = f"page_{page_num+1}_img_{img_index}.{image_ext}"
            img_path = os.path.join(output_folder, img_filename)
            
            with open(img_path, "wb") as f:
                f.write(image_bytes)
            
            img_count +=1
    
    doc.close()
    return img_count

class PDFImageExtractorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF图片提取工具")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        
        # 创建主框架
        main_frame = ttk.Frame(root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # PDF文件选择
        ttk.Label(main_frame, text="PDF文件:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.pdf_path_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.pdf_path_var, width=40).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="浏览", command=self.browse_pdf).grid(row=0, column=2, padx=5, pady=5)
        
        # 输出文件夹选择
        ttk.Label(main_frame, text="输出文件夹:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.output_folder_var = tk.StringVar(value="pdf_images")
        ttk.Entry(main_frame, textvariable=self.output_folder_var, width=40).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(main_frame, text="浏览", command=self.browse_output).grid(row=1, column=2, padx=5, pady=5)
        
        # 进度条
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # 状态标签
        self.status_var = tk.StringVar(value="请选择PDF文件和输出文件夹")
        ttk.Label(main_frame, textvariable=self.status_var).grid(row=3, column=0, columnspan=3, pady=5)
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=20)
        
        ttk.Button(button_frame, text="开始提取", command=self.start_extraction).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="退出", command=root.quit).pack(side=tk.LEFT, padx=10)
        
    def browse_pdf(self):
        """选择PDF文件"""
        file_path = filedialog.askopenfilename(
            title="选择PDF文件",
            filetypes=[("PDF文件", "*.pdf"), ("所有文件", "*.*")]
        )
        if file_path:
            self.pdf_path_var.set(file_path)
    
    def browse_output(self):
        """选择输出文件夹"""
        folder_path = filedialog.askdirectory(title="选择输出文件夹")
        if folder_path:
            self.output_folder_var.set(folder_path)
    
    def start_extraction(self):
        """开始提取图片"""
        pdf_path = self.pdf_path_var.get()
        output_folder = self.output_folder_var.get()
        
        if not pdf_path:
            messagebox.showerror("错误", "请选择PDF文件")
            return
        
        if not output_folder:
            messagebox.showerror("错误", "请选择输出文件夹")
            return
        
        # 在新线程中执行提取操作
        self.progress.start()
        self.status_var.set("正在提取图片...")
        
        thread = threading.Thread(target=self.extract_images_thread, args=(pdf_path, output_folder))
        thread.daemon = True
        thread.start()
    
    def extract_images_thread(self, pdf_path, output_folder):
        """在新线程中提取图片"""
        try:
            img_count = extract_images_from_pdf(pdf_path, output_folder)
            self.root.after(0, self.extraction_complete, img_count)
        except Exception as e:
            self.root.after(0, self.extraction_error, str(e))
    
    def extraction_complete(self, img_count):
        """提取完成回调"""
        self.progress.stop()
        self.status_var.set(f"提取完成！共找到 {img_count} 张图片")
        messagebox.showinfo("完成", f"图片提取完成！共找到 {img_count} 张图片")
    
    def extraction_error(self, error_msg):
        """提取错误回调"""
        self.progress.stop()
        self.status_var.set("提取失败")
        messagebox.showerror("错误", f"提取过程中发生错误：\n{error_msg}")

def run_gui():
    """运行GUI界面"""
    root = tk.Tk()
    app = PDFImageExtractorGUI(root)
    root.mainloop()

def run_test():
    """运行本地测试"""
    print("=== PDF图片提取工具测试 ===")
    
    # 测试基本功能
    test_pdf = "test.pdf"  # 需要先创建一个测试PDF文件
    test_output = "test_output"
    
    if os.path.exists(test_pdf):
        try:
            img_count = extract_images_from_pdf(test_pdf, test_output)
            print(f"✓ 测试通过！成功提取 {img_count} 张图片")
        except Exception as e:
            print(f"✗ 测试失败：{e}")
    else:
        print("⚠ 未找到测试PDF文件，跳过功能测试")
    
    print("测试完成！")

if __name__ == "__main__":
    # 检查命令行参数
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_test()
    else:
        run_gui()