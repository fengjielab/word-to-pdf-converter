from docx2pdf import convert

def convert_word_to_pdf(docx_path, pdf_path):
  """
  将一个Word文档转换为PDF。

  Args:
    docx_path: Word文档的路径。
    pdf_path: 生成的PDF文件的保存路径。
  """
  try:
    convert(docx_path, pdf_path)
    print(f"成功将 {docx_path} 转换为 {pdf_path}")
  except Exception as e:
    print(f"转换失败：{e}")

# 示例用法
if __name__ == "__main__":
  # 将 "input.docx" 转换为 "output.pdf"
  # 请确保你的当前目录下有一个名为 "input.docx" 的文件
  convert_word_to_pdf("input.docx", "output.pdf")