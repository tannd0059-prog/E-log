# -*- coding: utf-8 -*-
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_complete_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    c_navy = RGBColor(0, 44, 108)        # #002C6C
    c_dark = RGBColor(10, 37, 64)        # #0A2540
    c_blue = RGBColor(2, 132, 199)       # #0284C7
    c_sky = RGBColor(224, 242, 254)      # #E0F2FE
    c_orange = RGBColor(249, 115, 22)    # #F97316
    c_amber = RGBColor(245, 158, 11)     # #F59E0B
    c_green = RGBColor(16, 185, 129)     # #10B981
    c_emerald = RGBColor(5, 150, 105)    # #059669
    c_red = RGBColor(239, 68, 68)        # #EF4444
    c_purple = RGBColor(147, 51, 234)    # #9333EA
    c_text_dark = RGBColor(15, 23, 42)   # #0F172A
    c_text_muted = RGBColor(100, 116, 139) # #64748B
    c_white = RGBColor(255, 255, 255)
    c_card_bg = RGBColor(248, 250, 252)  # #F8FAFC
    c_card_border = RGBColor(226, 232, 240) # #E2E8F0

    def add_header(slide, title_text, category_text, presenter_tag=None, slide_num=""):
        # Top banner
        header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = c_navy
        header_box.line.color.rgb = c_navy

        # Category
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.12), Inches(8), Inches(0.28))
        p_cat = cat_box.text_frame.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = c_orange

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.38), Inches(8.5), Inches(0.65))
        p_title = title_box.text_frame.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(19)
        p_title.font.bold = True
        p_title.font.color.rgb = c_white

        # Presenter Badge
        if presenter_tag:
            badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.5), Inches(0.28), Inches(3.0), Inches(0.55))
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

        # Orange stripe
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.15), Inches(13.333), Inches(0.06))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = c_orange
        stripe.line.fill.background()

        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.7), Inches(0.35))
        p_f = footer_box.text_frame.paragraphs[0]
        p_f.text = f"GS1 AI Logistics Navigator  |  Chương 3: GS1 trong Logistics & Mua sắm điện tử  |  CLO2, CLO3, CLO4, CLO5  |  {slide_num}"
        p_f.font.size = Pt(9)
        p_f.font.color.rgb = c_text_muted

    # ==================== SLIDE 1: COVER ====================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_navy
    bg1.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(0.9), Inches(11.3), Inches(0.4))
    p = tb.text_frame.paragraphs[0]
    p.text = "BÁO CÁO NGHIÊN CỨU & BẢO VỆ ĐỒ ÁN LOGISTICS 4.0  •  NHÓM 6 THÀNH VIÊN"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_orange

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(1.45), Inches(11.3), Inches(1.8))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.text = "AI KIỂM TRA CHẤT LƯỢNG & ĐỐI SOÁT\nDỮ LIỆU GS1 TRONG CHUỖI LOGISTICS"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = c_white

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(3.45), Inches(11.3), Inches(1.1))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.text = "Giải pháp lai Rule-based (Modulo 10 Checksum) & Machine Learning (PhoBERT + MLP & Random Forest)\ntối ưu hóa phân loại GPC Brick, lọc trùng sự kiện EPCIS, làm sạch Master Data và truy xuất nguồn gốc end-to-end"
    p.font.size = Pt(13)
    p.font.color.rgb = c_sky

    # Badges
    clo_tags = [
        ("Chương 3: GS1 Logistics", c_orange),
        ("CLO2: GS1 Core Standards", c_blue),
        ("CLO3: AI & NLP Models", c_green),
        ("CLO4: Metrics & KPIs", c_purple),
        ("CLO5: Master Data MDG", c_amber)
    ]
    x = 1.0
    for txt, col in clo_tags:
        b = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(4.75), Inches(2.2), Inches(0.42))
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

    tb = s1.shapes.add_textbox(Inches(1.0), Inches(5.8), Inches(11.3), Inches(0.9))
    p = tb.text_frame.paragraphs[0]
    p.text = "Nhóm thực hiện: 6 Thành viên phụ trách 6 mắt xích chuyên môn hoàn chỉnh:"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_white
    p2 = tb.text_frame.add_paragraph()
    p2.text = "TV1: Đặt vấn đề & Bối cảnh | TV2: Chuẩn GS1 & Modulo 10 | TV3: Kiến trúc AI Kép & EPCIS | TV4: Hệ thống Web Demo | TV5: Ngoại lệ & Active Learning | TV6: KPIs & Quản trị MDG"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = RGBColor(148, 163, 184)

    # ==================== SLIDE 2: PHÂN CÔNG 6 THÀNH VIÊN ====================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Phân Công Nhiệm Vụ 6 Thành Viên Thuyết Trình", "TỔNG QUAN PHÂN CÔNG BÁO CÁO", None, "Slide 2 / 22")
    members = [
        ("THÀNH VIÊN 1", "Trưởng Nhóm / Đặt Vấn Đề", "Bối cảnh chuỗi cung ứng số, thách thức dữ liệu bẩn và bài toán thất thoát truy xuất (Chương 3, CLO2).", "Slide 3–5", c_orange),
        ("THÀNH VIÊN 2", "Chuyên Viên Chuẩn GS1", "Vai trò GS1, bộ chuẩn GTIN, SGTIN, SSCC, GLN, GRAI, GPC Brick. Modulo 10 Checksum, mã 1D/2D/RFID.", "Slide 6–9", c_blue),
        ("THÀNH VIÊN 3", "Kỹ Sư AI & Machine Learning", "Kiến trúc mô hình lai: Rule-based + PhoBERT & MLP/Random Forest. Chuẩn sự kiện EPCIS 2.0 & Lọc trùng.", "Slide 10–12", c_green),
        ("THÀNH VIÊN 4", "Kỹ Sư Phần Mềm & Web Demo", "Demo Form 1 (Import & Mapping) và Form 2 (Dashboard phân loại, Quick Filter, Confidence Slider).", "Slide 13–14", c_purple),
        ("THÀNH VIÊN 5", "Chuyên Viên Ngoại Lệ & HITL", "Phân tích ngoại lệ Form 3: Case Study SKU PROD-99823 và cơ chế Active Learning tự động cập nhật.", "Slide 15–16", c_orange),
        ("THÀNH VIÊN 6", "Chuyên Viên KPIs & Quản Trị", "Hiệu năng CLO4 (Accuracy 96.8%, F1 97.1%, Precision 98.2%), 5 bước Master Data MDG (CLO5) và thảo luận.", "Slide 17–22", c_blue)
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

    # ==================== SLIDE 3: BỐI CẢNH & THÁCH THỨC ====================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Bối Cảnh Chuỗi Logistics & Thách Thức Dữ Liệu Rác", "CHƯƠNG 3: GS1 TRONG LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 3 / 22")
    c3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c3.fill.solid()
    c3.fill.fore_color.rgb = c_card_bg
    c3.line.color.rgb = c_card_border
    tb = s3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Thách Thức Dữ Liệu Đa Nguồn (Omnichannel)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy
    items3 = [
        "Đa kênh phân phối: Dữ liệu hàng hóa lưu chuyển đồng thời qua ERP (SAP/Oracle), WMS (Kho), TMS (Vận tải) và sàn TMĐT.",
        "Nhập liệu thủ công phân mảnh: Hơn 60% dữ liệu danh mục ban đầu do nhân viên kho và nhà cung cấp gõ tay, dẫn đến lỗi chính tả và thiếu thuộc tính.",
        "Đứt gãy liên thông: Mã nội bộ giữa các chi nhánh không đồng nhất khiến hàng hóa bị kẹt tại các hub trung chuyển."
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
    p.text = "• Dữ liệu sai mã / chưa chuẩn hóa: Mất 3 - 7 NGÀY để rà soát thủ công qua từng kho bãi, chi phí thiệt hại hàng trăm triệu đồng."
    p.font.size = Pt(11)
    p.font.color.rgb = c_red
    p = tf.add_paragraph()
    p.text = "• Dữ liệu chuẩn GS1: Chỉ mất DƯỚI 15 PHÚT để định vị chính xác vị trí lô hàng lỗi nhờ hệ thống mã chuẩn liên thông!"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = c_green

    # ==================== SLIDE 4: PHÂN BỐ LỖI (50.000 SKU) ====================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Phân Bố Lỗi Dữ Liệu Thường Gặp (Khảo Sát 50.000 SKU)", "CHƯƠNG 3: GS1 TRONG LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 4 / 22")
    stats4 = [
        ("34.1%", "Trùng Lặp Bản Ghi Ngầm (Duplicate)", "Cùng một mặt hàng nhưng mỗi chi nhánh đặt tên và mã khác nhau.", c_red),
        ("28.4%", "Sai Số Kiểm Tra Mã Vạch (GTIN Checksum)", "Mã vạch gõ sai số cuối (Check Digit), máy quét barcode báo lỗi tại kho.", c_orange),
        ("22.8%", "Thiếu Thuộc Tính Bắt Buộc (Brand, Net Content)", "Thiếu thể tích, trọng lượng khiến xe tải sắp xếp sai tải trọng.", c_amber),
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

    # ==================== SLIDE 5: HÀNH TRÌNH 5 MẮT XÍCH ====================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Hành Trình Hàng Hóa & Các Điểm Đứt Gãy Dữ Liệu", "BỔ SUNG  |  CHƯƠNG 3: GS1 LOGISTICS  |  CLO2", "THÀNH VIÊN 1 TRÌNH BÀY", "Slide 5 / 22")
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
    p.text = "Giải pháp cốt lõi: Đặt tường lửa chất lượng dữ liệu (AI Hybrid + Rule Engine) ngay từ cổng nhập đầu tiên, để dữ liệu bẩn không thể lan theo hàng hóa qua cả 5 mắt xích chuỗi cung ứng!"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(6, 95, 70)

    # ==================== SLIDE 6: GS1 LÀ GÌ? ====================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "GS1 Là Gì? Khung Định Danh – Thu Thập – Chia Sẻ", "BỔ SUNG  |  CHUẨN HÓA DỮ LIỆU QUỐC TẾ  |  CLO2", "THÀNH VIÊN 2 TRÌNH BÀY", "Slide 6 / 22")
    tb = s6.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = "GS1 là tổ chức phi lợi nhuận toàn cầu xây dựng ngôn ngữ chung cho chuỗi cung ứng (>110 quốc gia, Việt Nam tiền tố 893). GS1 KHÔNG phải một loại thẻ RFID mà là hệ thống tiêu chuẩn dữ liệu toàn diện."
    p.font.size = Pt(11)
    p.font.color.rgb = c_text_dark

    pillars = [
        ("1. IDENTIFY (Định danh)", "Gán mã duy nhất, không trùng lặp toàn cầu:\n• GTIN: Sản phẩm thương mại\n• SGTIN: Từng chiếc hàng độc bản\n• SSCC: Pallet, kiện vận chuyển\n• GLN: Địa điểm nhà máy, kho\n• GRAI / GIAI: Tài sản luân chuyển", c_blue),
        ("2. CAPTURE (Thu thập)", "Đọc dữ liệu tự động tại kho, POS, cửa khẩu:\n• Mã vạch 1D: EAN-13, GS1-128\n• Mã 2D: GS1 DataMatrix, GS1 QR\n• GS1 Digital Link (Web URI)\n• Thẻ RFID UHF EPC Gen2\n• Đọc hàng loạt không cần nhìn thấy", c_green),
        ("3. SHARE (Chia sẻ)", "Trao đổi dữ liệu đồng nhất giữa các đối tác:\n• GDSN: Đồng bộ danh mục Master Data\n• EDI / EANCOM / GS1 XML: Đơn hàng, ASN\n• EPCIS 2.0 & CBV 2.0: Sự kiện truy xuất 5W1H xuyên suốt chuỗi cung ứng", c_purple)
    ]
    for i, (p_title, p_content, col) in enumerate(pillars):
        x = 0.8 + i * 3.95
        card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(2.2), Inches(3.8), Inches(4.5))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s6.shapes.add_textbox(Inches(x + 0.15), Inches(2.35), Inches(3.5), Inches(4.2))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = p_title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = f"\n{p_content}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 7: HỆ THỐNG MÃ ĐỊNH DANH (BỔ SUNG SGTIN & GRAI TỪ PDF) ====================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Hệ Thống Mã Định Danh GS1 Toàn Diện Trong Logistics", "CHUẨN HÓA DỮ LIỆU QUỐC TẾ  |  CLO2", "THÀNH VIÊN 2 TRÌNH BÀY", "Slide 7 / 22")
    keys = [
        ("GTIN-13 / 14", "Loại Hàng Thương Mại", "Global Trade Item Number. Định danh chuẩn hóa cho dòng sản phẩm bán lẻ và thùng carton.", c_blue),
        ("SGTIN (GTIN + Serial)", "Từng Chiếc Độc Bản", "Serialized GTIN. Định danh từng đơn vị vật lý cụ thể trong truy xuất nguồn gốc và chống hàng giả.", c_emerald),
        ("SSCC (18 số)", "Đơn Vị Logistics / Pallet", "Serial Shipping Container Code. Định danh duy nhất từng kiện pallet/thùng đóng gói vận tải.", c_orange),
        ("GLN (13 số)", "Địa Điểm / Cơ Sở", "Global Location Number. Định danh nhà máy, kho tổng, cửa khẩu, hub giao hàng và cổng quét.", c_purple),
        ("GRAI / GIAI", "Tài Sản Luân Chuyển & Kho", "GRAI: Quản lý thùng tote, pallet quay vòng. GIAI: Quản lý tài sản xe nâng, thiết bị đầu đọc.", c_amber),
        ("GPC Brick", "Phân Loại Sản Phẩm Toàn Cầu", "Global Product Classification: Segment > Family > Class > Brick (4 cấp chuẩn quốc tế).", c_navy)
    ]
    for i, (m_id, role, desc, col) in enumerate(keys):
        x = 0.8 + (i % 3) * 3.95
        y = 1.45 + (i // 3) * 2.7
        card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.8), Inches(2.45))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s7.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.15), Inches(3.5), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = m_id
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = role
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # ==================== SLIDE 8: MODULO 10 CHECKSUM ====================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Cơ Chế Kiểm Tra Check-Digit GTIN (Modulo 10)", "CHUẨN HÓA DỮ LIỆU QUỐC TẾ  |  CLO2", "THÀNH VIÊN 2 TRÌNH BÀY", "Slide 8 / 22")
    # Left Box: Formula
    c8 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c8.fill.solid()
    c8.fill.fore_color.rgb = c_card_bg
    c8.line.color.rgb = c_card_border
    tb = s8.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Thuật Toán Modulo 10 Chuẩn GS1"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy
    steps8 = [
        "Bước 1: Đánh số vị trí từ phải qua trái (không tính số kiểm tra cuối cùng). Vị trí lẻ nhân trọng số 3, vị trí chẵn nhân trọng số 1.",
        "Bước 2: Tính tổng S = (Tổng các vị trí lẻ × 3) + (Tổng các vị trí chẵn × 1).",
        "Bước 3: Số kiểm tra Check Digit = (10 − (S mod 10)) mod 10.",
        "Ứng dụng AI / Rule Engine: Tính toán trong 0.01ms / SKU. Số cuối không khớp sẽ bị gắn cờ đỏ lập tức (100% Precision đối với lỗi cú pháp)."
    ]
    for it in steps8:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark

    # Right Box: Worked Example
    c8r = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.3))
    c8r.fill.solid()
    c8r.fill.fore_color.rgb = RGBColor(239, 246, 255)
    c8r.line.color.rgb = c_blue
    tb = s8.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Ví Dụ Kiểm Thử Thực Tế: GTIN-13 Việt Nam"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_blue
    p = tf.add_paragraph()
    p.text = "Mã SKU: 893 - 50001 - 0234 - [?]"
    p.font.size = Pt(12)
    p.font.bold = True
    p = tf.add_paragraph()
    p.text = "• Tiền tố quốc gia: 893 (Việt Nam)\n• Mã doanh nghiệp: 50001\n• Mã sản phẩm: 0234"
    p.font.size = Pt(10.5)
    p = tf.add_paragraph()
    p.text = "Bảng Nhân Trọng Số:\nS = (8×1)+(9×3)+(3×1)+(5×3)+(0×1)+(0×3)+(0×1)+(1×3)+(0×1)+(2×3)+(3×1)+(4×3)\nS = 8 + 27 + 3 + 15 + 0 + 0 + 0 + 3 + 0 + 6 + 3 + 12 = 77"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = c_navy
    p = tf.add_paragraph()
    p.text = "• 77 mod 10 = 7\n• Check Digit = (10 − 7) mod 10 = 3\n\n=> Mã GTIN hợp lệ: 8935000102343\n=> Nếu nhân viên kho gõ nhầm 8935000102349: Hệ thống báo lỗi đỏ lập tức!"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = c_green

    # ==================== SLIDE 9: MÃ MANG DỮ LIỆU & APPLICATION IDENTIFIERS ====================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Mã Mang Dữ Liệu & Application Identifier (AI)", "BỔ SUNG  |  CHUẨN HÓA DỮ LIỆU QUỐC TẾ  |  CLO2", "THÀNH VIÊN 2 TRÌNH BÀY", "Slide 9 / 22")
    carriers = [
        ("EAN-13 (1D)", "Mã vạch bán lẻ truyền thống, quét tại quầy POS thu ngân."),
        ("GS1-128 (1D)", "Nhãn logistics cho thùng & pallet: mang SSCC, số lô, hạn dùng."),
        ("GS1 DataMatrix (2D)", "Mã 2D nhỏ gọn cho dược phẩm & linh kiện, mang serial/lô."),
        ("GS1 QR & Digital Link", "Mã 2D kết nối Web URI, quét bằng smartphone & đầu đọc kho."),
        ("UHF RFID (EPC Gen2)", "Thẻ sóng vô tuyến đọc hàng loạt 500-1000 kiện/giây không cần nhìn.")
    ]
    for i, (c_name, c_desc) in enumerate(carriers):
        x = 0.8 + i * 2.38
        card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(2.25), Inches(3.2))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_card_border
        tb = s9.shapes.add_textbox(Inches(x + 0.1), Inches(1.6), Inches(2.05), Inches(2.9))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = c_name
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = f"\n{c_desc}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # AI Banner
    c9_b = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.85), Inches(11.7), Inches(2.0))
    c9_b.fill.solid()
    c9_b.fill.fore_color.rgb = RGBColor(245, 243, 255)
    c9_b.line.color.rgb = c_purple
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(4.95), Inches(11.3), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "GS1 Application Identifiers (AI) & Lộ Trình Sunrise 2027:"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = c_purple
    p = tf.add_paragraph()
    p.text = "• Tiền tố AI chuẩn hóa ý nghĩa dữ liệu: (01) GTIN | (00) SSCC | (10) Số lô | (17) Hạn sử dụng | (21) Số sê-ri SGTIN | (414) Mã GLN địa điểm.\n• Chuẩn Sunrise 2027: Ngành bán lẻ và logistics toàn cầu chuyển dần sang mã 2D (GS1 Digital Link) mang nhiều thông tin hơn, đòi hỏi Master Data sạch hơn bao giờ hết!"
    p.font.size = Pt(10.5)
    p.font.color.rgb = c_text_dark

    # ==================== SLIDE 10: KIẾN TRÚC AI KÉP & MLP ====================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Kiến Trúc Mô Hình AI Kép: Rule-Based & NLP/MLP/RF", "CÔNG NGHỆ XỬ LÝ DỮ LIỆU  |  CLO3", "THÀNH VIÊN 3 TRÌNH BÀY", "Slide 10 / 22")
    stages = [
        ("GIAI ĐOẠN 1: TIỀN XỬ LÝ", "NLP Pipeline Ngôn Ngữ Việt:\n• Đọc tệp Excel, CSV, JSON hoặc API ERP/WMS.\n• Tokenize tiếng Việt với Underthesea / PyVi.\n• Chuẩn hóa đơn vị đo (kg, ml, l, lon, chai).\n• Trích xuất thực thể (NER: Brand, Volume, Pack).", c_blue),
        ("GIAI ĐOẠN 2: RULE ENGINE", "Deterministic Verification:\n• Kiểm tra Modulo 10 Checksum GTIN-13/14.\n• Kiểm tra độ dài & tiền tố SSCC (18 số).\n• Đối soát mã địa điểm GLN kho bãi.\n• Độ chính xác tuyệt đối 100% Precision với lỗi cú pháp trong 0.01ms.", c_green),
        ("GIAI ĐOẠN 3: MLP & RANDOM FOREST", "Deep Semantic Classification:\n• Trích xuất vector ngữ nghĩa PhoBERT (768 chiều).\n• Mạng Nơ-ron MLP & Random Forest phân loại vào 4,500 mã GPC Brick.\n• Tính Confidence Score (0-100%).\n• Tự động duyệt ≥85%, chuyển HITL nếu <85%.", c_purple)
    ]
    for i, (st_title, st_desc, col) in enumerate(stages):
        x = 0.8 + i * 3.95
        card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(3.8), Inches(4.3))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s10.shapes.add_textbox(Inches(x + 0.15), Inches(1.6), Inches(3.5), Inches(4.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = st_title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = f"\n{st_desc}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark

    # Bottom Callout
    c10_b = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.95), Inches(11.7), Inches(0.9))
    c10_b.fill.solid()
    c10_b.fill.fore_color.rgb = RGBColor(255, 247, 237)
    c10_b.line.color.rgb = c_orange
    tb = s10.shapes.add_textbox(Inches(1.0), Inches(6.05), Inches(11.3), Inches(0.75))
    p = tb.text_frame.paragraphs[0]
    p.text = "Ưu điểm của mô hình lai (Hybrid AI): Khắc phục việc Rule-based không hiểu từ đồng nghĩa tiếng Việt và Machine Learning dễ 'ảo giác' đối với các con số mã vạch. Tốc độ cực nhanh: 12ms / SKU."
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(154, 52, 18)

    # ==================== SLIDE 11: SO SÁNH & LUỒNG QUYẾT ĐỊNH 85% ====================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Vì Sao Cần Mô Hình Lai? So Sánh & Ngưỡng An Toàn 85%", "BỔ SUNG  |  CÔNG NGHỆ XỬ LÝ DỮ LIỆU  |  CLO3", "THÀNH VIÊN 3 TRÌNH BÀY", "Slide 11 / 22")
    # Left Comparison
    c11 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(6.5), Inches(5.3))
    c11.fill.solid()
    c11.fill.fore_color.rgb = c_card_bg
    c11.line.color.rgb = c_card_border
    tb = s11.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(6.1), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "So Sánh 3 Phương Pháp Xử Lý Dữ Liệu"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    rows11 = [
        ("Lỗi Checksum GTIN", "Rule: 100% | ML: Dễ ảo giác số | Hybrid: 100% Precision"),
        ("Hiểu ngữ nghĩa VN", "Rule: Không hiểu | ML: Hiểu tốt | Hybrid: Hiểu sâu (PhoBERT)"),
        ("Rủi ro ảo giác mã", "Rule: Không | ML: Dễ xảy ra | Hybrid: Bị chặn bởi Rule Engine"),
        ("Tốc độ xử lý / SKU", "Rule: 0.01ms | ML: 150ms | Hybrid: 12ms / SKU"),
        ("Xử lý ngoại lệ khó", "Rule: Bỏ cuộc | ML: Đoán mò | Hybrid: HITL + Active Learning")
    ]
    for k, v in rows11:
        p = tf.add_paragraph()
        p.text = f"• {k}:\n  -> {v}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark

    # Right Flowchart
    c11r = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.45), Inches(4.9), Inches(5.3))
    c11r.fill.solid()
    c11r.fill.fore_color.rgb = RGBColor(240, 253, 250)
    c11r.line.color.rgb = c_emerald
    tb = s11.shapes.add_textbox(Inches(7.8), Inches(1.6), Inches(4.5), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Luồng Quyết Định Ngưỡng An Toàn 85%"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_emerald
    flow_steps = [
        "1. Dữ liệu SKU đầu vào (Excel / CSV / API)",
        "2. Deterministic Rule Engine kiểm tra Modulo 10 Checksum:\n   - Sai Checksum => Gắn cờ ĐỎ (Lỗi định dạng)",
        "3. NLP PhoBERT + MLP/RF tính Confidence Score:\n   - Điểm tin cậy ≥ 85%: TỰ ĐỘNG DUYỆT (88.5% bản ghi)\n   - Điểm tin cậy < 85%: CHUYỂN HÀNG ĐỢI HITL (< 1.5% bản ghi)",
        "Ngưỡng 85% là điểm cân bằng hoàn hảo giữa tự động hóa cao và an toàn dữ liệu chuỗi cung ứng!"
    ]
    for fs in flow_steps:
        p = tf.add_paragraph()
        p.text = f"• {fs}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 12: CHUẨN EPCIS 2.0 & LỌC TRÙNG SỰ KIỆN (BỔ SUNG TỪ PDF) ====================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Chuẩn Sự Kiện EPCIS 2.0 & Cơ Chế Lọc Trùng Quét", "BỔ SUNG  |  TRUY XUẤT NGUỒN GỐC  |  CLO2 - CLO3", "THÀNH VIÊN 3 TRÌNH BÀY", "Slide 12 / 22")
    # Left: 5W1H
    c12 = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c12.fill.solid()
    c12.fill.fore_color.rgb = c_card_bg
    c12.line.color.rgb = c_blue
    tb = s12.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Mô Hình Sự Kiện Truy Xuất 5W1H (EPCIS 2.0)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    items12 = [
        ("WHAT (Cái gì?)", "Mã đối tượng: SGTIN (từng chiếc) hoặc SSCC (kiện pallet)."),
        ("WHEN (Khi nào?)", "Dấu thời gian chính xác (Event Timestamp ISO 8601)."),
        ("WHERE (Ở đâu?)", "Mã vị trí toàn cầu GLN (Nhà máy, kho, cửa xuất Gate_01)."),
        ("WHY (Tại sao?)", "Bước nghiệp vụ chuẩn CBV (shipping, receiving, packing)."),
        ("HOW (Như thế nào?)", "Trạng thái hoặc dữ liệu cảm biến (Sensor: nhiệt độ, độ ẩm)."),
        ("Định dạng", "Hỗ trợ đầy đủ JSON/JSON-LD và GS1 XML.")
    ]
    for w_title, w_desc in items12:
        p = tf.add_paragraph()
        p.text = f"• {w_title}: {w_desc}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark

    # Right: Deduplication Middleware
    c12r = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.3))
    c12r.fill.solid()
    c12r.fill.fore_color.rgb = RGBColor(254, 243, 199)
    c12r.line.color.rgb = c_amber
    tb = s12.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Cơ Chế Lọc Trùng Quét (Event Stream Deduplication)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = RGBColor(146, 64, 14)
    p = tf.add_paragraph()
    p.text = "Nguyên lý cốt lõi từ PDF bài giảng:\n'Dữ liệu thô từ Reader quét nhiều lần ≠ Nhập hàng nhiều lần!'"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = c_red
    p = tf.add_paragraph()
    p.text = "• Tình huống thực tế tại Cổng Kho Gate_01:\n  10:30:11 | EPC-001 | Gate_01\n  10:30:12 | EPC-001 | Gate_01\n  10:30:13 | EPC-001 | Gate_01\n  10:30:14 | EPC-001 | Gate_01\n• Middleware GS1 xử lý:\n  Gộp 4 lượt đọc trong cửa sổ 4 giây thành DUY NHẤT 1 sự kiện quản lý 'Hàng có mặt tại vùng đọc Gate_01'.\n• Tránh lỗi nhân bản tồn kho ảo trong hệ thống WMS/ERP!"
    p.font.size = Pt(9.5)
    p.font.color.rgb = c_text_dark

    # ==================== SLIDE 13: WEB DEMO FORM 1 ====================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Phân Hệ 1: Tải Lên & Ánh Xạ Cột (Import & Mapping)", "TRỰC QUAN HÓA ỨNG DỤNG THỰC TẾ", "THÀNH VIÊN 4 TRÌNH BÀY", "Slide 13 / 22")
    c13 = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c13.fill.solid()
    c13.fill.fore_color.rgb = c_card_bg
    c13.line.color.rgb = c_card_border
    tb = s13.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Nguồn Dữ Liệu & Chuẩn Mục Tiêu"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    steps13 = [
        "Kéo thả tập tin đa định dạng: Hỗ trợ tệp .xlsx, .csv hoặc kết nối API trực tiếp từ SAP S/4HANA, Manhattan WMS.",
        "Bộ tệp thử nghiệm độc lập: Hỗ trợ nạp nhanh 5,000 SKU kho WMS và 8,000 SKU TMĐT đa kênh.",
        "Lựa chọn chuẩn mục tiêu: Mặc định GPC Brick, GTIN-13/14, GLN địa điểm, hoặc SSCC pallet vận chuyển.",
        "Tốc độ xử lý: Hoàn tất đánh giá 1,248 SKU trong 1.4 giây."
    ]
    for it in steps13:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark

    c13r = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.3))
    c13r.fill.solid()
    c13r.fill.fore_color.rgb = RGBColor(239, 246, 255)
    c13r.line.color.rgb = c_blue
    tb = s13.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Semantic Column Mapping (AI Tự Nhận Diện)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_blue
    p = tf.add_paragraph()
    p.text = "AI tự động phân tích tên tiêu đề cột để ánh xạ ngữ nghĩa:"
    p.font.size = Pt(11)
    p.font.bold = True
    maps = [
        ("Cột 1: Tên/Mô tả hàng hóa thô", "ten_san_pham_tho / ten_sp -> Target phân tích NLP"),
        ("Cột 2: Mã sản phẩm nội bộ", "ma_noi_bo / sku_code -> Định danh SKU kho"),
        ("Cột 3: Mã vạch GTIN-13/14", "ma_vach_gtin -> Target kiểm tra Modulo 10 Checksum"),
        ("Cột 4: Danh mục cũ (Legacy)", "danh_muc_cu -> Đối soát chuyển đổi sang GPC Brick")
    ]
    for c_n, c_d in maps:
        p = tf.add_paragraph()
        p.text = f"• {c_n}:\n  -> {c_d}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 14: WEB DEMO FORM 2 ====================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Phân Hệ 2: Bảng Đối Soát Realtime (Main Dashboard)", "TRỰC QUAN HÓA ỨNG DỤNG THỰC TẾ", "THÀNH VIÊN 4 TRÌNH BÀY", "Slide 14 / 22")
    f2_cards = [
        ("Quick Filter 1-Click", "Lọc ngay lập tức theo 4 trạng thái:\n• Tất Cả (1,248 SKU)\n• Khớp Chuẩn (1,104 SKU - Xanh)\n• Cảnh Báo (112 SKU - Vàng)\n• Lỗi Định Dạng (32 SKU - Đỏ)", c_blue),
        ("Slider Độ Tin Cậy (Confidence)", "Thanh trượt từ 0% đến 100%:\n• Vạch mốc an toàn 85% rõ ràng\n• Lọc các bản ghi nghi ngờ để chuyên viên kiểm toán thủ công\n• Phân loại màu badge trực quan", c_orange),
        ("Main Data Grid & Phân Trang", "Hiển thị chi tiết từng SKU:\n• Mã SKU, SGTIN, Mô tả gốc\n• GPC đề xuất, Tags thuộc tính (Brand, KL, Quy cách)\n• Chuyển trang mượt mà (10/20/50/100 dòng)", c_green)
    ]
    for i, (f_title, f_desc, col) in enumerate(f2_cards):
        x = 0.8 + i * 3.95
        card = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(3.8), Inches(5.3))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s14.shapes.add_textbox(Inches(x + 0.15), Inches(1.6), Inches(3.5), Inches(5.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = f"\n{f_desc}"
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 15: CASE STUDY PROD-99823 ====================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Case Study SKU PROD-99823: Dự Đoán Sai & Cách Sửa", "HUMAN-IN-THE-LOOP  |  CLO3 - CLO4", "THÀNH VIÊN 5 TRÌNH BÀY", "Slide 15 / 22")
    c15 = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(11.7), Inches(5.3))
    c15.fill.solid()
    c15.fill.fore_color.rgb = c_card_bg
    c15.line.color.rgb = c_card_border
    tb = s15.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Phân Tích Chi Tiết Sự Cố Sai Nhóm Hàng Ngữ Nghĩa (Form 3)"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = c_navy
    cases = [
        "1. Dữ liệu thô: Tên sản phẩm 'Nước rửa chén LIX hương chanh 1.5kg chai vàng'.",
        "2. AI dự đoán ban đầu: GPC 10000350 - Nước giải khát (Confidence: 42% < 85%).",
        "3. Nguyên nhân sai lệch: Mô hình NLP tách nhầm token 'Nước' đứng đầu thành nhóm đồ uống giải khát thay vì ngữ cảnh chất tẩy rửa gia dụng.",
        "4. Chuyên viên can thiệp: Chọn lại chuẩn GPC 10000421 (Chất tẩy rửa / Nước rửa chén).",
        "5. Trích xuất 4 thuộc tính: Thương hiệu: LIX | Khối lượng: 1.5kg | Mùi: Chanh | Dạng: Chai.",
        "6. Bấm 'Lưu & Phản Hồi Cho AI Model': Bản ghi chuyển sang trạng thái 'Đã can thiệp (Khớp)'."
    ]
    for it in cases:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(11)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 16: ACTIVE LEARNING ====================
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Cơ Chế Active Learning (Học Chủ Động Bổ Sung)", "HUMAN-IN-THE-LOOP  |  ACTIVE LEARNING", "THÀNH VIÊN 5 TRÌNH BÀY", "Slide 16 / 22")
    al_steps = [
        ("1. Chuyên viên sửa lỗi", "Hiệu chỉnh trên Form 3 khi bản ghi bị cảnh báo dưới ngưỡng 85%."),
        ("2. Ghi tập Fine-tuning", "Lưu cặp (Tên gốc, Nhóm GPC đúng) vào tập dữ liệu huấn luyện bổ sung."),
        ("3. Cập nhật trọng số PhoBERT", "Tăng trọng số cho cụm từ 'Nước rửa chén', 'Chất tẩy gia dụng'."),
        ("4. Ngăn chặn tái phạm lỗi", "Các SKU tương tự về sau được tự động duyệt chính xác, F1 tăng lên 97.1%.")
    ]
    for i, (al_title, al_desc) in enumerate(al_steps):
        x = 0.8 + i * 2.95
        card = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(2.8), Inches(4.2))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_green
        card.line.width = Pt(1.5)
        tb = s16.shapes.add_textbox(Inches(x + 0.15), Inches(1.6), Inches(2.5), Inches(3.9))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = al_title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = c_green
        p = tf.add_paragraph()
        p.text = f"\n{al_desc}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark

    # Bottom Stat
    c16_b = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.95))
    c16_b.fill.solid()
    c16_b.fill.fore_color.rgb = RGBColor(236, 253, 245)
    c16_b.line.color.rgb = c_green
    tb = s16.shapes.add_textbox(Inches(1.0), Inches(6.0), Inches(11.3), Inches(0.8))
    p = tb.text_frame.paragraphs[0]
    p.text = "Tối ưu hóa nguồn lực con người: Con người không cần duyệt 1,248 bản ghi mà chỉ cần can thiệp 14 bản ghi ngoại lệ (< 1.5% tổng số), giúp doanh nghiệp tiết kiệm 88.5% thời gian và chi phí!"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = RGBColor(6, 95, 70)

    # ==================== SLIDE 17: BÁO CÁO HIỆU NĂNG KPIS (ĐẦY ĐỦ EXCEL & PDF) ====================
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Báo Cáo Hiệu Năng Hệ Thống (Đầy Đủ KPIs Excel & PDF)", "ĐÁNH GIÁ HIỆU QUẢ  |  CLO4", "THÀNH VIÊN 6 TRÌNH BÀY", "Slide 17 / 22")
    kpis = [
        ("96.8%", "Accuracy (Độ chính xác)", "Excel Hướng 2", c_blue),
        ("97.1%", "F1-Score Tổng Thể", "Mô hình lai PhoBERT + RF", c_purple),
        ("98.2%", "Precision (Độ chuẩn xác)", "Excel Hướng 1", c_emerald),
        ("96.1%", "Recall (Độ bao phủ)", "Excel Hướng 1", c_green),
        ("88.5%", "Giảm Thao Tác Thủ Công", "1,104 / 1,248 tự động duyệt", c_orange),
        ("12 ms", "Tốc Độ Xử Lý / SKU", "Đáp ứng API thời gian thực", c_navy)
    ]
    for i, (val, title, note, col) in enumerate(kpis):
        x = 0.8 + (i % 3) * 3.95
        y = 1.45 + (i // 3) * 2.6
        card = s17.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.8), Inches(2.35))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = col
        card.line.width = Pt(1.5)
        tb = s17.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.15), Inches(3.5), Inches(2.0))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.text = val
        p.font.size = Pt(26)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = note
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # ==================== SLIDE 18: QUY TRÌNH 5 BƯỚC MASTER DATA (MDG) ====================
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "Quy Trình 5 Bước Quản Trị Master Data (MDG)", "QUẢN TRỊ DỮ LIỆU CHỦ  |  CLO5", "THÀNH VIÊN 6 TRÌNH BÀY", "Slide 18 / 22")
    mdg_steps = [
        ("Bước 1: Audit & Profile", "Quét toàn bộ SKU trong ERP/WMS để thống kê tỷ lệ lỗi và trường dữ liệu rỗng."),
        ("Bước 2: Cleanse & Deduplicate", "Sửa lỗi Checksum Modulo 10, tính Cosine Similarity để gộp SKU trùng tên khác mã."),
        ("Bước 3: GPC Brick Mapping", "AI tự động dán nhãn phân loại hàng hóa vào danh mục chuẩn GS1 toàn cầu."),
        ("Bước 4: Enrich Attributes", "Bổ sung tự động thông số bắt buộc: Thương hiệu, Khối lượng tịnh, Dạng đóng gói."),
        ("Bước 5: Continuous Monitor API", "Tường lửa chất lượng tại cổng API: Dữ liệu bẩn không được lưu vào Database.")
    ]
    for i, (m_title, m_desc) in enumerate(mdg_steps):
        x = 0.8 + i * 2.38
        card = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(1.45), Inches(2.25), Inches(4.3))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_blue
        card.line.width = Pt(1.5)
        tb = s18.shapes.add_textbox(Inches(x + 0.1), Inches(1.6), Inches(2.05), Inches(4.0))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = m_title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = f"\n{m_desc}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # Bottom Export
    c18_b = s18.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.85))
    c18_b.fill.solid()
    c18_b.fill.fore_color.rgb = RGBColor(240, 249, 255)
    c18_b.line.color.rgb = c_blue
    tb = s18.shapes.add_textbox(Inches(1.0), Inches(6.05), Inches(11.3), Inches(0.7))
    p = tb.text_frame.paragraphs[0]
    p.text = "Xuất dữ liệu đạt chuẩn quốc tế: Hỗ trợ .xlsx, .json và tệp chuẩn GS1 XML/EDI & JSON-LD EPCIS 2.0, kết nối trực tiếp đối tác hải quan và sàn TMĐT."
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = c_navy

    # ==================== SLIDE 19: THẢO LUẬN CHUYÊN SÂU (BỔ SUNG TỪ TRANG 14 PDF) ====================
    s19 = prs.slides.add_slide(blank_layout)
    add_header(s19, "Thảo Luận Chuyên Sâu & Tình Huống Thực Tiễn GS1", "BỔ SUNG  |  TỔNG KẾT & PHẢN BIỆN  |  CLO2 - CLO5", "THÀNH VIÊN 6 TRÌNH BÀY", "Slide 19 / 22")
    q_cards = [
        ("1. Vì sao GTIN không đủ phân biệt 2 chiếc áo cùng mẫu?", "GTIN chỉ định danh 'loại hàng'. Để phân biệt từng chiếc áo cụ thể trong kho và bảo hành, cần dùng SGTIN (GTIN + Số sê-ri độc bản)."),
        ("2. Pallet đã gắn SSCC, vì sao vẫn cần GTIN/SGTIN?", "SSCC định danh đơn vị logistics (vỏ kiện). Hệ thống vẫn cần GTIN/SGTIN để biết bên trong pallet chứa mặt hàng gì và số lượng bao nhiêu."),
        ("3. Giao thức UHF Gen2 khác chuẩn EPCIS 2.0 ra sao?", "UHF Gen2 là chuẩn tầng vật lý (sóng vô tuyến 860-930MHz giữa thẻ và đầu đọc). EPCIS 2.0 là chuẩn tầng thông tin sự kiện nghiệp vụ 5W1H."),
        ("4. Thẻ đọc 20 lần tại cửa, khi nào tạo sự kiện 'Receiving'?", "Middleware GS1 lọc 20 lần đọc thô thành 1 sự kiện 'Có mặt vùng đọc'. Sự kiện 'Receiving' chỉ kích hoạt khi đối chiếu khớp đơn ASN của WMS."),
        ("5. QR GS1 Digital Link phối hợp thế nào với RFID?", "Mã 2D Digital Link tối ưu cho quầy bán lẻ POS và người tiêu dùng tra cứu bằng điện thoại; RFID tối ưu cho kiểm kê hàng loạt tốc độ cao trong kho.")
    ]
    for i, (q_t, q_a) in enumerate(q_cards):
        y = 1.45 + i * 1.05
        card = s19.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(y), Inches(11.7), Inches(0.95))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_blue
        card.line.width = Pt(1.2)
        tb = s19.shapes.add_textbox(Inches(1.0), Inches(y + 0.08), Inches(11.3), Inches(0.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = q_t
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = f"-> Giải đáp: {q_a}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 20: LƯU Ý TRIỂN KHAI & HƯỚNG PHÁT TRIỂN ====================
    s20 = prs.slides.add_slide(blank_layout)
    add_header(s20, "Lưu Ý Triển Khai Thực Tế & Hướng Phát Triển", "BỔ SUNG  |  ĐÁNH GIÁ & ĐỊNH HƯỚNG  |  CLO4 - CLO5", "THÀNH VIÊN 6 TRÌNH BÀY", "Slide 20 / 22")
    c20 = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(5.6), Inches(5.3))
    c20.fill.solid()
    c20.fill.fore_color.rgb = RGBColor(254, 243, 199)
    c20.line.color.rgb = c_amber
    tb = s20.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "4 Thách Thức Triển Khai Thực Tế (PDF Trang 12)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = RGBColor(146, 64, 14)
    c_items = [
        "Mã & Dữ liệu: Checksum đúng chưa chắc mã đã đăng ký hợp lệ; cần kết nối xác thực qua cơ sở dữ liệu Verified by GS1.",
        "Thiết bị RF: Môi trường kim loại, chất lỏng gây suy hao sóng vô tuyến; cần chọn đúng loại anten và kiểm định công suất theo tần số quốc gia.",
        "Tích hợp hệ thống: Cần middleware lọc bản ghi đọc trùng và khử nhiễu đa đầu đọc trước khi đẩy vào WMS/ERP.",
        "Quản trị an toàn: Phân quyền đọc/ghi thẻ, nhật ký kiểm toán sự kiện và quy trình xử lý ngoại lệ rõ ràng."
    ]
    for it in c_items:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark

    c20r = s20.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.45), Inches(5.7), Inches(5.3))
    c20r.fill.solid()
    c20r.fill.fore_color.rgb = RGBColor(240, 249, 255)
    c20r.line.color.rgb = c_blue
    tb = s20.shapes.add_textbox(Inches(7.0), Inches(1.6), Inches(5.3), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Hướng Phát Triển Đề Xuất"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_navy
    r_items = [
        "Sẵn sàng chuẩn Sunrise 2027: Triển khai mã 2D GS1 Digital Link cho 100% SKU bán lẻ.",
        "Mạng lưới GDSN toàn cầu: Tự động đồng bộ Master Data đa kênh với các nhà bán lẻ và sàn TMĐT quốc tế.",
        "Mở rộng mạng EPCIS 2.0: Theo dõi hành trình sản phẩm theo thời gian thực kết hợp cảm biến IoT (Cold Chain).",
        "Mở rộng đa ngôn ngữ: Huấn luyện thêm mô hình NLP đa ngữ (tiếng Anh, Trung, Nhật) phục vụ doanh nghiệp xuất nhập khẩu."
    ]
    for it in r_items:
        p = tf.add_paragraph()
        p.text = f"• {it}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark

    # ==================== SLIDE 21: KẾT LUẬN & Q&A ====================
    s21 = prs.slides.add_slide(blank_layout)
    bg21 = s21.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg21.fill.solid()
    bg21.fill.fore_color.rgb = c_navy
    bg21.line.fill.background()

    tb = s21.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(1.0))
    p = tb.text_frame.paragraphs[0]
    p.text = "KẾT LUẬN & PHIÊN HỎI ĐÁP (Q&A)"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = c_white

    tb = s21.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(11.3), Inches(3.2))
    tf = tb.text_frame
    tf.word_wrap = True
    conclusions = [
        "1. Chuẩn GS1 + Modulo 10 Checksum: Ngăn chặn triệt để 100% lỗi cú pháp và sai lệch mã vạch.",
        "2. PhoBERT + MLP & Random Forest: Tối ưu hóa phân loại danh mục GPC Brick ngữ nghĩa tiếng Việt với tốc độ 12ms/SKU.",
        "3. Lọc trùng sự kiện & EPCIS 2.0: Đảm bảo dữ liệu truy xuất 5W1H chính xác, giảm thời gian thu hồi sản phẩm từ 3-7 ngày xuống < 15 phút.",
        "4. Human-in-the-Loop & Active Learning: Giảm 88.5% thao tác thủ công, chỉ cần rà soát < 1.5% ngoại lệ.",
        "Đề tài đã hoàn thành xuất sắc toàn bộ chuẩn đầu ra: CLO2, CLO3, CLO4, CLO5 theo đúng yêu cầu môn học!"
    ]
    for i, c_txt in enumerate(conclusions):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = c_txt
        p.font.size = Pt(12.5)
        p.font.color.rgb = c_sky

    tb = s21.shapes.add_textbox(Inches(1.0), Inches(6.0), Inches(11.3), Inches(0.8))
    p = tb.text_frame.paragraphs[0]
    p.text = "XIN CHÂN THÀNH CẢM ƠN THẦY/CÔ VÀ CÁC BẠN ĐÃ LẮNG NGHE!"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_orange

    # ==================== SLIDE 22: TÀI LIỆU THAM KHẢO ====================
    s22 = prs.slides.add_slide(blank_layout)
    add_header(s22, "Danh Mục Tài Liệu Tham Khảo (References)", "BỔ SUNG  |  TÀI LIỆU HỌC THUẬT & CHUẨN QUỐC TẾ", None, "Slide 22 / 22")
    refs = [
        ("GS1 General Specifications 26.0 (01/2026)", "Quy chuẩn kỹ thuật cốt lõi về cấu trúc mã GTIN, SGTIN, SSCC, GLN, GRAI, GIAI, Application Identifiers và giải thuật Modulo 10."),
        ("GS1 Global Product Classification (GPC - 2026)", "Từ điển phân loại danh mục sản phẩm toàn cầu theo 4 cấp: Segment, Family, Class và Brick."),
        ("GS1 EPCIS 2.0 & CBV 2.0 (06/2022)", "Khung kiến trúc sự kiện truy xuất nguồn gốc chuỗi cung ứng 5W1H (JSON-LD & XML) và Core Business Vocabulary."),
        ("GS1 Tag Data Standard (TDS 2.3.0 - 10/2025)", "Quy định mã hóa mã nhận dạng EPC vào bộ nhớ thẻ RFID Gen2 và cách chuyển đổi giữa các dạng mã."),
        ("GS1 Digital Link & Sunrise 2027", "Lộ trình chuyển đổi toàn cầu sang mã 2D trong bán lẻ và logistics."),
        ("PhoBERT: Pre-trained Language Models for Vietnamese", "Nguyen & Nguyen, Findings of EMNLP 2020. Mô hình ngôn ngữ nền tảng xử lý ngữ nghĩa tiếng Việt.")
    ]
    for i, (r_title, r_desc) in enumerate(refs):
        x = 0.8 + (i % 2) * 5.9
        y = 1.45 + (i // 2) * 1.8
        card = s22.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(5.6), Inches(1.65))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_blue
        card.line.width = Pt(1.2)
        tb = s22.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.1), Inches(5.3), Inches(1.45))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = r_title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p = tf.add_paragraph()
        p.text = r_desc
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_muted

    # Save to file
    out_file = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\GS1_AI_Logistics_Presentation.pptx"
    prs.save(out_file)
    print(f"Successfully created complete presentation at: {out_file} with {len(prs.slides)} slides.")

if __name__ == '__main__':
    create_complete_deck()
