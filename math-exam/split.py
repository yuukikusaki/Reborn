from PyPDF2 import PdfReader, PdfWriter
import pdfplumber
import os

# ===================== 配置区（你只需要看这里）=====================
PDF_PATH = "每日计算题练习.pdf"  # 你的PDF文件名
OUTPUT_DIR = "数学一_分章节习题"    # 输出文件夹

# 数一章节标题 + 关键词（用来自动定位分割）
CHAPTERS = [
    ("第01章_函数极限连续", "函数、极限、连续"),
    ("第02章_导数与微分", "导数与微分"),
    ("第03章_导数应用", "导数应用"),
    ("第04章_定积分与反常积分", "定积分与反常积分"),
    ("第05章_定积分的应用", "定积分的应用"),
    ("第06章_微分方程", "微分方程"),
    ("第07章_多元函数微分学", "多元函数微分学"),
    ("第08章_二重积分", "二重积分"),
    ("第09章_无穷级数", "无穷级数"),
]
# ==================================================================

def split_pdf_by_chapters():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    reader = PdfReader(PDF_PATH)
    pdf = pdfplumber.open(PDF_PATH)

    # 1. 搜索每一章的起始页码
    chapter_pages = []
    for chapter_name, keyword in CHAPTERS:
        found_page = None
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text and keyword in text:
                found_page = i + 1  # 转成1开始
                break
        chapter_pages.append((chapter_name, keyword, found_page))

    # 2. 按章节分割PDF
    pages = [p[2] for p in chapter_pages if p[2]]
    pages.append(len(pdf.pages) + 1)  # 最后一章结束页

    for idx, (ch_name, _, start) in enumerate(chapter_pages):
        if not start:
            continue

        end = pages[idx + 1] - 1
        writer = PdfWriter()

        for page_num in range(start - 1, end):
            writer.add_page(reader.pages[page_num])

        save_path = os.path.join(OUTPUT_DIR, f"{ch_name}.pdf")
        with open(save_path, "wb") as f:
            writer.write(f)
        print(f"✅ 已生成：{ch_name}.pdf （第{start}页~第{end}页）")

    pdf.close()
    print("\n🎉 全部分割完成！文件夹：", OUTPUT_DIR)

if __name__ == "__main__":
    split_pdf_by_chapters()