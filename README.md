# Word to PDF Converter

这是一个使用Python编写的简单脚本，可以将 `.docx` 格式的Word文档转换为 `.pdf` 格式。

## ✨ 功能特性

-   单个文件转换
-   (未来可以扩展批量转换等功能)

## ⚠️ 重要前提

在使用此脚本前，请确保您的电脑上已经**安装了 Microsoft Word** 应用程序。本脚本的转换功能依赖于调用Word程序来实现高质量的转换。

## 🚀 如何使用

请按照以下步骤来使用本脚本：

### 步骤 1: 下载代码

1.  访问本GitHub页面。
2.  点击页面上方绿色的 **<> Code** 按钮。
3.  选择 **Download ZIP** 将项目文件下载到您的电脑上。
4.  解压下载的 `word-to-pdf-converter-master.zip` 文件，您会得到一个文件夹。

### 步骤 2: 安装必要的软件和库

1.  **安装 Python**: 如果您的电脑没有安装Python，请从 [python.org](https://www.python.org/downloads/) 下载并安装最新版本。
    > **提示**: 在Windows上安装时，请务必勾选 **"Add Python to PATH"** 选项。

2.  **安装依赖库**: 打开您电脑的终端（在Windows上是 **命令提示符** 或 **PowerShell**），然后输入以下命令并按回车：
    ```bash
    pip install docx2pdf
    ```

### 步骤 3: 准备您的Word文档

将您需要转换的Word文档（例如 `我的报告.docx`）**复制并粘贴**到您在步骤1中解压的那个文件夹里。确保它和 `wordtopdf.py` 文件在同一个地方。

### 步骤 4: 修改并运行脚本

1.  使用记事本或任何代码编辑器打开 `wordtopdf.py` 文件。
2.  找到文件最下方的这两行代码：
    ```python
    # 将 "input.docx" 转换为 "output.pdf"
    convert_word_to_pdf("input.docx", "output.pdf")
    ```
3.  **修改文件名**:
    -   将 `"input.docx"` 修改为您自己的Word文档的文件名，例如 `"我的报告.docx"`。
    -   您可以选择性地将 `"output.pdf"` 修改为您想要的PDF文件名，例如 `"最终版报告.pdf"`。
    
    修改后的代码应该看起来像这样：
    ```python
    # 将 "我的报告.docx" 转换为 "最终版报告.pdf"
    convert_word_to_pdf("我的报告.docx", "最终版报告.pdf")
    ```
4.  保存并关闭文件。

5.  **运行脚本**: 回到您刚才打开的终端（命令提示符），使用 `cd` 命令进入该文件夹，然后运行脚本：
    ```bash
    python wordtopdf.py
    ```

### 步骤 5: 获取转换后的PDF

运行成功后，一个新的PDF文件（例如 `最终版报告.pdf`）就会出现在同一个文件夹里。转换完成！# word-to-pdf-converter
A Python script to convert Word documents to PDF
