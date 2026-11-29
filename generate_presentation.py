import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    c_navy = RGBColor(0, 44, 108)
    c_dark = RGBColor(10, 37, 64)
    c_blue = RGBColor(2, 132, 199)
    c_orange = RGBColor(249, 115, 22)
    c_green = RGBColor(16, 185, 129)
    c_red = RGBColor(239, 68, 68)
    c_text_dark = RGBColor(15, 23, 42)
    c_text_muted = RGBColor(100, 116, 139)
    c_white = RGBColor(255, 255, 255)
    c_card_bg = RGBColor(248, 250, 252)
    c_card_border = RGBColor(226, 232, 240)

    def add_header(slide, title_text, category_text, presenter_tag=None, slide_num=""):
        header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = c_navy
        header_box.line.color.rgb = c_navy

        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(8), Inches(0.3))
        p_cat = cat_box.text_frame.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = c_orange

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(8.5), Inches(0.65))
        p_title = title_box.text_frame.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(19)
        p_title.font.bold = True
        p_title.font.color.rgb = c_white

        if presenter_tag:
            badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.6), Inches(0.28), Inches(2.9), Inches(0.55))
            badge.fill.solid()
            badge.fill.fore_color.rgb = c_dark
            badge.line.color.rgb = c_orange
            badge.line.width = Pt(1.5)
            p_b = badge.text_frame.paragraphs[0]
            p_b.alignment = PP_ALIGN.CENTER
            p_b.text = presenter_tag
            p_b.font.size = Pt(10)
            p_b.font.bold = True
            p_b.font.color.rgb = c_white

        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = c_orange
        stripe.line.fill.background()

        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.7), Inches(0.35))
        p_f = footer_box.text_frame.paragraphs[0]
        p_f.text = f"GS1 AI Logistics Navigator  |  Chương 3: GS1 trong logistics & mua sắm điện tử  |  CLO2-CLO5  |  {slide_num}"
        p_f.font.size = Pt(9)
        p_f.font.color.rgb = c_text_muted

    # --- SLIDE 1: COVER ---
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_navy
    bg1.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.0), Inches(11), Inches(0.4))
    p = tb.text_frame.paragraphs[0]
    p.text = "BÁO CÁO NGHIÊN CỨU & BẢO VỆ ĐỒ ÁN LOGISTICS 4.0  •  NHÓM 6 THÀNH VIÊN"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_orange

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(1.8))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.text = "AI KIỂM TRA CHẤT LƯỢNG & ĐỐI SOÁT\nDỮ LIỆU GS1 TRONG CHUỖI LOGISTICS"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = c_white

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(3.6), Inches(11.3), Inches(0.9))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.text = "Giải pháp lai Rule-based (Modulo 10 Checksum) & Machine Learning (PhoBERT + Random Forest)\ntối ưu hóa phân loại GPC Brick, làm sạch Master Data và truy xuất nguồn gốc end-to-end"
    p.font.size = Pt(13.5)
    p.font.color.rgb = RGBColor(224, 242, 254)

    # Badges
    clo_tags = [("Chương 3: GS1 Logistics", c_orange), ("CLO2: GS1 Core", c_blue), ("CLO3: AI & NLP", c_green), ("CLO4: Metrics & KPIs", RGBColor(168, 85, 247)), ("CLO5: Master Data MDG", RGBColor(234, 179, 8))]
    x = 1.0
    for txt, col in clo_tags:
        b = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(4.8), Inches(2.2), Inches(0.42))
        b.fill.solid()
        b.fill.fore_color.rgb = c_dark
        b.line.color.rgb = col
        p = b.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.text = txt
        p.font.size = Pt(9)
        p.font.bold = True
        p.font.color.rgb = c_white
        x += 2.3

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(5.9), Inches(11.3), Inches(0.8))
    p = tb.text_frame.paragraphs[0]
    p.text = "Nhóm thực hiện: 6 Thành viên phụ trách 6 mắt xích chuyên môn"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_white
    p2 = tb.text_frame.add_paragraph()
    p2.text = "TV1: Đặt vấn đề & Bối cảnh | TV2: Chuẩn GS1 & Modulo 10 | TV3: Kiến trúc AI Dual-Engine | TV4: Hệ thống Web Demo | TV5: Ngoại lệ & Active Learning | TV6: KPIs & Quản trị MDG"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = RGBColor(148, 163, 184)

    # --- SLIDE 2: PHÂN CÔNG 6 THÀNH VIÊN ---
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Phân Công Nhiệm Vụ 6 Thành Viên Thuyết Trình", "TỔNG QUAN PHÂN CÔNG BÁO CÁO", None, "Slide 2 / 20")
    members = [
        ("THÀNH VIÊN 1", "Trưởng Nhóm / Đặt Vấn Đề", "Bối cảnh chuỗi cung ứng số, thách thức dữ liệu bẩn và bài toán thất thoát truy xuất (Chương 3, CLO2).", "Slide 3–5", c_orange),
        ("THÀNH VIÊN 2", "Chuyên Viên Chuẩn GS1", "Vai trò GS1, bộ tứ chuẩn GTIN, SSCC, GLN, GPC Brick. Modulo 10 Checksum, mã vạch / QR / RFID.", "Slide 6–9", c_blue),
        ("THÀNH VIÊN 3", "Kỹ Sư AI & Machine Learning", "Kiến trúc mô hình lai: Rule-based + PhoBERT & Random Forest. Pipeline tiền xử lý tiếng Việt & NER.", "Slide 10–11", c_green),
        ("THÀNH VIÊN 4", "Kỹ Sư Phần Mềm & Web Demo", "Demo Form 1 (Import & Mapping) và Form 2 (Dashboard phân loại, Quick Filter, Confidence Slider).", "Slide 12–13", RGBColor(147, 51, 234)),
        ("THÀNH VIÊN 5", "Chuyên Viên Ngoại Lệ & HITL", "Phân tích ngoại lệ Form 3: Case Study SKU PROD-99823 và cơ chế Active Learning tự động cập nhật.", "Slide 14–15", c_orange),
        ("THÀNH VIÊN 6", "Chuyên Viên KPIs & Quản Trị", "Hiệu năng CLO4 (F1 97.1%, giảm 88.5% thủ công), quy trình 5 bước Master Data (CLO5) và hướng phát triển.", "Slide 16–18", c_blue)
    ]
    coords = [(0.8, 1.45), (4.8, 1.45), (8.8, 1.45), (0.8, 4.2), (4.8, 4.2), (8.8, 4.2)]
    for i, (m_id, role, desc, s_range, col) in enumerate(members):
        x, y = coords[i]
        card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.7), Inches(2.55))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)

        tb = s2.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.15), Inches(3.4), Inches(2.2))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"{m_id}  •  {s_range}"
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = col

        p = tf.add_paragraph()
        p.text = role
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = c_navy

        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # --- SLIDE 3: TV1 BỐI CẢNH & THÁCH THỨC ---
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Bối Cảnh Chuỗi Logistics & Thách Thức Dữ Liệu Rác", "CHƯƠNG 3: GS1 TRONG LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 3 / 20")
    c3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c3.fill.solid()
    c3.fill.fore_color.rgb = c_card_bg
    c3.line.color.rgb = c_card_border
    tb = s3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Thách Thức Dữ Liệu Đa Nguồn"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy
    items3 = [
        "Đa kênh phân phối (Omnichannel): Dữ liệu lưu chuyển qua ERP (SAP/Oracle), WMS (Kho), TMS (Vận tải) và TMĐT.",
        "Nhập liệu thủ công phân mảnh: Hơn 60% dữ liệu ban đầu do nhân viên gõ tay dẫn đến lỗi chính tả và thiếu thuộc tính.",
        "Đứt gãy liên thông: Mã nội bộ giữa các kho không đồng nhất khiến hàng hóa bị kẹt tại các hub trung chuyển."
    ]
    for it in items3:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark

    c3r = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.3))
    c3r.fill.solid()
    c3r.fill.fore_color.rgb = RGBColor(254, 242, 242)
    c3r.line.color.rgb = RGBColor(254, 202, 202)
    tb = s3.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Hệ Quả Đến Năng Lực Truy Xuất Nguồn Gốc (Traceability)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_red
    p = tf.add_paragraph()
    p.text = "Khi xảy ra sự cố thu hồi sản phẩm khẩn cấp (Recall):"
    p.font.size = Pt(11)
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "• Dữ liệu sai mã: Mất 3 - 7 NGÀY để rà soát toàn bộ các kho."
    p.font.size = Pt(11)
    p.font.color.rgb = c_red
    p = tf.add_paragraph()
    p.text = "• Dữ liệu chuẩn GS1: Chỉ mất DƯỚI 15 PHÚT để định vị chính xác lô hàng lỗi!"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_green

    # --- SLIDE 4: TV1 KHẢO SÁT 50.000 SKU ---
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Phân Bố Lỗi Dữ Liệu Thường Gặp (Khảo Sát 50.000 SKU)", "CHƯƠNG 3: GS1 TRONG LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 4 / 20")
    stats4 = [
        ("34.1%", "Trùng Lặp Bản Ghi Ngầm (Duplicate)", "Cùng một mặt hàng nhưng mỗi chi nhánh đặt tên và mã khác nhau.", c_red),
        ("28.4%", "Sai Số Kiểm Tra Mã Vạch (GTIN Checksum)", "Mã vạch gõ sai số cuối (Check Digit), máy quét barcode báo lỗi tại kho.", c_orange),
        ("22.8%", "Thiếu Thuộc Tính Bắt Buộc (Brand, Net Content)", "Thiếu thể tích, trọng lượng khiến xe tải sắp xếp sai tải trọng.", RGBColor(234, 179, 8)),
        ("14.7%", "Sai Lệch Địa Điểm Kho Bãi (GLN / Location)", "Mã GLN điểm nhận hàng không trùng khớp với hệ thống điều vận TMS.", c_blue)
    ]
    for i, (val, title, sub, col) in enumerate(stats4):
        x = 0.8 + (i % 2) * 5.9
        y = 1.45 + (i // 2) * 2.7
        card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(5.6), Inches(2.4))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s4.shapes.add_textbox(Inches(x + 0.2), Inches(y + 0.2), Inches(5.2), Inches(2.0))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = val
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = sub
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # --- SLIDE 5: TV1 HÀNH TRÌNH 5 MẮT XÍCH ---
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Hành Trình Hàng Hóa & Các Điểm Đứt Gãy Dữ Liệu", "BỔ SUNG  |  CHƯƠNG 3: GS1 LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 5 / 20")
    nodes5 = [
        ("1. Nhà Máy / NCC", "GTIN • GLN", "Thiếu thuộc tính bắt buộc (Brand, Net Content)"),
        ("2. Kho Tổng WMS", "SSCC • GLN", "Sai check digit GTIN, máy quét báo lỗi"),
        ("3. Vận Tải TMS", "SSCC Pallet", "GLN điểm nhận không khớp hệ thống TMS"),
        ("4. Cửa Khẩu / Hub", "GLN • SSCC", "Mã sai nhóm hàng (GPC), khai báo sai"),
        ("5. Cửa Hàng / TMĐT", "GTIN • GPC", "Trùng lặp bản ghi, mỗi kênh một mã")
    ]
    for i, (name, code, risk) in enumerate(nodes5):
        x = 0.8 + i * 2.38
        card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(2.25), Inches(4.3))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_card_border
        tb = s5.shapes.add_textbox(Inches(x + 0.1), Inches(1.6), Inches(2.05), Inches(4.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = code
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_blue
        p = tf.add_paragraph()
        p.text = f"\nĐiểm rủi ro:\n{risk}"
        p.font.size = Pt(9)
        p.font.color.rgb = c_red

    # Bottom banner
    c_b5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.85))
    c_b5.fill.solid()
    c_b5.fill.fore_color.rgb = RGBColor(236, 253, 245)
    c_b5.line.color.rgb = c_green
    tb = s5.shapes.add_textbox(Inches(1.0), Inches(6.05), Inches(11.3), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = "Giải pháp: Đặt tường lửa chất lượng dữ liệu (AI + Rule Engine) ngay từ cổng nhập đầu tiên, để dữ liệu bẩn không lan theo hàng hóa qua cả 5 mắt xích."
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(6, 95, 70)

    # Save presentation
    output_path = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\GS1_AI_Logistics_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved to: {output_path}")

if __name__ == '__main__':
    create_deck()
