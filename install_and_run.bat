@echo off
chcp 65001 >nul
echo ========================================
echo    PDF图片提取工具 - 一键安装启动脚本
echo ========================================
echo.

:: 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.7+
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [信息] 检测到Python已安装
echo.

:: 检查并安装依赖
echo [信息] 正在检查并安装所需依赖...
pip install PyMuPDF

if errorlevel 1 (
    echo [警告] 依赖安装失败，尝试使用国内镜像...
    pip install -i https://pypi.tuna.tsinghua.edu.cn/simple PyMuPDF
)

if errorlevel 1 (
    echo [错误] 依赖安装失败，请检查网络连接
    pause
    exit /b 1
)

echo [成功] 依赖安装完成！
echo.

:: 启动GUI界面
echo [信息] 正在启动PDF图片提取工具...
echo.
echo 使用说明：
echo 1. 点击"浏览"选择PDF文件
echo 2. 选择输出文件夹（默认：pdf_images）
echo 3. 点击"开始提取"按钮
echo 4. 等待提取完成
echo.
echo 按任意键启动工具...
pause >nul

python yuanbao_python_20251020_YpHBYz.py

echo.
echo ========================================
echo   工具已退出，感谢使用！
echo ========================================
pause