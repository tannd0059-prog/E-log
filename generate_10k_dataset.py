import os, sys, random, csv, json, zipfile
from xml.sax.saxutils import escape

random.seed(42)

# --- GS1 MASTER CATALOG DEFINITIONS ---
BRICKS = [
    {
        "code": "10000027", "name": "Sữa & thức uống từ sữa",
        "segment": "Thực phẩm & Đồ uống", "family": "Sữa & Chế phẩm sữa", "class": "Sữa lỏng",
        "brands": ["Vinamilk", "TH True Milk", "Cô Gái Hà Lan", "Mộc Châu", "Nutifood", "Dalatmilk", "Milo"],
        "items": [
            ("Sữa tươi tiệt trùng có đường {brand} {vol} {pack}", ["100ml", "110ml", "180ml", "220ml", "1L"], ["hộp giấy", "bịch"]),
            ("Sữa tươi tiệt trùng ít đường {brand} {vol} {pack}", ["110ml", "180ml", "1L"], ["hộp giấy", "bịch"]),
            ("Sữa tươi thanh trùng nguyên chất {brand} {vol} {pack}", ["180ml", "450ml", "900ml", "1L"], ["chai nhựa", "hộp"]),
            ("Sữa chua uống men sống {brand} hương dâu {vol} {pack}", ["65ml", "130ml", "300ml"], ["chai", "lốc 4 chai"]),
            ("Thức uống lúa mạch dinh dưỡng {brand} {vol} {pack}", ["115ml", "180ml", "1L"], ["hộp", "lon"]),
            ("Sữa hạt óc chó hạnh nhân {brand} {vol} {pack}", ["180ml", "1L"], ["hộp giấy", "lốc"]),
        ],
        "legacy": ["Sữa & Chế phẩm", "Đồ uống dinh dưỡng", "Ngành sữa", "FMCG Sữa tươi"]
    },
    {
        "code": "10000155", "name": "Mì ăn liền & Sản phẩm sợi ngũ cốc",
        "segment": "Thực phẩm chế biến", "family": "Ngũ cốc & Tinh bột", "class": "Mì, bún, miến đóng gói",
        "brands": ["Hảo Hảo", "Omachi", "Kokomi", "Đệ Nhất", "Cung Đình", "Ba Miền", "Miliket", "Vifon"],
        "items": [
            ("Mì tôm chua cay {brand} {vol} {pack}", ["75g", "80g", "85g"], ["gói", "ly", "tô"]),
            ("Mì trộn xốt Spaghetti {brand} {vol} {pack}", ["85g", "90g"], ["gói", "khay"]),
            ("Phở bò ăn liền gia truyền {brand} {vol} {pack}", ["65g", "70g", "120g"], ["gói", "bát"]),
            ("Hủ tiếu Nam Vang sườn heo {brand} {vol} {pack}", ["70g", "75g"], ["gói", "tô"]),
            ("Miến sườn heo măng chua {brand} {vol} {pack}", ["55g", "60g"], ["gói", "tô"]),
            ("Mì không chiên dinh dưỡng {brand} {vol} {pack}", ["75g", "80g"], ["gói"]),
        ],
        "legacy": ["Mì gói & Bún phở", "Thực phẩm ăn liền", "Mì ăn liền", "Hàng khô đóng gói"]
    },
    {
        "code": "10000421", "name": "Chất tẩy rửa gia dụng & Nước rửa chén",
        "segment": "Hóa mỹ phẩm gia đình", "family": "Chất tẩy gia dụng", "class": "Tẩy rửa chén bát & bề mặt",
        "brands": ["LIX", "Sunlight", "Mỹ Hảo", "OMO", "Aba", "Surf", "Ariel", "Vim", "Gift", "Duck"],
        "items": [
            ("Nước rửa chén {brand} hương chanh tươi {vol} {pack}", ["400g", "750g", "1.5kg", "3.6kg", "4kg"], ["chai", "can", "túi"]),
            ("Nước rửa chén {brand} tinh dầu quế & gừng {vol} {pack}", ["750g", "1.5kg", "2kg"], ["chai", "túi refill"]),
            ("Bột giặt {brand} ngát hương hoa nắng {vol} {pack}", ["800g", "2.5kg", "3kg", "5.5kg"], ["túi", "xô"]),
            ("Nước giặt xả chuyên dụng cửa trước {brand} {vol} {pack}", ["2kg", "3.2kg", "3.6kg", "4.2kg"], ["can", "túi có vòi"]),
            ("Nước lau sàn {brand} hương sả chanh khử khuẩn {vol} {pack}", ["1kg", "1.8kg", "3.8kg"], ["chai", "can"]),
            ("Nước tẩy bồn cầu & nhà tắm diệt khuẩn {brand} {vol} {pack}", ["500ml", "900ml", "1L"], ["chai cong"]),
        ],
        "legacy": ["Hóa phẩm tẩy rửa", "Vệ sinh nhà cửa", "Chất tẩy rửa", "Chăm sóc gia đình"]
    },
    {
        "code": "10000350", "name": "Nước giải khát & Nước uống đóng chai",
        "segment": "Đồ uống không cồn", "family": "Nước giải khát", "class": "Nước ngọt & Nước khoáng",
        "brands": ["Lavie", "Aquafina", "Pepsi", "Coca-Cola", "Trà Xanh 0 Độ", "C2", "Red Bull", "Sting", "Twister", "Number 1"],
        "items": [
            ("Nước khoáng thiên nhiên tinh khiết {brand} {vol} {pack}", ["350ml", "500ml", "1.5L", "5L"], ["chai nhựa", "bình"]),
            ("Nước ngọt có ga vị Cola {brand} {vol} {pack}", ["250ml", "320ml", "390ml", "1.5L"], ["lon nhôm", "chai nhựa"]),
            ("Trà xanh hương chanh thanh mát {brand} {vol} {pack}", ["350ml", "455ml", "500ml"], ["chai", "lốc 6 chai"]),
            ("Nước tăng lực nhân sâm {brand} {vol} {pack}", ["250ml", "330ml"], ["lon", "chai thủy tinh"]),
            ("Nước ép cam ép tép thật {brand} {vol} {pack}", ["330ml", "1L"], ["lon", "hộp giấy"]),
            ("Nước điện giải bù khoáng vận động {brand} {vol} {pack}", ["390ml", "500ml"], ["chai nhựa"]),
        ],
        "legacy": ["Nước giải khát", "Bia & Đồ uống", "Nước đóng chai", "Giải khát có ga"]
    },
    {
        "code": "10000288", "name": "Gia vị, Nước mắm & Nước tương thực phẩm",
        "segment": "Thực phẩm chế biến", "family": "Gia vị & Nước xốt", "class": "Nước chấm & Dầu ăn",
        "brands": ["Chinsu", "Nam Ngư", "Knorr", "Ajinomoto", "Meizan", "Neptune", "Simply", "Maggi", "Tường An"],
        "items": [
            ("Nước mắm cá cơm thượng hạng {brand} {vol} {pack}", ["500ml", "650ml", "750ml", "900ml"], ["chai thủy tinh", "chai nhựa"]),
            ("Nước tương đậu nành thanh vị {brand} {vol} {pack}", ["300ml", "500ml", "700ml"], ["chai nhựa"]),
            ("Dầu ăn thực vật cao cấp {brand} {vol} {pack}", ["1L", "2L", "5L"], ["chai nhựa", "can"]),
            ("Hạt nêm thịt thăn xương ống {brand} {vol} {pack}", ["400g", "900g", "1.8kg"], ["gói", "túi lớn"]),
            ("Tương ớt cay nồng đậm đà {brand} {vol} {pack}", ["250g", "500g", "1kg", "2kg"], ["chai", "can"]),
            ("Bột ngọt mì chính tinh khiết {brand} {vol} {pack}", ["454g", "1kg"], ["gói"]),
        ],
        "legacy": ["Gia vị & Dầu ăn", "Nước mắm nước tương", "Hàng khô gia vị", "Nguyên liệu nấu ăn"]
    },
    {
        "code": "10000502", "name": "Bánh kẹo, Snack & Đồ ăn vặt",
        "segment": "Thực phẩm chế biến", "family": "Bánh kẹo & Đồ ăn nhẹ", "class": "Snack & Bánh quy",
        "brands": ["Kinh Đô", "Oishi", "Orion", "Custas", "Chocopie", "Gery", "Cosy", "Lay's", "Poca"],
        "items": [
            ("Bánh Chocopie đậm vị ca cao {brand} {vol} {pack}", ["12 cái", "20 cái", "360g", "600g"], ["hộp", "thùng"]),
            ("Snack khoai tây chiên vị tảo biển {brand} {vol} {pack}", ["54g", "95g", "105g"], ["gói", "lon"]),
            ("Bánh quy bơ xốp giòn {brand} {vol} {pack}", ["180g", "320g", "500g"], ["hộp thiếc", "hộp giấy"]),
            ("Bánh bông lan nhân kem trứng {brand} {vol} {pack}", ["6 cái", "12 cái", "288g"], ["hộp"]),
            ("Kẹo dẻo hương trái cây tự nhiên {brand} {vol} {pack}", ["100g", "200g"], ["gói", "hũ"]),
        ],
        "legacy": ["Bánh kẹo & Snack", "Đồ ăn nhẹ", "Bánh kẹo Tết", "Confectionery"]
    },
    {
        "code": "10000615", "name": "Chăm sóc cá nhân & Vệ sinh cơ thể",
        "segment": "Hóa mỹ phẩm cá nhân", "family": "Chăm sóc tóc & cơ thể", "class": "Dầu gội & Sữa tắm",
        "brands": ["Clear", "Sunsilk", "Pantene", "Head & Shoulders", "Lifebuoy", "Romano", "X-Men", "Enchanteur", "Dov", "Biore"],
        "items": [
            ("Dầu gội đầu sạch gàu bạc hà mát lạnh {brand} {vol} {pack}", ["340g", "650g", "900g", "1.4kg"], ["chai vòi", "chai"]),
            ("Sữa tắm dưỡng ẩm thơm ngát hương hoa {brand} {vol} {pack}", ["500g", "850g", "1.2kg"], ["chai vòi", "túi refill"]),
            ("Kem đánh răng bảo vệ toàn diện ngừa sâu răng {brand} {vol} {pack}", ["150g", "200g", "250g"], ["tuýp"]),
            ("Xà bông cục kháng khuẩn bảo vệ vượt trội {brand} {vol} {pack}", ["90g", "125g"], ["cục", "lốc 3 cục"]),
            ("Sữa rửa mặt ngăn ngừa mụn sáng da {brand} {vol} {pack}", ["100g", "150g"], ["tuýp"]),
        ],
        "legacy": ["Mỹ phẩm & Chăm sóc cá nhân", "Dầu gội sữa tắm", "Chăm sóc thân thể", "Hóa mỹ phẩm"]
    },
    {
        "code": "10000780", "name": "Văn phòng phẩm & Giấy tiêu dùng",
        "segment": "Hàng tiêu dùng phi thực phẩm", "family": "Sản phẩm từ giấy", "class": "Khăn giấy & VPP",
        "brands": ["Thiên Long", "Hồng Hà", "Bến Nghé", "Pulppy", "Bless You", "E'mos", "An An", "Paseo"],
        "items": [
            ("Khăn giấy lụa rút 2 lớp siêu mềm {brand} {vol} {pack}", ["180 tờ", "250 tờ", "3 gói"], ["gói", "hộp"]),
            ("Giấy vệ sinh cuộn có lõi 3 lớp cao cấp {brand} {vol} {pack}", ["6 cuộn", "10 cuộn", "12 cuộn"], ["lốc", "bịch"]),
            ("Khăn ướt kháng khuẩn tinh chất trà xanh {brand} {vol} {pack}", ["80 tờ", "100 tờ"], ["gói có nắp"]),
            ("Bút bi mực xanh nét trơn êm {brand} {vol} {pack}", ["0.5mm", "0.7mm"], ["cây", "hộp 20 cây"]),
            ("Tập vở học sinh 96 trang kẻ ngang {brand} {vol} {pack}", ["96 trang", "200 trang"], ["quyển", "lốc 10 quyển"]),
        ],
        "legacy": ["Giấy & Văn phòng phẩm", "Khăn giấy tiêu dùng", "Hàng tạp hóa", "VPP"]
    }
]

# Warehouse GLNs (Vietnam logistics hubs)
WAREHOUSES = [
    ("8934567000018", "Kho Tổng VSIP 1 Bình Dương - Hub Phía Nam"),
    ("8934567000025", "Kho Trung Tâm Cát Lái - Hub Xuất Nhập Khẩu"),
    ("8934567000032", "Kho Logistics Bắc Ninh - Hub Phía Bắc"),
    ("8934567000049", "Kho Phân Phối Đà Nẵng - Hub Miền Trung"),
    ("8934567000056", "Kho Ngoại Quan Hải Phòng - Hub Cửa Khẩu"),
    ("8934567000063", "Kho Lạnh Long Hậu Cần Giuộc - Hub Thực Phẩm"),
    ("8934567000070", "Kho Trung Chuyển Dĩ An Sóng Thần - Crossdocking"),
    ("8934567000087", "Kho TMĐT Củ Chi - E-Commerce Fulfillment Center")
]

def calculate_checksum_gtin13(prefix12: str) -> int:
    sum_val = 0
    # From right to left of 12 digits (odd distance has weight 3, even weight 1)
    # len=12: pos from right: 12, 11, 10... 1
    # pos 1 (index 11) -> weight 3
    # pos 2 (index 10) -> weight 1
    for i in range(12):
        d = int(prefix12[i])
        weight = 3 if ((12 - i) % 2 == 1) else 1
        sum_val += d * weight
    return (10 - (sum_val % 10)) % 10

def generate_sscc_18(idx: int) -> str:
    # SSCC: 18 digits (1 digit Extension, 7-10 digits GS1 Prefix + Serial, 1 check digit)
    # raw17 must be exactly 17 digits:
    raw17 = f"0089300000{idx:07d}"
    if len(raw17) != 17:
        raw17 = raw17[:17]
    sum_val = 0
    for i in range(17):
        d = int(raw17[i])
        weight = 3 if ((17 - i) % 2 == 1) else 1
        sum_val += d * weight
    check = (10 - (sum_val % 10)) % 10
    return raw17 + str(check)

print("Starting dataset generation of 10,000 records...")
records = []
total_records = 10000

# Error distribution aligned with Slide 4 & Poster:
# Total 10,000 records:
# ~ 8,400 Valid (84%)
# ~ 900 GTIN Checksum error (9%)
# ~ 450 Duplicate record variants (4.5%)
# ~ 150 Homonym / Misclassification exception (1.5% like PROD-99823)
# ~ 100 Missing mandatory attributes (1%)

duplicate_pool = []

for i in range(1, total_records + 1):
    sku = f"SKU-{i:05d}"
    
    # Pick a category
    brick_info = random.choice(BRICKS)
    brand = random.choice(brick_info["brands"])
    item_tpl, vols, packs = random.choice(brick_info["items"])
    vol = random.choice(vols)
    pack = random.choice(packs)
    
    raw_desc = item_tpl.format(brand=brand, vol=vol, pack=pack)
    
    # Generate 12 digits GTIN: 893 (VN) + 5 digits enterprise code (50001 - 59999) + 4 digits product code
    company_code = random.randint(50001, 59999)
    prod_code = random.randint(1000, 9999)
    prefix12 = f"893{company_code:05d}{prod_code:04d}"
    correct_check = calculate_checksum_gtin13(prefix12)
    
    # Warehouses
    wh_gln, wh_name = random.choice(WAREHOUSES)
    sscc = generate_sscc_18(i)
    
    # Decide status
    rand_val = random.random()
    
    # Case A: Duplicate record (~ 4.5%)
    if rand_val < 0.045 and len(duplicate_pool) > 0 and i > 500:
        prev_sku, prev_desc, prev_gtin, prev_brick_code, prev_brick_name = random.choice(duplicate_pool)
        # Create subtle variation: abbreviation or wording alteration
        alt_desc = prev_desc.replace("tiệt trùng", "TT").replace("hương chanh", "chanh").replace("khử khuẩn", "KK").replace("thượng hạng", "ĐB")
        if alt_desc == prev_desc:
            alt_desc = prev_desc + " (Lô phụ)"
        
        records.append({
            "ma_sku_noi_bo": sku,
            "ten_hang_hoa_tho": alt_desc,
            "ma_gtin_13": prev_gtin,
            "nhom_gpc_ma": prev_brick_code,
            "nhom_gpc_ten": prev_brick_name,
            "nhom_legacy_cu": "Danh mục tổng hợp",
            "ma_gln_kho": wh_gln,
            "ten_kho": wh_name,
            "ma_sscc_pallet": sscc,
            "thuong_hieu": brand,
            "dung_tich_khoi_luong": vol,
            "quy_cach_dong_goi": pack,
            "trang_thai_doi_soat": "Cảnh báo trùng lặp",
            "do_tin_cay_ai": random.randint(62, 79),
            "loai_loi": "Trùng lặp bản ghi ngầm",
            "chi_tiet_loi": f"Bản ghi trùng mô tả và mã GTIN với SKU gốc {prev_sku} (Slide 4)"
        })
        continue
        
    # Case B: Checksum error (~ 8.5%)
    elif rand_val < 0.13:
        # Intentionally tamper check digit
        wrong_check = (correct_check + random.randint(1, 9)) % 10
        gtin = prefix12 + str(wrong_check)
        records.append({
            "ma_sku_noi_bo": sku,
            "ten_hang_hoa_tho": raw_desc,
            "ma_gtin_13": gtin,
            "nhom_gpc_ma": brick_info["code"],
            "nhom_gpc_ten": brick_info["name"],
            "nhom_legacy_cu": random.choice(brick_info["legacy"]),
            "ma_gln_kho": wh_gln,
            "ten_kho": wh_name,
            "ma_sscc_pallet": sscc,
            "thuong_hieu": brand,
            "dung_tich_khoi_luong": vol,
            "quy_cach_dong_goi": pack,
            "trang_thai_doi_soat": "Lỗi định dạng GTIN",
            "do_tin_cay_ai": 0,
            "loai_loi": "Sai số kiểm tra Checksum (Modulo 10)",
            "chi_tiet_loi": f"Mã gõ sai số cuối {wrong_check}, thuật toán Modulo 10 tính ra phải là {correct_check} (Slide 8)"
        })
        continue

    # Case C: Homonym Exception like PROD-99823 / SKU-00123 (~ 1.5%)
    elif rand_val < 0.145:
        # Example: "Nước rửa chén..." classified wrongly as Beverage (10000350)
        # Or "Sữa tắm..." classified wrongly as Dairy (10000027)
        if "Nước rửa chén" in raw_desc or "Nước lau sàn" in raw_desc:
            wrong_code = "10000350"
            wrong_name = "Nước giải khát & Nước uống đóng chai (AI đoán SAI)"
            reason = "NLP nhầm token 'Nước' đứng đầu thành đồ uống giải khát (Case Study Slide 14)"
        elif "Sữa tắm" in raw_desc:
            wrong_code = "10000027"
            wrong_name = "Sữa & thức uống từ sữa (AI đoán SAI)"
            reason = "NLP nhầm token 'Sữa' thành thực phẩm đồ uống sữa (Cần HITL)"
        else:
            wrong_code = "10000350"
            wrong_name = "Nước giải khát (AI đoán SAI)"
            reason = "Độ tin cậy thấp dưới ngưỡng an toàn 85%, chuyển Human-in-the-loop"
            
        gtin = prefix12 + str(correct_check)
        records.append({
            "ma_sku_noi_bo": sku,
            "ten_hang_hoa_tho": raw_desc,
            "ma_gtin_13": gtin,
            "nhom_gpc_ma": wrong_code,
            "nhom_gpc_ten": wrong_name,
            "nhom_legacy_cu": "Danh mục hỗn hợp cũ",
            "ma_gln_kho": wh_gln,
            "ten_kho": wh_name,
            "ma_sscc_pallet": sscc,
            "thuong_hieu": brand,
            "dung_tich_khoi_luong": vol,
            "quy_cach_dong_goi": pack,
            "trang_thai_doi_soat": "Cảnh báo sai nhóm",
            "do_tin_cay_ai": random.randint(38, 56),
            "loai_loi": "Sai nhóm GPC do từ đồng âm",
            "chi_tiet_loi": reason
        })
        continue

    # Case D: Missing mandatory attributes (~ 1.5%)
    elif rand_val < 0.16:
        gtin = prefix12 + str(correct_check)
        # Stripped description without brand or volume
        stripped_desc = raw_desc.replace(brand, "").replace(vol, "").strip()
        records.append({
            "ma_sku_noi_bo": sku,
            "ten_hang_hoa_tho": stripped_desc,
            "ma_gtin_13": gtin,
            "nhom_gpc_ma": brick_info["code"],
            "nhom_gpc_ten": brick_info["name"],
            "nhom_legacy_cu": random.choice(brick_info["legacy"]),
            "ma_gln_kho": wh_gln,
            "ten_kho": wh_name,
            "ma_sscc_pallet": sscc,
            "thuong_hieu": "CHƯA_XÁC_ĐỊNH",
            "dung_tich_khoi_luong": "RỖNG",
            "quy_cach_dong_goi": pack,
            "trang_thai_doi_soat": "Cảnh báo thiếu thuộc tính",
            "do_tin_cay_ai": random.randint(60, 75),
            "loai_loi": "Thiếu thuộc tính bắt buộc (Brand, Net Content)",
            "chi_tiet_loi": "Không trích xuất được Brand hoặc Trọng lượng/Thể tích (Slide 4 & 5)"
        })
        continue

    # Case E: Valid Clean Records (~ 84%)
    else:
        gtin = prefix12 + str(correct_check)
        records.append({
            "ma_sku_noi_bo": sku,
            "ten_hang_hoa_tho": raw_desc,
            "ma_gtin_13": gtin,
            "nhom_gpc_ma": brick_info["code"],
            "nhom_gpc_ten": brick_info["name"],
            "nhom_legacy_cu": random.choice(brick_info["legacy"]),
            "ma_gln_kho": wh_gln,
            "ten_kho": wh_name,
            "ma_sscc_pallet": sscc,
            "thuong_hieu": brand,
            "dung_tich_khoi_luong": vol,
            "quy_cach_dong_goi": pack,
            "trang_thai_doi_soat": "Khớp chuẩn GS1",
            "do_tin_cay_ai": random.randint(86, 99),
            "loai_loi": "Không có",
            "chi_tiet_loi": "Dữ liệu sạch 100%, Modulo 10 hợp lệ, GPC Brick chính xác"
        })
        
        if len(duplicate_pool) < 200:
            duplicate_pool.append((sku, raw_desc, gtin, brick_info["code"], brick_info["name"]))

print(f"Generated {len(records)} records.")

# Ensure special cases matching the presentation are at the top for easy demonstration!
# SKU-00001 -> Sữa tươi 1L hộp (SKU-00121)
# SKU-00002 -> Mì gói hương tôm 75g (SKU-00122)
# SKU-00003 -> Nước rửa chén chanh 1.5kg LIX (SKU-00123 / PROD-99823)
# SKU-00004 -> Bột giặt 3kg túi (SKU-00124)
# SKU-00005 -> GTIN Checksum error 8935000102349 (SKU-00125)

records[0] = {
    "ma_sku_noi_bo": "SKU-00001",
    "ten_hang_hoa_tho": "Sữa tươi tiệt trùng Vinamilk ít đường 1000ml hộp giấy",
    "ma_gtin_13": "8935000100123",
    "nhom_gpc_ma": "10000027",
    "nhom_gpc_ten": "Sữa & thức uống từ sữa",
    "nhom_legacy_cu": "Sữa & Chế phẩm",
    "ma_gln_kho": "8934567000018",
    "ten_kho": "Kho Tổng VSIP 1 Bình Dương - Hub Phía Nam",
    "ma_sscc_pallet": "008930000000000016",
    "thuong_hieu": "Vinamilk",
    "dung_tich_khoi_luong": "1000ml",
    "quy_cach_dong_goi": "Hộp giấy",
    "trang_thai_doi_soat": "Khớp chuẩn GS1",
    "do_tin_cay_ai": 96,
    "loai_loi": "Không có",
    "chi_tiet_loi": "Khớp 100% quy tắc GS1, Modulo 10 Checksum chuẩn xác (Slide 13)"
}

records[1] = {
    "ma_sku_noi_bo": "SKU-00002",
    "ten_hang_hoa_tho": "Mì tôm chua cay Hảo Hảo 75g gói",
    "ma_gtin_13": "8935000100147",
    "nhom_gpc_ma": "10000155",
    "nhom_gpc_ten": "Mì ăn liền & Sản phẩm sợi ngũ cốc",
    "nhom_legacy_cu": "Mì gói & Bún phở",
    "ma_gln_kho": "8934567000025",
    "ten_kho": "Kho Trung Tâm Cát Lái - Hub Xuất Nhập Khẩu",
    "ma_sscc_pallet": "008930000000000023",
    "thuong_hieu": "Hảo Hảo",
    "dung_tich_khoi_luong": "75g",
    "quy_cach_dong_goi": "Gói",
    "trang_thai_doi_soat": "Khớp chuẩn GS1",
    "do_tin_cay_ai": 93,
    "loai_loi": "Không có",
    "chi_tiet_loi": "Khớp chuẩn danh mục GPC Brick và thuộc tính (Slide 13)"
}

records[2] = {
    "ma_sku_noi_bo": "SKU-00003",
    "ten_hang_hoa_tho": "Nước rửa chén LIX hương chanh 1.5kg chai vàng",
    "ma_gtin_13": "8935000100185",
    "nhom_gpc_ma": "10000350",
    "nhom_gpc_ten": "Nước giải khát & Nước uống đóng chai (AI đoán SAI)",
    "nhom_legacy_cu": "Danh mục hỗn hợp cũ",
    "ma_gln_kho": "8934567000018",
    "ten_kho": "Kho Tổng VSIP 1 Bình Dương - Hub Phía Nam",
    "ma_sscc_pallet": "008930000000000030",
    "thuong_hieu": "LIX",
    "dung_tich_khoi_luong": "1.5kg",
    "quy_cach_dong_goi": "Chai",
    "trang_thai_doi_soat": "Cảnh báo sai nhóm",
    "do_tin_cay_ai": 42,
    "loai_loi": "Sai nhóm GPC do từ đồng âm",
    "chi_tiet_loi": "NLP nhầm token 'Nước' thành đồ uống; Chuyên viên cần ghi đè GPC 10000421 (Case Study Slide 14)"
}

records[3] = {
    "ma_sku_noi_bo": "SKU-00004",
    "ten_hang_hoa_tho": "Bột giặt OMO ngát hương hoa nắng 3kg túi",
    "ma_gtin_13": "8935000100222",
    "nhom_gpc_ma": "10000421",
    "nhom_gpc_ten": "Chất tẩy rửa gia dụng & Nước rửa chén",
    "nhom_legacy_cu": "Hóa phẩm tẩy rửa",
    "ma_gln_kho": "8934567000032",
    "ten_kho": "Kho Logistics Bắc Ninh - Hub Phía Bắc",
    "ma_sscc_pallet": "008930000000000047",
    "thuong_hieu": "OMO",
    "dung_tich_khoi_luong": "3kg",
    "quy_cach_dong_goi": "Túi",
    "trang_thai_doi_soat": "Khớp chuẩn GS1",
    "do_tin_cay_ai": 88,
    "loai_loi": "Không có",
    "chi_tiet_loi": "Độ tin cậy 88% >= 85%, tự động phê duyệt Master Data (Slide 13)"
}

records[4] = {
    "ma_sku_noi_bo": "SKU-00005",
    "ten_hang_hoa_tho": "Mã vạch GTIN 8935000102349 (Sữa đặc có đường)",
    "ma_gtin_13": "8935000102349",
    "nhom_gpc_ma": "10000027",
    "nhom_gpc_ten": "Sữa & thức uống từ sữa",
    "nhom_legacy_cu": "Sữa & Chế phẩm",
    "ma_gln_kho": "8934567000049",
    "ten_kho": "Kho Phân Phối Đà Nẵng - Hub Miền Trung",
    "ma_sscc_pallet": "008930000000000054",
    "thuong_hieu": "Vinamilk",
    "dung_tich_khoi_luong": "380g",
    "quy_cach_dong_goi": "Lon",
    "trang_thai_doi_soat": "Lỗi định dạng GTIN",
    "do_tin_cay_ai": 0,
    "loai_loi": "Sai số kiểm tra Checksum (Modulo 10)",
    "chi_tiet_loi": "Tổng S=77 mod 10=7 -> Check Digit đúng là 3, số nhập là 9 (Slide 8 & 13)"
}

# 1. EXPORT CSV (utf-8-sig for native Excel compatibility)
csv_path = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\GS1_Logistics_Master_Dataset_10000.csv"
fieldnames = list(records[0].keys())

with open(csv_path, mode="w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(records)

print(f"Exported CSV successfully to {csv_path} ({os.path.getsize(csv_path)} bytes)")

# 2. EXPORT JSON
json_path = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\GS1_Logistics_Master_Dataset_10000.json"
with open(json_path, mode="w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Exported JSON successfully to {json_path} ({os.path.getsize(json_path)} bytes)")

# 3. BUILD NATIVE NATIVE .XLSX USING ZIPFILE & XML
xlsx_path = r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\GS1_Logistics_Master_Dataset_10000.xlsx"

def build_xlsx(filename, rows_data):
    # rows_data: list of dicts
    cols = list(rows_data[0].keys())
    
    # [Content_Types].xml
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
</Types>"""

    # _rels/.rels
    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>"""

    # xl/_rels/workbook.xml.rels
    wb_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""

    # xl/workbook.xml
    workbook = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheets>
    <sheet name="GS1_Master_10000_SKU" sheetId="1" r:id="rId1"/>
  </sheets>
</workbook>"""

    # xl/styles.xml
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
  <borders count="1">
    <border><left/><right/><top/><bottom/><diagonal/></border>
  </borders>
  <cellStyleXfs count="1">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0"/>
  </cellStyleXfs>
  <cellXfs count="2">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1">
      <alignment horizontal="center" vertical="center"/>
    </xf>
  </cellXfs>
</styleSheet>"""

    # Helper col letter
    def get_col_letter(col_idx):
        result = ""
        while col_idx > 0:
            col_idx, remainder = divmod(col_idx - 1, 26)
            result = chr(65 + remainder) + result
        return result

    # Build sheet1.xml directly in chunks
    sheet_header = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <sheetData>
"""
    sheet_footer = """  </sheetData>
</worksheet>"""

    with zipfile.ZipFile(filename, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types)
        z.writestr('_rels/.rels', rels)
        z.writestr('xl/_rels/workbook.xml.rels', wb_rels)
        z.writestr('xl/workbook.xml', workbook)
        z.writestr('xl/styles.xml', styles)

        # Write sheet1
        sheet_chunks = [sheet_header]
        
        # Header row (row 1)
        r_xml = ['    <row r="1">']
        for c_idx, col_name in enumerate(cols, 1):
            cell_ref = f"{get_col_letter(c_idx)}1"
            escaped_val = escape(str(col_name))
            r_xml.append(f'<c r="{cell_ref}" t="inlineStr" s="1"><is><t>{escaped_val}</t></is></c>')
        r_xml.append('</row>\n')
        sheet_chunks.append("".join(r_xml))
        
        # Data rows (row 2 to 10001)
        for r_idx, row in enumerate(rows_data, 2):
            row_cells = [f'    <row r="{r_idx}">']
            for c_idx, col_name in enumerate(cols, 1):
                cell_ref = f"{get_col_letter(c_idx)}{r_idx}"
                val = row[col_name]
                if isinstance(val, (int, float)):
                    row_cells.append(f'<c r="{cell_ref}"><v>{val}</v></c>')
                else:
                    escaped_val = escape(str(val))
                    row_cells.append(f'<c r="{cell_ref}" t="inlineStr"><is><t>{escaped_val}</t></is></c>')
            row_cells.append('</row>\n')
            sheet_chunks.append("".join(row_cells))
            
            if len(sheet_chunks) >= 2000:
                # Flush intermediate chunk
                pass

        sheet_chunks.append(sheet_footer)
        z.writestr('xl/worksheets/sheet1.xml', "".join(sheet_chunks))

build_xlsx(xlsx_path, records)
print(f"Exported native XLSX successfully to {xlsx_path} ({os.path.getsize(xlsx_path)} bytes)")

# Statistics summary
stat_status = {}
stat_error = {}
for r in records:
    st = r["trang_thai_doi_soat"]
    stat_status[st] = stat_status.get(st, 0) + 1
    err = r["loai_loi"]
    stat_error[err] = stat_error.get(err, 0) + 1

print("\n--- DATASET 10,000 SUMMARY ---")
print("Status distribution:", stat_status)
print("Error breakdown:", stat_error)
