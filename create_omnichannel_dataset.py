import csv, random, zipfile, io, sys
from xml.sax.saxutils import escape

# Ensure UTF-8 stdout
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

random.seed(2026_11_09)

# Channels
CHANNELS = [
    "Shopee Mall Official",
    "Lazada LazMall",
    "TikTok Shop Vietnam",
    "Tiki Trading Direct",
    "B2B Siêu Thị WinMart",
    "B2B Chuỗi Co.opmart",
    "B2B Bách Hóa Xanh",
    "Kho Tổng Sóng Thần 3PL Logistics"
]

# Stores / Brand Partners
BRANDS_SELLERS = [
    ("Vinamilk Official Store", "Vinamilk", "89350001", "Sữa & Dinh Dưỡng"),
    ("TH True Milk Flagship", "TH True Milk", "89352123", "Sữa & Thực Phẩm Sạch"),
    ("Unilever Vietnam Official", "Unilever", "8934841", "Hóa Phẩm & Chăm Sóc"),
    ("Masan Consumer Online", "Masan", "8936017", "Gia Vị & Hàng Tiêu Dùng"),
    ("Acecook Vietnam Store", "Acecook", "8934563", "Thực Phẩm Ăn Liền"),
    ("P&G Vietnam Flagship", "P&G", "8934601", "Hóa Phẩm Chăm Sóc Nhà Cửa"),
    ("Suntory PepsiCo Vietnam", "PepsiCo", "8934588", "Nước Giải Khát"),
    ("Orion Food Mall", "Orion", "8936036", "Bánh Kẹo & Bữa Phụ"),
    ("Thiên Long Official", "Thiên Long", "89350018", "Văn Phòng Phẩm & Dụng Cụ Học Tập"),
    ("LIX Detergent Official", "LIX", "8934564", "Chất Tẩy Rửa & Gia Dụng")
]

# Prefixes common in e-commerce
ECOMM_PREFIXES = [
    "[CHÍNH HÃNG]",
    "[FREESHIP MAX]",
    "[MALL EXCLUSIVE]",
    "[HOT DEAL 11.11]",
    "[COMBO TIẾT KIỆM]",
    "[HÀNG NỘI ĐỊA]",
    "[FLASH SALE]",
    "[VOUCHER EXTRA]",
    "[TOP BÁN CHẠY]",
    ""
]

# GPC and Product templates
TEMPLATES = [
    # 1. Dairy
    {
        "gpc_code": "10000027",
        "gpc_name": "Sữa & thức uống từ sữa",
        "legacy_cat": "Bách Hóa Online > Sữa, Bơ & Trứng",
        "patterns": [
            "Sữa tươi {brand} tiệt trùng {variant} {vol} ({pack})",
            "Sữa dinh dưỡng {brand} nguyên chất {variant} dung tích {vol} {pack}",
            "Sữa hạt cao cấp {brand} vị {variant} hộp {vol} {pack}"
        ],
        "brands": ["Vinamilk", "TH True Milk", "Nutifood", "Mộc Châu", "Đà Lạt Milk"],
        "variants": ["có đường", "ít đường", "không đường", "vị dâu thơm", "vị socola béo", "hạnh nhân óc chó"],
        "volumes": ["110ml", "180ml", "220ml", "1L"],
        "packs": ["Lốc 4 hộp", "Thùng 48 hộp", "Thùng 12 hộp", "Bịch 220ml"]
    },
    # 2. Instant Noodles
    {
        "gpc_code": "10000155",
        "gpc_name": "Mì ăn liền & ngũ cốc chế biến",
        "legacy_cat": "Bách Hóa Online > Mì gói, Hủ tiếu & Thực phẩm khô",
        "patterns": [
            "Mì ăn liền {brand} vị {variant} khối lượng {vol} ({pack})",
            "Mì trộn tương đen {brand} chuẩn vị {variant} {vol} ({pack})",
            "Phở bò đệ nhất {brand} hương vị {variant} gói {vol} ({pack})"
        ],
        "brands": ["Hảo Hảo", "Omachi", "Kokomi", "Đệ Nhất", "Cung Đình", "Indomie"],
        "variants": ["tôm chua cay đậm đà", "sườn hầm ngũ vị", "bò sốt vang", "lẩu thái hải sản", "thịt bằm hành phi"],
        "volumes": ["75g", "80g", "85g", "90g"],
        "packs": ["Gói đơn", "Thùng 30 gói", "Thùng 24 ly", "Lốc 5 gói"]
    },
    # 3. Cleaning & Detergents
    {
        "gpc_code": "10000421",
        "gpc_name": "Chất tẩy rửa & hóa phẩm vệ sinh",
        "legacy_cat": "Chăm Sóc Nhà Cửa > Hóa Phẩm Vệ Sinh Bếp & Sàn",
        "patterns": [
            "Nước rửa chén {brand} chiết xuất {variant} {vol} ({pack})",
            "Nước lau sàn {brand} hương {variant} sạch bóng {vol} ({pack})",
            "Nước giặt xả đậm đặc {brand} Matic chuyên dụng {variant} {vol} ({pack})",
            "Bột giặt {brand} công nghệ mới {variant} {vol} ({pack})"
        ],
        "brands": ["Sunlight", "LIX", "Mỹ Hảo", "OMO", "Ariel", "Comfort", "Net"],
        "variants": ["chanh tươi sảng khoái", "quế & hoa anh đào", "thiên nhiên muối khoáng & lô hội", "hương lavender tinh dầu thơm", "hoa ban mai thanh khiết"],
        "volumes": ["750g", "1.5kg", "3.6kg", "4kg", "3.8L"],
        "packs": ["Chai nhựa", "Túi nắp vặn tiết kiệm", "Can 3.8L", "Combo 2 chai"]
    },
    # 4. Beverages
    {
        "gpc_code": "10000350",
        "gpc_name": "Nước giải khát & đồ uống đóng chai",
        "legacy_cat": "Bách Hóa Online > Đồ Uống & Giải Khát",
        "patterns": [
            "Nước ngọt có gas {brand} sảng khoái {variant} {vol} ({pack})",
            "Nước khoáng thiên nhiên {brand} bổ sung khoáng chất {vol} ({pack})",
            "Trà xanh thanh nhiệt {brand} vị {variant} đóng chai {vol} ({pack})"
        ],
        "brands": ["Pepsi", "Coca-Cola", "La Vie", "Aquafina", "Trà Ô Long TEA+ Plus", "Revive", "7Up"],
        "variants": ["không calo thanh mát", "vị chanh sảng khoái", "nguyên bản có ga", "vị đào thơm ngát"],
        "volumes": ["330ml", "390ml", "500ml", "1.5L"],
        "packs": ["Lon Sleek", "Chai PET", "Thùng 24 lon", "Thùng 24 chai", "Lốc 6 lon"]
    },
    # 5. Confectionery & Biscuits
    {
        "gpc_code": "10000502",
        "gpc_name": "Bánh kẹo & đồ ăn vặt đóng gói",
        "legacy_cat": "Bách Hóa Online > Bánh Kẹo & Bữa Ăn Nhẹ",
        "patterns": [
            "Bánh xốp {brand} nhân kem {variant} thơm ngon {vol} ({pack})",
            "Bánh Chocopie truyền thống {brand} vị {variant} hộp {vol} ({pack})",
            "Kẹo mềm trái cây {brand} hương {variant} ngọt thanh {vol} ({pack})"
        ],
        "brands": ["Orion", "Kinh Đô", "Custas", "Cosy", "Gery", "Oishi", "Chupa Chups"],
        "variants": ["dưa hấu mát lạnh", "socola phủ kem dẻo", "dâu rừng tươi", "phô mai béo ngậy"],
        "volumes": ["120g", "180g", "250g", "396g"],
        "packs": ["Hộp giấy 12 cái", "Hộp 6 cái", "Gói lớn", "Thùng 8 hộp"]
    },
    # 6. Seasonings & Sauces
    {
        "gpc_code": "10000288",
        "gpc_name": "Gia vị, nước sốt & dầu ăn",
        "legacy_cat": "Bách Hóa Online > Gia Vị & Nước Chấm",
        "patterns": [
            "Nước mắm cá cơm {brand} hảo hạng {variant} {vol} ({pack})",
            "Nước tương lên men {brand} đậm đà {variant} {vol} ({pack})",
            "Dầu thực vật nguyên chất {brand} tốt cho tim mạch {variant} {vol} ({pack})",
            "Tương ớt cay đậm {brand} bùng vị {variant} {vol} ({pack})"
        ],
        "brands": ["Nam Ngư", "Chinsu", "Maggi", "Simply", "Neptune", "Cholimex"],
        "variants": ["cốt nhĩ đặc biệt", "tỏi ớt chua ngọt", "ít mặn nguyên chất", "hạt mè rang"],
        "volumes": ["250ml", "500ml", "750ml", "1L", "5L"],
        "packs": ["Chai thủy tinh", "Chai nhựa PET", "Can 5L", "Combo 2 chai"]
    },
    # 7. Stationery & Paper
    {
        "gpc_code": "10000780",
        "gpc_name": "Văn phòng phẩm, giấy & dụng cụ viết",
        "legacy_cat": "Văn Phòng Phẩm & Dụng Cụ Học Sinh",
        "patterns": [
            "Bút bi cao cấp {brand} ngòi {variant} mực đều {vol} ({pack})",
            "Tập vở học sinh {brand} định lượng {variant} {vol} ({pack})",
            "Giấy in văn phòng {brand} trắng sáng {variant} {vol} ({pack})"
        ],
        "brands": ["Thiên Long", "Bến Nghé", "Hồng Hà", "Double A", "Campus"],
        "variants": ["0.5mm xanh mực đậm", "0.7mm đen mượt mà", "80gsm chống lóa mắt", "70gsm mịn đẹp"],
        "volumes": ["96 trang", "200 trang", "Ram 500 tờ", "Hộp 20 cây"],
        "packs": ["Cây lẻ", "Hộp 20 cây", "Lốc 10 quyển", "Thùng 5 ram"]
    }
]

# Warehouse GLN Directory
WAREHOUSE_GLNS = [
    ("8930000010014", "Kho Tổng E-Commerce WMS Củ Chi (TP.HCM)"),
    ("8930000020011", "Kho Logistics WMS Bắc Ninh (Hà Nội & Miền Bắc)"),
    ("8930000030018", "Kho Vận 3PL Sóng Thần 2 (Bình Dương)"),
    ("8930000040015", "Kho Trung Chuyển Hòa Cầm (Đà Nẵng)"),
    ("8930000050012", "Trung Tâm Hoàn Tất Đơn Hàng Shopee Tân Phú"),
    ("8930000060019", "Trung Tâm Phân Phối Lazada Mega DC Nhà Bè")
]

def calculate_modulo_10(digits_str):
    """Computes GS1 Modulo 10 Check Digit"""
    prefix = digits_str.strip()
    length = len(prefix)
    total = 0
    for i, char in enumerate(prefix):
        val = int(char)
        # Alternate weight 3, 1 from rightmost digit of prefix
        weight = 3 if ((length - i) % 2 == 1) else 1
        total += val * weight
    check_digit = (10 - (total % 10)) % 10
    return str(check_digit)

def generate_gtin13(prefix12, error_type=None):
    correct_check = calculate_modulo_10(prefix12)
    if error_type == "check_digit_error":
        wrong_check = str((int(correct_check) + random.randint(1, 9)) % 10)
        return prefix12 + wrong_check
    elif error_type == "length_error":
        # Returns 11 or 12 digits (missing digits)
        return prefix12[:random.choice([10, 11])]
    else:
        return prefix12 + correct_check

def generate_sscc18(seq_idx):
    raw17 = f"0089399{seq_idx:010d}"
    chk = calculate_modulo_10(raw17)
    return raw17 + chk

TOTAL_RECORDS = 8000
records = []

print(f"Generating {TOTAL_RECORDS} omnichannel e-commerce & WMS logistics records...")

for i in range(1, TOTAL_RECORDS + 1):
    tmpl = random.choice(TEMPLATES)
    pattern = random.choice(tmpl["patterns"])
    brand = random.choice(tmpl["brands"])
    variant = random.choice(tmpl["variants"])
    volume = random.choice(tmpl["volumes"])
    pack = random.choice(tmpl["packs"])
    prefix_tag = random.choice(ECOMM_PREFIXES)
    
    clean_title = pattern.format(brand=brand, variant=variant, vol=volume, pack=pack)
    if prefix_tag:
        raw_product_title = f"{prefix_tag} {clean_title}"
    else:
        raw_product_title = clean_title
        
    channel = random.choice(CHANNELS)
    seller_store = f"{brand} Official Store" if random.random() < 0.65 else random.choice(BRANDS_SELLERS)[0]
    
    # Intentionally inject ambiguous edge case (like 'Nước rửa chén' placed in 'Đồ uống & Giải khát')
    legacy_category = tmpl["legacy_cat"]
    if "Nước rửa chén" in raw_product_title and random.random() < 0.25:
        legacy_category = "Bách Hóa Online > Đồ Uống & Nước Giải Khát (Sai nhóm)"
    elif "Sữa hạt" in raw_product_title and random.random() < 0.20:
        legacy_category = "Chăm Sóc Sức Khỏe > Thuốc & Dược Phẩm (Sai danh mục)"
        
    # Generate GTIN with ~85% Valid, ~10% Modulo 10 Check Digit Mismatch, ~5% Length Error
    rand_err = random.random()
    gtin_prefix = f"893{random.randint(100000000, 999999999)}"
    if rand_err < 0.10:
        gtin = generate_gtin13(gtin_prefix, error_type="check_digit_error")
    elif rand_err < 0.15:
        gtin = generate_gtin13(gtin_prefix, error_type="length_error")
    else:
        gtin = generate_gtin13(gtin_prefix, error_type=None)
        
    gln_id, gln_name = random.choice(WAREHOUSE_GLNS)
    sscc_code = generate_sscc18(i)
    po_code = f"PO-WMS-2026-{i:06d}"
    seller_sku = f"SKU-{brand[:3].upper()}-{random.randint(1000, 9999)}-{volume.replace(' ', '')}"
    
    records.append({
        "ma_don_nhap_wms": po_code,
        "ma_sku_seller": seller_sku,
        "kenh_ban_hang": channel,
        "ten_san_pham_nguon": raw_product_title,
        "ma_vach_gtin": gtin,
        "danh_muc_san_ecomm": legacy_category,
        "gian_hang_doi_tac": seller_store,
        "kho_gln_nhan": gln_id,
        "ten_kho_nhan": gln_name,
        "ma_sscc_pallet": sscc_code,
        "so_luong_nhap": random.choice([24, 48, 120, 240, 500, 1200, 2400]),
        "don_vi_nhap": pack,
        "ngay_nhap_du_kien": f"2026-11-{random.randint(1, 30):02d}",
        "trang_thai_wms": "Chờ AI Đối Soát GS1"
    })

# Write CSV with UTF-8 BOM (utf-8-sig)
csv_filepath = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\omnichannel_ecommerce_inbound_8000.csv"
fieldnames = list(records[0].keys())

with open(csv_filepath, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print(f"✅ Generated CSV: {csv_filepath} ({len(records)} records)")

# Write XLSX
xlsx_filepath = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\omnichannel_ecommerce_inbound_8000.xlsx"

content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>"""

rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>"""

wb_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

workbook = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets>
    <sheet name="Omnichannel_Inbound_WMS" sheetId="1" r:id="rId1"/>
  </sheets>
</workbook>"""

styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="2">
    <font><name val="Calibri"/><sz val="11"/></font>
    <font><b/><color rgb="FFFFFFFF"/><name val="Calibri"/><sz val="11"/></font>
  </fonts>
  <fills count="3">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF002C6C"/></patternFill></fill>
  </fills>
  <borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="2">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1">
      <alignment horizontal="center" vertical="center"/>
    </xf>
  </cellXfs>
</styleSheet>"""

def get_col_letter(col_idx):
    result = ""
    while col_idx > 0:
        col_idx, rem = divmod(col_idx - 1, 26)
        result = chr(65 + rem) + result
    return result

with zipfile.ZipFile(xlsx_filepath, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', content_types)
    z.writestr('_rels/.rels', rels)
    z.writestr('xl/_rels/workbook.xml.rels', wb_rels)
    z.writestr('xl/workbook.xml', workbook)
    z.writestr('xl/styles.xml', styles)

    sheet_chunks = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">\n<sheetData>\n']
    
    # Header
    r_xml = ['  <row r="1">']
    for c_idx, col_name in enumerate(fieldnames, 1):
        c_ref = f"{get_col_letter(c_idx)}1"
        r_xml.append(f'<c r="{c_ref}" t="inlineStr" s="1"><is><t>{escape(col_name)}</t></is></c>')
    r_xml.append('</row>\n')
    sheet_chunks.append("".join(r_xml))
    
    # Data Rows
    for r_idx, row in enumerate(records, 2):
        row_cells = [f'  <row r="{r_idx}">']
        for c_idx, col_name in enumerate(fieldnames, 1):
            c_ref = f"{get_col_letter(c_idx)}{r_idx}"
            v = row[col_name]
            if isinstance(v, (int, float)):
                row_cells.append(f'<c r="{c_ref}"><v>{v}</v></c>')
            else:
                row_cells.append(f'<c r="{c_ref}" t="inlineStr"><is><t>{escape(str(v))}</t></is></c>')
        row_cells.append('</row>\n')
        sheet_chunks.append("".join(row_cells))
        
    sheet_chunks.append('</sheetData>\n</worksheet>')
    z.writestr('xl/worksheets/sheet1.xml', "".join(sheet_chunks))

print(f"✅ Generated XLSX: {xlsx_filepath}")
