# PDF图片提取工具

这是一个基于Python的PDF图片提取工具，使用PyMuPDF库从PDF文件中提取所有嵌入的图片。

## 功能特性

- 图形用户界面(GUI)操作
- 支持选择PDF文件和输出文件夹
- 实时进度显示
- 多线程处理，避免界面卡顿
- 错误处理和用户提示

## 安装依赖

```bash
pip install PyMuPDF
```

## 使用方法

### Windows一键安装启动（推荐）

双击运行以下脚本：

1. **首次使用**：运行 `install_and_run.bat`
   - 自动检查Python环境
   - 自动安装所需依赖
   - 自动启动工具

2. **后续使用**：运行 `run_tool.bat`
   - 直接启动工具界面

### 手动使用方式

#### 1. GUI界面模式
```bash
python yuanbao_python_20251020_YpHBYz.py
```

#### 2. 命令行测试模式
```bash
python yuanbao_python_20251020_YpHBYz.py test
```

#### 3. 直接调用函数
```python
from yuanbao_python_20251020_YpHBYz import extract_images_from_pdf

# 提取PDF中的图片
img_count = extract_images_from_pdf('input.pdf', 'output_folder')
print(f"成功提取 {img_count} 张图片")
```

## 界面说明

1. **PDF文件选择**：点击"浏览"按钮选择要提取图片的PDF文件
2. **输出文件夹选择**：选择图片保存的目标文件夹
3. **开始提取**：点击按钮开始提取过程
4. **进度显示**：实时显示提取进度
5. **状态提示**：显示当前操作状态和结果

## 注意事项

- 确保PDF文件没有密码保护
- 输出文件夹需要有写入权限
- 工具只能提取嵌入在PDF中的图片，无法提取矢量图形

## 文件结构

```
picexport/
├── yuanbao_python_20251020_YpHBYz.py  # 主程序
├── install_and_run.bat                # 一键安装启动脚本
├── run_tool.bat                       # 快速启动脚本
├── create_test_pdf.py                 # 测试PDF生成脚本
├── test.pdf                           # 测试PDF文件
└── README.md                          # 说明文档
```

## 技术支持

如遇到问题，请检查：
1. PyMuPDF库是否正确安装
2. PDF文件是否可正常打开
3. 输出文件夹是否有写入权限

## Windows一键启动说明

- **install_and_run.bat**: 首次使用脚本，包含环境检查和依赖安装
- **run_tool.bat**: 快速启动脚本，直接运行工具

双击相应脚本即可使用，无需命令行操作。