from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import os

def create_test_pdf():
    """创建一个包含图片的测试PDF文件"""
    c = canvas.Canvas("test.pdf", pagesize=A4)
    
    # 添加一些文本
    c.drawString(100, 750, "测试PDF文件")
    c.drawString(100, 730, "这个PDF包含测试图片")
    
    # 添加一个简单的图形作为图片替代
    c.rect(100, 600, 200, 100, stroke=1, fill=0)
    c.drawString(110, 650, "测试图片1")
    
    c.rect(100, 450, 150, 80, stroke=1, fill=0)
    c.drawString(110, 490, "测试图片2")
    
    c.showPage()
    c.save()
    
    print("测试PDF文件已创建：test.pdf")

if __name__ == "__main__":
    create_test_pdf()