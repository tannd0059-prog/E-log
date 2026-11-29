import csv, random, zipfile
from xml.sax.saxutils import escape

random.seed(2026)

# Raw inbound logistics data (unlabeled raw feed from ERP/WMS)
SUPPLIERS = [
    ("SUP-01", "Công ty CP Sữa Việt Nam (Vinamilk)", "89350001"),
    ("SUP-02", "Công ty TNHH Acecook Việt Nam", "8934563"),
    ("SUP-03", "Công ty CP Bột giặt LIX", "8934564"),
    ("SUP-04", "Công ty TNHH Quốc tế Unilever VN", "8934841"),
    ("SUP-05", "Tập đoàn Masan Consumer", "8936017"),
    ("SUP-06", "Công ty TNHH Nước Giải Khát Suntory PepsiCo", "8934588"),
    ("SUP-07", "Công ty TNHH La Vie (Nestlé Waters)", "8934602"),
    ("SUP-08", "Công ty CP Tập đoàn Thiên Long", "89350018"),
    ("SUP-09", "Công ty TNHH Thực phẩm Orion Vina", "8936036"),
    ("SUP-10", "Công ty CP Dược Phẩm Dược Liệu Pharmacity", "8938501")
]

RAW_TEMPLATES = [
    # Dairy
    ("Sữa tươi {brand} tiệt trùng {variant} {vol} {pack}", ["Vinamilk", "TH True Milk", "Mộc Châu", "Nutifood"], ["có đường", "ít đường", "không đường", "vị dâu", "vị socola"], ["110ml", "180ml", "220ml", "1L"], ["hộp", "bịch", "lốc 4 hộp"], "10000027", "Sữa & thức uống từ sữa", "Hàng sữa dinh dưỡng"),
    # Noodles
    ("Mì ăn liền {brand} hương vị {variant} {vol} {pack}", ["Hảo Hảo", "Omachi", "Kokomi", "Đệ Nhất", "Cung Đình"], ["tôm chua cay", "sườn heo hầm", "bò sốt vang", "thịt bằm", "lẩu thái"], ["75g", "80g", "85g"], ["gói", "ly", "tô"], "10000155", "Mì ăn liền & ngũ cốc", "Mì gói & hàng khô"),
    # Dish soap & Cleaners
    ("Nước rửa chén {brand} chiết xuất {variant} {vol} {pack}", ["LIX", "Sunlight", "Mỹ Hảo"], ["chanh tươi", "trà xanh", "quế gừng", "muối khoáng"], ["400g", "750g", "1.5kg", "3.6kg"], ["chai", "can", "túi"], "10000421", "Chất tẩy rửa gia dụng", "Hóa phẩm tẩy rửa"),
    # Laundry
    ("Nước giặt {brand} công nghệ {variant} {vol} {pack}", ["OMO", "Ariel", "Surf", "LIX", "Aba"], ["khử mùi ẩm mốc", "giữ màu sợi vải", "xoáy bay vết bẩn", "hương hoa nắng"], ["2kg", "3kg", "3.6kg", "4.2kg"], ["can", "túi có vòi"], "10000421", "Chất tẩy rửa gia dụng", "Vệ sinh giặt tẩy"),
    # Beverages
    ("Nước giải khát {brand} hương vị {variant} {vol} {pack}", ["Pepsi", "Coca-Cola", "7Up", "Mirinda", "Trà Xanh 0 Độ", "C2", "Sting"], ["Cola", "chanh", "cam ép", "dâu đỏ", "thanh mát"], ["320ml", "330ml", "390ml", "1.5L"], ["lon", "chai nhựa", "lốc"], "10000350", "Nước giải khát & đóng chai", "Nước ngọt & Đồ uống"),
    # Water
    ("Nước khoáng thiên nhiên {brand} {variant} {vol} {pack}", ["Lavie", "Aquafina", "Vĩnh Hảo", "Dasani"], ["tinh khiết đóng chai", "bổ sung khoáng vi lượng", "không ga"], ["350ml", "500ml", "1.5L", "5L"], ["chai", "thùng 24 chai", "bình"], "10000350", "Nước giải khát & đóng chai", "Nước uống đóng chai"),
    # Personal Care
    ("Dầu gội đầu {brand} công thức {variant} {vol} {pack}", ["Clear", "Head & Shoulders", "Sunsilk", "Pantene", "Romano"], ["sạch gàu mát lạnh bạc hà", "dưỡng tóc óng mượt", "ngăn rụng tóc", "hương nước hoa lịch lãm"], ["340g", "650g", "900g", "1.4kg"], ["chai", "chai có vòi"], "10000615", "Chăm sóc cá nhân & vệ sinh", "Hóa mỹ phẩm"),
    # Sauce & Seasoning
    ("Nước mắm {brand} truyền thống {variant} {vol} {pack}", ["Chinsu", "Nam Ngư", "Hưng Thịnh", "Phú Quốc"], ["cá cơm than đậm đặc", "thượng hạng 40 độ đạm", "hương vị biển xanh"], ["500ml", "650ml", "750ml", "900ml"], ["chai thủy tinh", "chai nhựa"], "10000288", "Gia vị & Dầu ăn thực phẩm", "Gia vị nước chấm"),
    # Confectionery
    ("Bánh quy {brand} thơm lừng {variant} {vol} {pack}", ["Kinh Đô", "Cosy", "Orion", "Oishi", "Custas"], ["bơ sữa giòn tan", "nhân kem vani", "phô mai béo ngậy", "sô cô la đắng"], ["120g", "250g", "360g", "500g"], ["hộp giấy", "gói", "hộp thiếc"], "10000502", "Bánh kẹo & Đồ ăn nhẹ", "Bánh kẹo thực phẩm")
]

def calculate_checksum_gtin(prefix12: str) -> int:
    sum_val = 0
    for i in range(12):
        d = int(prefix12[i])
        weight = 3 if ((12 - i) % 2 == 1) else 1
        sum_val += d * weight
    return (10 - (sum_val % 10)) % 10

def generate_gln(idx):
    base12 = f"8934567{idx:05d}"
    sum_val = 0
    for i in range(12):
        d = int(base12[i])
        weight = 3 if ((12 - i) % 2 == 1) else 1
        sum_val += d * weight
    return base12 + str((10 - (sum_val % 10)) % 10)

def generate_sscc(idx):
    base17 = f"0089300000{idx:07d}"
    sum_val = 0
    for i in range(17):
        d = int(base17[i])
        weight = 3 if ((17 - i) % 2 == 1) else 1
        sum_val += d * weight
    return base17 + str((10 - (sum_val % 10)) % 10)

# Build 5,000 raw inbound records
raw_records = []
total_rows = 5000

for i in range(1, total_rows + 1):
    sku = f"INBOUND-{i:05d}"
    sup_code, sup_name, sup_prefix = random.choice(SUPPLIERS)
    
    # Pick a product pattern
    tpl, brands, variants, vols, packs, target_gpc_code, target_gpc_name, legacy_cat = random.choice(RAW_TEMPLATES)
    brand = random.choice(brands)
    variant = random.choice(variants)
    vol = random.choice(vols)
    pack = random.choice(packs)
    
    raw_text = tpl.format(brand=brand, variant=variant, vol=vol, pack=pack)
    
    # Add realistic human input variations
    r_noise = random.random()
    if r_noise < 0.08:
        # Abbreviate
        raw_text = raw_text.replace("tiệt trùng", "TT").replace("hương vị", "HV").replace("chiết xuất", "CX")
    elif r_noise < 0.14:
        # Strip diacritics partially or trailing info
        raw_text = raw_text + f" (Kho lô {random.randint(1, 9)})"
    
    # GTIN generation (3 + 5 + 4 = 12 digits)
    gtin_prefix = f"893{random.randint(10000, 99999):05d}{random.randint(1000, 9999):04d}"
    valid_check = calculate_checksum_gtin(gtin_prefix[:12])
    
    # Introduce ~8% Checksum errors
    if random.random() < 0.08:
        wrong_check = (valid_check + random.randint(1, 9)) % 10
        gtin = gtin_prefix[:12] + str(wrong_check)
    else:
        gtin = gtin_prefix[:12] + str(valid_check)
        
    gln = generate_gln(random.randint(1, 20))
    sscc = generate_sscc(i)
    
    raw_records.append({
        "ma_noi_bo": sku,
        "ten_san_pham_tho": raw_text,
        "ma_vach_gtin": gtin,
        "danh_muc_cu_erp": legacy_cat,
        "nha_cung_cap": sup_name,
        "ma_gln_kho": gln,
        "ma_sscc_pallet": sscc,
        "ngay_nhap_kho": f"2026-11-{random.randint(1, 28):02d}",
        "so_luong_nhap": random.randint(50, 2000),
        "don_vi_tinh": pack
    })

# Export to CSV (utf-8-sig for native Excel compatibility)
csv_file = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\test_inbound_logistics_5000.csv"
with open(csv_file, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(raw_records[0].keys()))
    writer.writeheader()
    writer.writerows(raw_records)

print(f"Generated standalone raw test file: {csv_file} ({len(raw_records)} rows)")

# Also create test_inbound_logistics_5000.xlsx
xlsx_file = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\test_inbound_logistics_5000.xlsx"
cols = list(raw_records[0].keys())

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
    <sheet name="Inbound_Raw_Feed" sheetId="1" r:id="rId1"/>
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

with zipfile.ZipFile(xlsx_file, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', content_types)
    z.writestr('_rels/.rels', rels)
    z.writestr('xl/_rels/workbook.xml.rels', wb_rels)
    z.writestr('xl/workbook.xml', workbook)
    z.writestr('xl/styles.xml', styles)

    sheet_chunks = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">\n<sheetData>\n']
    
    # Header
    r_xml = ['  <row r="1">']
    for c_idx, col_name in enumerate(cols, 1):
        c_ref = f"{get_col_letter(c_idx)}1"
        r_xml.append(f'<c r="{c_ref}" t="inlineStr" s="1"><is><t>{escape(col_name)}</t></is></c>')
    r_xml.append('</row>\n')
    sheet_chunks.append("".join(r_xml))
    
    # Rows
    for r_idx, row in enumerate(raw_records, 2):
        row_cells = [f'  <row r="{r_idx}">']
        for c_idx, col_name in enumerate(cols, 1):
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

print(f"Generated standalone XLSX test file: {xlsx_file}")
