"""
GS1 Deterministic Rule Engine & Vietnamese Logistics NLP Attribute Extractor.

Implements:
- GS1 Modulo 10 Check Digit computation and verification (GTIN-8/12/13/14, GLN-13, SSCC-18)
- GS1 Country Prefix lookup (e.g., 893 = Vietnam)
- GS1-128 Application Identifier (AI) parser ((01), (00), (10), (17), (21), (414))
- Vietnamese logistics text normalization and attribute extraction (Brand, Net Content, Variant, Packaging)
- Canonical GS1 GPC 4-level taxonomy (Segment > Family > Class > Brick)
- GS1 XML (GDSN 3.5) and JSON-LD (EPCIS 2.0 5W1H) payload builders
"""

from __future__ import annotations

import re
import unicodedata
from datetime import datetime, timezone
from typing import Any
from xml.sax.saxutils import escape


GPC_CATALOG: dict[str, dict[str, str]] = {
    "10000027": {
        "code": "10000027",
        "name": "Sữa & thức uống từ sữa",
        "segment": "Thực phẩm & Đồ uống",
        "family": "Sữa & Chế phẩm sữa",
        "class_name": "Sữa lỏng & sữa dinh dưỡng",
        "brick": "Sữa & thức uống từ sữa",
    },
    "10000155": {
        "code": "10000155",
        "name": "Mì ăn liền & Sản phẩm sợi ngũ cốc",
        "segment": "Thực phẩm chế biến",
        "family": "Ngũ cốc & Tinh bột",
        "class_name": "Mì, bún, miến đóng gói",
        "brick": "Mì ăn liền & ngũ cốc",
    },
    "10000421": {
        "code": "10000421",
        "name": "Chất tẩy rửa gia dụng & Nước rửa chén",
        "segment": "Hóa mỹ phẩm gia đình",
        "family": "Chất tẩy gia dụng",
        "class_name": "Tẩy rửa chén bát & giặt giũ",
        "brick": "Chất tẩy rửa gia dụng",
    },
    "10000350": {
        "code": "10000350",
        "name": "Nước giải khát & Nước uống đóng chai",
        "segment": "Đồ uống không cồn",
        "family": "Nước giải khát",
        "class_name": "Nước ngọt & Nước khoáng",
        "brick": "Nước giải khát đóng chai",
    },
    "10000288": {
        "code": "10000288",
        "name": "Gia vị, Nước mắm & Nước tương thực phẩm",
        "segment": "Thực phẩm chế biến",
        "family": "Gia vị & Nước xốt",
        "class_name": "Nước chấm & Dầu ăn",
        "brick": "Gia vị & Dầu ăn thực phẩm",
    },
    "10000502": {
        "code": "10000502",
        "name": "Bánh kẹo, Snack & Đồ ăn vặt",
        "segment": "Thực phẩm chế biến",
        "family": "Bánh kẹo & Đồ ăn nhẹ",
        "class_name": "Snack & Bánh quy",
        "brick": "Bánh kẹo & Đồ ăn nhẹ",
    },
    "10000615": {
        "code": "10000615",
        "name": "Chăm sóc cá nhân & Vệ sinh cơ thể",
        "segment": "Hóa mỹ phẩm cá nhân",
        "family": "Chăm sóc tóc & cơ thể",
        "class_name": "Dầu gội, Sữa tắm & Kem đánh răng",
        "brick": "Chăm sóc cá nhân & vệ sinh",
    },
    "10000780": {
        "code": "10000780",
        "name": "Văn phòng phẩm & Giấy tiêu dùng",
        "segment": "Hàng tiêu dùng phi thực phẩm",
        "family": "Sản phẩm từ giấy & VPP",
        "class_name": "Khăn giấy & Dụng cụ viết",
        "brick": "Giấy & Văn phòng phẩm",
    },
    "10000999": {
        "code": "10000999",
        "name": "Danh mục chưa phân loại",
        "segment": "Hàng hóa tổng hợp",
        "family": "Cần rà soát phân loại",
        "class_name": "Chờ chuẩn hóa GPC",
        "brick": "Chờ gán nhãn Brick",
    },
}

# Sorted longest-first during matching to prevent partial prefix collisions
KNOWN_BRANDS: list[str] = sorted(
    [
        "TH True Milk",
        "Cô Gái Hà Lan",
        "Head & Shoulders",
        "Trà Ô Long TEA+ Plus",
        "Trà Xanh 0 Độ",
        "Đà Lạt Milk",
        "Chupa Chups",
        "Bless You",
        "Tường An",
        "Cung Đình",
        "Hưng Thịnh",
        "Thiên Long",
        "Kinh Đô",
        "Hảo Hảo",
        "Mỹ Hảo",
        "Mộc Châu",
        "Ba Miền",
        "Đệ Nhất",
        "Phú Quốc",
        "Vĩnh Hảo",
        "Coca-Cola",
        "Double A",
        "Red Bull",
        "Number 1",
        "Bến Nghé",
        "Hồng Hà",
        "Vinamilk",
        "Nutifood",
        "Dalatmilk",
        "Sunlight",
        "Aquafina",
        "Ajinomoto",
        "Lifebuoy",
        "Chocopie",
        "Enchanteur",
        "Cholimex",
        "Mirinda",
        "Comfort",
        "Sunsilk",
        "Pantene",
        "Indomie",
        "Miliket",
        "Omachi",
        "Kokomi",
        "Chinsu",
        "Nam Ngư",
        "Neptune",
        "Simply",
        "Meizan",
        "Dasani",
        "La Vie",
        "Lavie",
        "Pepsi",
        "Sting",
        "Twister",
        "Revive",
        "Knorr",
        "Maggi",
        "Orion",
        "Oishi",
        "Custas",
        "Clear",
        "Romano",
        "X-Men",
        "Biore",
        "Pulppy",
        "Campus",
        "An An",
        "Paseo",
        "Ariel",
        "Vifon",
        "Milo",
        "OMO",
        "LIX",
        "Aba",
        "Surf",
        "Vim",
        "Gift",
        "Duck",
        "Cosy",
        "Gery",
        "Lay's",
        "Poca",
        "Dove",
        "Dov",
        "E'mos",
        "Net",
        "C2",
        "7Up",
    ],
    key=len,
    reverse=True,
)

ABBREVIATION_MAP: dict[str, str] = {
    r"\btt\b": "tiệt trùng",
    r"\bhv\b": "hương vị",
    r"\bcx\b": "chiết xuất",
    r"\bkk\b": "khử khuẩn",
    r"\bđb\b": "đặc biệt",
    r"\bko\b": "không",
    r"\bk\s*đường\b": "không đường",
    r"\bít\s*đg\b": "ít đường",
    r"\bnc\b": "nước",
}

PACKAGING_PATTERNS: list[tuple[str, str]] = [
    (r"thùng\s+\d+\s*(?:hộp|gói|lon|chai|ly|ram)", "Thùng carton"),
    (r"lốc\s+\d+\s*(?:hộp|gói|lon|chai|cục|quyển)", "Lốc đóng gói"),
    (r"chai\s+thủy\s+tinh", "Chai thủy tinh"),
    (r"chai\s+nhựa(?:\s+pet)?", "Chai nhựa"),
    (r"chai\s+(?:có\s+)?vòi", "Chai có vòi"),
    (r"chai\s+cong", "Chai nhựa cong"),
    (r"hộp\s+thiếc", "Hộp thiếc"),
    (r"hộp\s+giấy", "Hộp giấy"),
    (r"túi\s+refill", "Túi refill"),
    (r"túi\s+nắp\s+vặn", "Túi nắp vặn"),
    (r"túi\s+có\s+vòi", "Túi có vòi"),
    (r"lon\s+(?:nhôm|sleek)", "Lon nhôm"),
    (r"\b(?:thùng|lốc|hộp|chai|gói|túi|can|ly|tô|bát|bình|bịch|lon|tuýp|cục|cây|quyển|ram)\b", None),
]

VARIANT_KEYWORDS: list[tuple[str, str]] = [
    (r"tôm\s+chua\s+cay", "Tôm chua cay"),
    (r"sườn\s+(?:heo\s+)?hầm", "Sườn heo hầm"),
    (r"bò\s+sốt\s+vang|phở\s+bò", "Bò đậm đà"),
    (r"lẩu\s+thái", "Lẩu thái"),
    (r"ít\s+đường", "Ít đường"),
    (r"không\s+đường|không\s+calo", "Không đường / Zero"),
    (r"có\s+đường", "Có đường"),
    (r"nguyên\s+chất|nguyên\s+bản|tinh\s+khiết", "Nguyên bản"),
    (r"chanh\s+tươi|hương\s+chanh|vị\s+chanh|\bchanh\b", "Hương chanh"),
    (r"sả\s+chanh", "Sả chanh"),
    (r"quế\s*&\s*gừng|quế", "Quế & Gừng"),
    (r"bạc\s+hà", "Bạc hà mát lạnh"),
    (r"trà\s+xanh", "Trà xanh"),
    (r"lavender|hoa\s+oải\s+hương", "Hương Lavender"),
    (r"hoa\s+nắng|ngát\s+hương\s+hoa|hương\s+hoa", "Hương hoa"),
    (r"socola|sô\s+cô\s+la|ca\s+cao", "Socola / Ca cao"),
    (r"hương\s+dâu|vị\s+dâu|dâu\s+rừng|dâu\s+đỏ", "Hương dâu"),
    (r"tảo\s+biển", "Vị tảo biển"),
    (r"phô\s+mai", "Phô mai"),
    (r"khử\s+khuẩn|kháng\s+khuẩn|diệt\s+khuẩn", "Kháng khuẩn"),
    (r"hạnh\s+nhân|óc\s+chó", "Hạt dinh dưỡng"),
    (r"cá\s+cơm|40\s+độ\s+đạm|cốt\s+nhĩ", "Cá cơm thượng hạng"),
    (r"tỏi\s+ớt|cay\s+nồng", "Tỏi ớt cay"),
]


def get_gs1_country(digits: str) -> str:
    """Resolve GS1 Member Organization country/region from leading digits."""
    if len(digits) < 3:
        return "Không xác định"
    p3 = int(digits[:3])
    if p3 == 893:
        return "Việt Nam (GS1 Vietnam)"
    if 0 <= p3 <= 139:
        return "Hoa Kỳ & Canada (GS1 US/Canada)"
    if 300 <= p3 <= 379:
        return "Pháp"
    if 400 <= p3 <= 440:
        return "Đức"
    if 450 <= p3 <= 459 or 490 <= p3 <= 499:
        return "Nhật Bản"
    if 460 <= p3 <= 469:
        return "Liên bang Nga"
    if p3 == 471:
        return "Đài Loan"
    if p3 == 489:
        return "Hồng Kông"
    if 500 <= p3 <= 509:
        return "Vương quốc Anh"
    if 690 <= p3 <= 699:
        return "Trung Quốc"
    if p3 == 880:
        return "Hàn Quốc"
    if p3 == 885:
        return "Thái Lan"
    if p3 == 888:
        return "Singapore"
    if p3 == 890:
        return "Ấn Độ"
    if p3 == 899:
        return "Indonesia"
    if 930 <= p3 <= 939:
        return "Úc"
    return f"GS1 Quốc tế (Prefix {digits[:3]})"


def calculate_mod10_check_digit(prefix_digits: str) -> tuple[int, int, list[dict[str, int]]]:
    """
    Compute the GS1 Modulo 10 check digit for a digit string without its check digit.

    Returns (check_digit, total_sum, step_breakdown).
    """
    clean = re.sub(r"\D", "", str(prefix_digits or ""))
    if not clean:
        raise ValueError("Input must contain digits")

    length = len(clean)
    total_sum = 0
    steps: list[dict[str, int]] = []
    for idx, ch in enumerate(clean):
        digit = int(ch)
        pos_from_right = length - idx
        weight = 3 if (pos_from_right % 2 == 1) else 1
        product = digit * weight
        total_sum += product
        steps.append(
            {
                "index": idx + 1,
                "digit": digit,
                "weight": weight,
                "product": product,
            }
        )
    mod_val = total_sum % 10
    check_digit = (10 - mod_val) % 10
    return check_digit, total_sum, steps


def inspect_gs1_number(
    raw_code: str,
    code_type: str = "GTIN",
) -> dict[str, Any]:
    """
    Validate a GS1 identifier (GTIN-8/12/13/14, GLN-13, SSCC-18) using Modulo 10.

    Supports both full codes (with check digit) and prefix-only codes (e.g. 12 digits for GTIN-13).
    """
    digits = re.sub(r"\D", "", str(raw_code or ""))
    kind = code_type.upper().strip()
    valid_lengths = {
        "GTIN": (8, 12, 13, 14),
        "GLN": (13,),
        "SSCC": (18,),
    }.get(kind, (8, 12, 13, 14, 18))

    if not digits:
        return {
            "valid": False,
            "code_type": kind,
            "digits": "",
            "length": 0,
            "country": "Không xác định",
            "check_provided": None,
            "check_expected": None,
            "fixed_code": "",
            "sum_s": 0,
            "mod_10": 0,
            "steps": [],
            "message": f"Mã {kind} bị trống.",
        }

    # Prefix-only calculation mode (1 digit shorter than target length)
    if (kind == "GTIN" and len(digits) in (7, 11, 12)) or (
        kind == "GLN" and len(digits) == 12
    ) or (kind == "SSCC" and len(digits) == 17):
        chk, total_sum, steps = calculate_mod10_check_digit(digits)
        full_code = digits + str(chk)
        country_digits = digits[2:] if (kind == "SSCC" and len(digits) >= 5) else digits
        return {
            "valid": True,
            "mode": "calculated",
            "code_type": kind,
            "digits": full_code,
            "length": len(full_code),
            "country": get_gs1_country(country_digits),
            "check_provided": None,
            "check_expected": chk,
            "fixed_code": full_code,
            "sum_s": total_sum,
            "mod_10": total_sum % 10,
            "steps": steps,
            "message": f"Đã tính Check Digit Modulo 10 = {chk}. Mã {kind} đầy đủ: {full_code}.",
        }

    if len(digits) not in valid_lengths:
        expected_str = "/".join(str(x) for x in valid_lengths)
        return {
            "valid": False,
            "mode": "length_error",
            "code_type": kind,
            "digits": digits,
            "length": len(digits),
            "country": get_gs1_country(digits),
            "check_provided": None,
            "check_expected": None,
            "fixed_code": digits,
            "sum_s": 0,
            "mod_10": 0,
            "steps": [],
            "message": f"Mã {kind} không đúng độ dài chuẩn ({expected_str} số): hiện có {len(digits)} số.",
        }

    prefix = digits[:-1]
    provided_check = int(digits[-1])
    expected_check, total_sum, steps = calculate_mod10_check_digit(prefix)
    fixed_code = prefix + str(expected_check)
    is_valid = provided_check == expected_check
    country_digits = digits[2:] if (kind == "SSCC" and len(digits) == 18) else digits

    if is_valid:
        msg = (
            f"Mã {kind}-{len(digits)} hợp lệ tuyệt đối "
            f"(Tổng S={total_sum}, mod 10={total_sum % 10} -> Check Digit={expected_check})."
        )
    else:
        msg = (
            f"Tổng S={total_sum} mod 10={total_sum % 10} -> Check Digit đúng là {expected_check}, "
            f"mã nhập là {provided_check} (Lỗi Modulo 10)."
        )

    return {
        "valid": is_valid,
        "mode": "validated",
        "code_type": kind,
        "digits": digits,
        "length": len(digits),
        "country": get_gs1_country(country_digits),
        "check_provided": provided_check,
        "check_expected": expected_check,
        "fixed_code": fixed_code,
        "sum_s": total_sum,
        "mod_10": total_sum % 10,
        "steps": steps,
        "message": msg,
    }


def parse_gs1_128(raw_barcode: str) -> dict[str, Any]:
    """
    Parse GS1-128 Application Identifiers from either parenthesized format
    like '(01)08935000102343(10)LOT2026(17)271231(21)SN99823'
    or compact numeric/ASCII strings starting with known fixed-length AIs.
    """
    text = str(raw_barcode or "").strip()
    if not text:
        return {"parsed": False, "raw": text, "ais": {}, "gtin_check": None}

    ais: dict[str, dict[str, Any]] = {}
    ai_labels = {
        "00": "SSCC-18 (Mã kiện Pallet)",
        "01": "GTIN-14 (Mã định danh hàng hóa)",
        "02": "GTIN của hàng chứa bên trong",
        "10": "Batch / Lot Number (Số lô)",
        "11": "Ngày sản xuất (YYMMDD)",
        "17": "Hạn sử dụng (YYMMDD)",
        "21": "Serial Number (Số sê-ri)",
        "30": "Số lượng biến đổi",
        "37": "Số đơn vị trong kiện",
        "414": "GLN (Mã địa điểm vật lý)",
    }

    paren_matches = re.findall(r"\((\d{2,4})\)([^()]+)", text)
    if paren_matches:
        for ai_code, val in paren_matches:
            val_clean = val.strip()
            entry: dict[str, Any] = {
                "ai": ai_code,
                "label": ai_labels.get(ai_code, f"GS1 AI ({ai_code})"),
                "value": val_clean,
            }
            if ai_code in ("01", "02"):
                entry["validation"] = inspect_gs1_number(val_clean, "GTIN")
            elif ai_code == "00":
                entry["validation"] = inspect_gs1_number(val_clean, "SSCC")
            elif ai_code == "414":
                entry["validation"] = inspect_gs1_number(val_clean, "GLN")
            ais[ai_code] = entry
    else:
        # Fallback sequential parsing for compact strings like 010893500010234310LOT01
        idx = 0
        while idx < len(text):
            if text.startswith("00", idx) and idx + 20 <= len(text):
                val = text[idx + 2 : idx + 20]
                ais["00"] = {
                    "ai": "00",
                    "label": ai_labels["00"],
                    "value": val,
                    "validation": inspect_gs1_number(val, "SSCC"),
                }
                idx += 20
            elif text.startswith("01", idx) and idx + 16 <= len(text):
                val = text[idx + 2 : idx + 16]
                ais["01"] = {
                    "ai": "01",
                    "label": ai_labels["01"],
                    "value": val,
                    "validation": inspect_gs1_number(val, "GTIN"),
                }
                idx += 16
            elif text.startswith("17", idx) and idx + 8 <= len(text):
                ais["17"] = {"ai": "17", "label": ai_labels["17"], "value": text[idx + 2 : idx + 8]}
                idx += 8
            elif text.startswith("414", idx) and idx + 16 <= len(text):
                val = text[idx + 3 : idx + 16]
                ais["414"] = {
                    "ai": "414",
                    "label": ai_labels["414"],
                    "value": val,
                    "validation": inspect_gs1_number(val, "GLN"),
                }
                idx += 16
            elif text.startswith("10", idx):
                ais["10"] = {"ai": "10", "label": ai_labels["10"], "value": text[idx + 2 :]}
                break
            elif text.startswith("21", idx):
                ais["21"] = {"ai": "21", "label": ai_labels["21"], "value": text[idx + 2 :]}
                break
            else:
                break

    gtin_check = None
    if "01" in ais and "validation" in ais["01"]:
        gtin_check = ais["01"]["validation"]
    elif "00" in ais and "validation" in ais["00"]:
        gtin_check = ais["00"]["validation"]

    return {
        "parsed": len(ais) > 0,
        "raw": text,
        "ais": ais,
        "gtin_check": gtin_check,
    }


def strip_accents(text: str) -> str:
    """Convert Vietnamese Unicode text to ASCII lowercase for fuzzy matching."""
    nfkd = unicodedata.normalize("NFKD", text)
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    return ascii_str.replace("đ", "d").replace("Đ", "D").lower()


def normalize_description(text: str) -> str:
    """Normalize e-commerce noise tags and warehouse abbreviations."""
    cleaned = str(text or "").strip()
    # Strip e-commerce bracket tags like [CHÍNH HÃNG], [FLASH SALE]
    cleaned = re.sub(r"\[[^\]]+\]", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    lowered = cleaned.lower()
    for pattern, replacement in ABBREVIATION_MAP.items():
        lowered = re.sub(pattern, replacement, lowered)
    return re.sub(r"\s+", " ", lowered).strip()


def extract_attributes(description: str) -> dict[str, Any]:
    """
    Extract 4 canonical GS1 attributes from raw Vietnamese product text:
    Brand, Net Content, Variant/Scent, Packaging.
    """
    raw = str(description or "")
    norm = normalize_description(raw)
    lower_raw = raw.lower()

    # 1. Brand extraction (longest brand first)
    brand = ""
    for candidate in KNOWN_BRANDS:
        pattern = r"(?<!\w)" + re.escape(candidate.lower()) + r"(?!\w)"
        if re.search(pattern, lower_raw) or re.search(pattern, norm):
            brand = candidate
            break

    # 2. Net content / quantity
    vol_match = re.search(
        r"\b(\d+(?:[.,]\d+)?\s*(?:ml|lít|l|kg|g|gr|gam|tờ|cuộn|trang|cái|viên|mm|gsm))\b",
        norm,
        flags=re.IGNORECASE,
    )
    weight = vol_match.group(1).replace(",", ".") if vol_match else ""

    # 3. Variant / scent
    variant = ""
    for pattern, label in VARIANT_KEYWORDS:
        if re.search(pattern, norm, flags=re.IGNORECASE):
            variant = label
            break

    # 4. Packaging
    packaging = ""
    for pattern, label in PACKAGING_PATTERNS:
        m = re.search(pattern, norm, flags=re.IGNORECASE)
        if m:
            packaging = label if label else m.group(0).capitalize()
            break

    missing_fields: list[str] = []
    if not brand:
        missing_fields.append("Brand")
    if not weight:
        missing_fields.append("Net Content")

    attributes_list = [
        {"key": "Thương hiệu", "val": brand or "Chưa rõ"},
        {"key": "Quy cách", "val": weight or "Chưa rõ"},
        {"key": "Biến thể", "val": variant or "Tiêu chuẩn"},
        {"key": "Đóng gói", "val": packaging or "Kiện/Đơn vị"},
    ]

    return {
        "brand": brand,
        "weight": weight,
        "variant": variant,
        "packaging": packaging,
        "attributes": attributes_list,
        "missing_fields": missing_fields,
    }


def get_gpc_hierarchy(gpc_code: str) -> dict[str, str]:
    """Return 4-level GS1 GPC metadata for a Brick code."""
    return GPC_CATALOG.get(str(gpc_code), GPC_CATALOG["10000999"])


def build_gdsn_xml(record: dict[str, Any]) -> str:
    """Build a valid GS1 GDSN 3.5 XML catalogueItemNotification snippet."""
    gtin = escape(str(record.get("gtin") or "8935000102343"))
    sku = escape(str(record.get("sku") or "SKU-00000"))
    gpc = escape(str(record.get("gpcCode") or "10000999"))
    desc = escape(str(record.get("desc") or ""))
    status = escape(str(record.get("status") or "unknown").upper())
    attrs = record.get("attributes") or []
    brand = "N/A"
    net_content = "N/A"
    for a in attrs:
        k = str(a.get("key", "")).lower()
        if "thương hiệu" in k or "brand" in k:
            brand = str(a.get("val", "N/A"))
        elif "quy cách" in k or "trọng lượng" in k or "thể tích" in k or "kl" in k:
            net_content = str(a.get("val", "N/A"))

    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<catalogueItemNotification messageVersionID="3.5">\n'
        "  <tradeItem>\n"
        f"    <gtin>{gtin}</gtin>\n"
        f'    <additionalTradeItemIdentification additionalTradeItemIdentificationTypeCode="SUPPLIER_ASSIGNED">{sku}</additionalTradeItemIdentification>\n'
        f"    <gpcCategoryCode>{gpc}</gpcCategoryCode>\n"
        f"    <tradeItemDescription>{desc}</tradeItemDescription>\n"
        f"    <brandName>{escape(brand)}</brandName>\n"
        f"    <netContent>{escape(net_content)}</netContent>\n"
        f"    <validationStatus>{status}</validationStatus>\n"
        "  </tradeItem>\n"
        "</catalogueItemNotification>"
    )


def build_epcis_jsonld(record: dict[str, Any]) -> dict[str, Any]:
    """Build a GS1 EPCIS 2.0 JSON-LD ObjectEvent payload following 5W1H."""
    gtin = re.sub(r"\D", "", str(record.get("gtin") or "8935000102343"))
    sku_digits = re.sub(r"\D", "", str(record.get("sku") or "00001")) or "00001"
    sgtin = record.get("sgtin") or (
        f"urn:epc:id:sgtin:{gtin[:7]}.{gtin[7:12]}.{sku_digits}"
        if len(gtin) >= 12
        else f"urn:epc:id:sgtin:8935000.010234.{sku_digits}"
    )
    gln = str(record.get("gln") or "8934567000018")
    sscc = str(record.get("sscc") or "")
    event_time = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    payload: dict[str, Any] = {
        "@context": [
            "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld"
        ],
        "type": "ObjectEvent",
        "action": "OBSERVE",
        "bizStep": "receiving",
        "disposition": "conformant" if record.get("status") in ("valid", "manual") else "non_conformant_quarantine",
        "epcList": [sgtin],
        "eventTime": event_time,
        "eventTimeZoneOffset": "+07:00",
        "readPoint": {"id": f"urn:epc:id:sgln:{gln[:7]}.{gln[7:12]}.Gate01"},
        "bizLocation": {"id": f"urn:epc:id:sgln:{gln[:7]}.{gln[7:12]}.0"},
        "ilmd": {
            "internalSku": record.get("sku"),
            "gpcCategoryCode": record.get("gpcCode"),
            "gpcCategoryName": record.get("gpcName"),
            "confidenceScore": record.get("confidence"),
            "validationStatus": record.get("statusText"),
        },
    }
    if sscc:
        payload["parentID"] = f"urn:epc:id:sscc:{sscc[:7]}.{sscc[7:]}"
    return payload
