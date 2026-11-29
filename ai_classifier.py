"""
Hybrid AI Classification & Active Learning Pipeline for GS1 Logistics Data.

Combines:
1. Deterministic GS1 Rule Engine (Modulo 10 Checksum, duplicate GTIN detection)
2. Active Learning Override Lookup (persisted human-verified mappings)
3. Scikit-learn NLP Pipeline (Word + Char-ngram TF-IDF + Random Forest Classifier)
   with vectorized batch inference for fast execution even on 512MB Render Free Tier.
"""

from __future__ import annotations

import logging
import os
import re
import time
from typing import Any

import numpy as np
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import FeatureUnion

from gs1_engine import (
    GPC_CATALOG,
    extract_attributes,
    get_gpc_hierarchy,
    inspect_gs1_number,
    normalize_description,
    strip_accents,
)

logger = logging.getLogger("gs1_logiai.classifier")

CONFIDENCE_THRESHOLD = 85

# Curated multi-domain Vietnamese FMCG & Logistics training seed corpus
SEED_TRAINING_SAMPLES: list[tuple[str, str]] = [
    # 10000027 - Dairy
    ("Sữa tươi tiệt trùng Vinamilk ít đường 1L hộp giấy", "10000027"),
    ("Sữa tươi tiệt trùng TH True Milk có đường 180ml lốc 4 hộp", "10000027"),
    ("Sữa tươi thanh trùng Dalatmilk nguyên chất 900ml chai nhựa", "10000027"),
    ("Sữa chua uống men sống Cô Gái Hà Lan hương dâu 130ml lốc 4 chai", "10000027"),
    ("Thức uống lúa mạch dinh dưỡng Milo 180ml hộp giấy", "10000027"),
    ("Sữa hạt óc chó hạnh nhân Nutifood 1L hộp giấy", "10000027"),
    ("Sữa dinh dưỡng Mộc Châu vị socola 220ml bịch", "10000027"),
    ("Sữa đặc có đường Ông Thọ Vinamilk 380g lon", "10000027"),
    ("Sữa bột dinh dưỡng trẻ em Nutifood 900g hộp thiếc", "10000027"),
    ("Sữa tươi không đường 110ml thùng 48 hộp", "10000027"),
    # 10000155 - Noodles & Grains
    ("Mì tôm chua cay Hảo Hảo 75g gói", "10000155"),
    ("Mì trộn xốt Spaghetti Omachi 90g khay", "10000155"),
    ("Phở bò ăn liền gia truyền Đệ Nhất 65g gói", "10000155"),
    ("Hủ tiếu Nam Vang sườn heo Cung Đình 70g tô", "10000155"),
    ("Miến sườn heo măng chua Kokomi 55g gói", "10000155"),
    ("Mì không chiên dinh dưỡng Ba Miền 80g gói", "10000155"),
    ("Mì ăn liền Miliket tôm chua cay 75g thùng 30 gói", "10000155"),
    ("Bún riêu cua ăn liền Vifon 75g ly", "10000155"),
    ("Mì trộn tương đen Indomie bò sốt vang 85g gói đơn", "10000155"),
    ("Cháo thịt bằm ăn liền gói 50g lốc 5 gói", "10000155"),
    # 10000421 - Household Cleaning & Detergents
    ("Nước rửa chén Sunlight hương chanh tươi 750g chai", "10000421"),
    ("Nước rửa chén LIX tinh dầu quế và gừng 1.5kg chai", "10000421"),
    ("Nước rửa chén Mỹ Hảo chiết xuất chanh 3.6kg can", "10000421"),
    ("Bột giặt OMO ngát hương hoa nắng 3kg túi", "10000421"),
    ("Nước giặt xả chuyên dụng cửa trước Ariel 3.2kg can", "10000421"),
    ("Nước lau sàn Sunlight hương sả chanh khử khuẩn 1kg chai", "10000421"),
    ("Nước tẩy bồn cầu và nhà tắm diệt khuẩn Vim 900ml chai cong", "10000421"),
    ("Nước giặt Aba khử mùi ẩm mốc 3.6kg túi có vòi", "10000421"),
    ("Nước xả vải Comfort hương hoa ban mai 3.8L can", "10000421"),
    ("Nước lau kính Gift sạch bóng 580ml chai xịt", "10000421"),
    ("Nước giặt Surf hương lavender 3.6kg túi", "10000421"),
    ("Tẩy bồn cầu Duck diệt khuẩn 500ml chai", "10000421"),
    # 10000350 - Beverages & Bottled Water
    ("Nước khoáng thiên nhiên tinh khiết Lavie 500ml chai nhựa", "10000350"),
    ("Nước uống đóng chai Aquafina 350ml thùng 24 chai", "10000350"),
    ("Nước ngọt có ga vị Cola Pepsi 330ml lon nhôm", "10000350"),
    ("Nước ngọt có gas Coca-Cola nguyên bản 1.5L chai nhựa", "10000350"),
    ("Trà xanh hương chanh thanh mát Trà Xanh 0 Độ 455ml chai", "10000350"),
    ("Nước tăng lực nhân sâm Red Bull 250ml lon", "10000350"),
    ("Nước tăng lực Sting vị dâu đỏ 330ml lốc 6 chai", "10000350"),
    ("Nước ép cam ép tép thật Twister 1L hộp giấy", "10000350"),
    ("Nước điện giải bù khoáng vận động Revive 500ml chai nhựa", "10000350"),
    ("Nước khoáng thiên nhiên Dasani Vĩnh Hảo 5L bình", "10000350"),
    ("Trà Ô Long TEA+ Plus vị đào 455ml chai PET", "10000350"),
    ("Nước ngọt 7Up Mirinda vị chanh C2 390ml chai", "10000350"),
    ("Nước giải khát Pepsi Trà Xanh 0 Độ hương vị cam ép dâu đỏ 330ml lốc", "10000350"),
    # 10000288 - Seasonings, Sauces & Cooking Oil
    ("Nước mắm cá cơm thượng hạng Chinsu 500ml chai thủy tinh", "10000288"),
    ("Nước mắm Phú Quốc Nam Ngư truyền thống 40 độ đạm 750ml chai nhựa", "10000288"),
    ("Nước tương đậu nành thanh vị Maggi 700ml chai nhựa", "10000288"),
    ("Dầu ăn thực vật cao cấp Simply 1L chai nhựa", "10000288"),
    ("Dầu ăn thực vật Neptune Meizan Tường An 2L can", "10000288"),
    ("Hạt nêm thịt thăn xương ống Knorr 900g gói", "10000288"),
    ("Tương ớt cay nồng đậm đà Cholimex 500g chai", "10000288"),
    ("Bột ngọt mì chính tinh khiết Ajinomoto 454g gói", "10000288"),
    ("Nước mắm Hưng Thịnh cốt nhĩ đặc biệt hương vị biển xanh 650ml chai", "10000288"),
    ("Tương cà gia vị nước chấm 250ml chai nhựa", "10000288"),
    # 10000502 - Biscuits, Snacks & Confectionery
    ("Bánh Chocopie đậm vị ca cao Orion 360g hộp", "10000502"),
    ("Snack khoai tây chiên vị tảo biển Lay's 95g lon", "10000502"),
    ("Bánh quy bơ sữa giòn tan Kinh Đô Cosy 320g hộp thiếc", "10000502"),
    ("Bánh bông lan nhân kem trứng Custas 288g hộp", "10000502"),
    ("Kẹo dẻo hương trái cây tự nhiên Oishi 100g gói", "10000502"),
    ("Bánh xốp nhân kem Gery phô mai 250g hộp giấy", "10000502"),
    ("Snack Poca vị bắp ngọt 54g gói", "10000502"),
    ("Kẹo mềm trái cây Chupa Chups 120g gói lớn", "10000502"),
    # 10000615 - Personal Care
    ("Dầu gội đầu sạch gàu bạc hà mát lạnh Clear 650g chai vòi", "10000615"),
    ("Sữa tắm dưỡng ẩm thơm ngát hương hoa Enchanteur 850g chai vòi", "10000615"),
    ("Kem đánh răng bảo vệ toàn diện ngừa sâu răng Colgate P/S 200g tuýp", "10000615"),
    ("Xà bông cục kháng khuẩn bảo vệ vượt trội Lifebuoy 125g cục", "10000615"),
    ("Sữa rửa mặt ngăn ngừa mụn sáng da Biore 100g tuýp", "10000615"),
    ("Dầu gội đầu ngăn rụng tóc Pantene Sunsilk 650g chai", "10000615"),
    ("Dầu gội hương nước hoa nam Romano X-Men 650g chai", "10000615"),
    ("Dầu gội trị gàu Head & Shoulders 850g chai vòi", "10000615"),
    ("Sữa tắm dưỡng thể Dove mềm mịn 500g chai", "10000615"),
    # 10000780 - Stationery & Consumer Paper
    ("Khăn giấy lụa rút 2 lớp siêu mềm Pulppy 180 tờ hộp", "10000780"),
    ("Giấy vệ sinh cuộn có lõi 3 lớp cao cấp Bless You 10 cuộn bịch", "10000780"),
    ("Khăn ướt kháng khuẩn tinh chất trà xanh E'mos 100 tờ gói có nắp", "10000780"),
    ("Bút bi mực xanh nét trơn êm Thiên Long 0.5mm hộp 20 cây", "10000780"),
    ("Tập vở học sinh 96 trang kẻ ngang Hồng Hà Bến Nghé lốc 10 quyển", "10000780"),
    ("Giấy in văn phòng Double A trắng sáng 80gsm ram 500 tờ", "10000780"),
    ("Giấy vệ sinh An An Paseo 12 cuộn lốc", "10000780"),
    ("Tập vở Campus 200 trang lốc 10 quyển", "10000780"),
]


class HybridGS1Classifier:
    """
    Hybrid GS1 Classifier combining TF-IDF (word + char_wb n-grams) + Random Forest
    with deterministic GS1 Rule Engine checks and SQLite Active Learning overrides.
    """

    def __init__(self) -> None:
        self.vectorizer = FeatureUnion(
            [
                (
                    "word_tfidf",
                    TfidfVectorizer(
                        ngram_range=(1, 2),
                        min_df=1,
                        sublinear_tf=True,
                    ),
                ),
                (
                    "char_tfidf",
                    TfidfVectorizer(
                        analyzer="char_wb",
                        ngram_range=(3, 5),
                        max_features=1500,
                        min_df=1,
                        sublinear_tf=True,
                    ),
                ),
            ]
        )
        self.model = self._build_ensemble()
        self.classes_: list[str] = []
        self.overrides: dict[str, dict[str, str]] = {}
        self.learned_samples: list[tuple[str, str]] = []
        self.benchmark_metrics: dict[str, Any] = {}
        self.train(extra_samples=[], compute_benchmark=True)

    @staticmethod
    def _build_ensemble() -> VotingClassifier:
        return VotingClassifier(
            estimators=[
                (
                    "rf",
                    RandomForestClassifier(
                        n_estimators=100,
                        max_depth=18,
                        random_state=42,
                        n_jobs=1,
                    ),
                ),
                (
                    "mlp",
                    MLPClassifier(
                        hidden_layer_sizes=(48,),
                        max_iter=500,
                        tol=1e-3,
                        random_state=42,
                    ),
                ),
            ],
            voting="soft",
            weights=[0.2, 0.8],
        )

    @staticmethod
    def _prep_text(text: str) -> str:
        norm = normalize_description(text)
        ascii_norm = strip_accents(norm)
        # Combining accented and unaccented tokens makes TF-IDF robust to missing Vietnamese diacritics
        return f"{norm} {ascii_norm}".strip()

    def set_overrides(self, overrides: dict[str, dict[str, str]]) -> None:
        """Load persisted Active Learning overrides from SQLite."""
        self.overrides = overrides
        extra = [(v["raw_text"], v["gpc_code"]) for v in overrides.values() if v.get("raw_text") and v.get("gpc_code")]
        if extra != self.learned_samples:
            self.train(extra_samples=extra, compute_benchmark=False)

    def train(
        self,
        extra_samples: list[tuple[str, str]] | None = None,
        compute_benchmark: bool = False,
    ) -> dict[str, Any]:
        """Train Hybrid RF + MLP classifier on seed corpus + Active Learning samples."""
        if extra_samples is not None:
            self.learned_samples = list(extra_samples)

        samples = list(SEED_TRAINING_SAMPLES)
        augmented = samples * 3
        for desc, code in self.learned_samples:
            if code in GPC_CATALOG and code != "10000999":
                augmented.extend([(desc, code)] * 5)

        texts = [self._prep_text(t) for t, _ in augmented]
        labels = [lbl for _, lbl in augmented]

        X_all = self.vectorizer.fit_transform(texts)
        y_all = np.array(labels)

        if compute_benchmark or not self.benchmark_metrics:
            X_tr, X_te, y_tr, y_te = train_test_split(
                X_all, y_all, test_size=0.25, random_state=42, stratify=y_all
            )
            eval_model = self._build_ensemble()
            eval_model.fit(X_tr, y_tr)
            t0 = time.perf_counter()
            y_pred = eval_model.predict(X_te)
            elapsed_ms = (time.perf_counter() - t0) * 1000

            self.benchmark_metrics = {
                "accuracy": round(float(accuracy_score(y_te, y_pred) * 100), 1),
                "precision": round(float(precision_score(y_te, y_pred, average="weighted", zero_division=0) * 100), 1),
                "recall": round(float(recall_score(y_te, y_pred, average="weighted", zero_division=0) * 100), 1),
                "f1_score": round(float(f1_score(y_te, y_pred, average="weighted", zero_division=0) * 100), 1),
                "latency_ms_per_sku": round(elapsed_ms / max(1, len(y_te)), 2),
                "training_samples": len(texts),
                "active_learning_samples": len(self.learned_samples),
            }
        else:
            self.benchmark_metrics["active_learning_samples"] = len(self.learned_samples)

        self.model = self._build_ensemble()
        self.model.fit(X_all, y_all)
        self.classes_ = [str(c) for c in self.model.classes_]
        return self.benchmark_metrics

    def _calibrate_confidence(self, raw_prob: float, norm_desc: str, gpc_code: str) -> int:
        """
        Convert Hybrid RF + MLP soft voting probability into calibrated 0-100 score.
        Penalizes out-of-vocabulary / ambiguous inputs so unknown items stay below 85%.
        """
        word_vec = self.vectorizer.transformer_list[0][1]
        tokens = set(re.findall(r"\w+", self._prep_text(norm_desc)))
        known_tokens = sum(1 for tok in tokens if tok in word_vec.vocabulary_)

        if known_tokens <= 2 or raw_prob < 0.45:
            return max(20, min(68, int(round(raw_prob * 110))))

        # Smooth scaling: >= 0.78 ensemble prob with strong domain vocab maps to >= 85%
        scaled = 72 + (raw_prob - 0.60) / 0.40 * 27
        return int(max(30, min(99, round(scaled))))

    def classify_batch(
        self,
        raw_rows: list[dict[str, Any]],
        column_map: dict[str, str] | None = None,
        standard_target: str = "GPC",
    ) -> tuple[list[dict[str, Any]], dict[str, Any]]:
        """
        Execute the 3-stage Hybrid GS1 pipeline over a batch of raw rows:
        1. Column mapping + text normalization + NER attribute extraction
        2. Deterministic Rule Engine (Modulo 10 GTIN/GLN/SSCC + Duplicate GTIN detection)
        3. Active Learning overrides + vectorized TF-IDF/Random Forest classification
        """
        t_start = time.perf_counter()
        cmap = column_map or {}
        desc_col = cmap.get("desc", "")
        sku_col = cmap.get("sku", "")
        gtin_col = cmap.get("gtin", "")
        legacy_col = cmap.get("legacy", "")

        extracted_inputs: list[dict[str, Any]] = []
        prep_texts: list[str] = []

        for idx, row in enumerate(raw_rows, start=1):
            vals = list(row.values())
            desc = str(
                (row.get(desc_col) if desc_col else None)
                or row.get("ten_san_pham_tho")
                or row.get("ten_hang_hoa_tho")
                or row.get("ten_san_pham_nguon")
                or row.get("ten_sp")
                or row.get("desc")
                or (vals[1] if len(vals) > 1 else "Sản phẩm chưa rõ mô tả")
            ).strip()

            sku = str(
                (row.get(sku_col) if sku_col else None)
                or row.get("ma_noi_bo")
                or row.get("ma_sku_noi_bo")
                or row.get("ma_sku_seller")
                or row.get("ma_don_nhap_wms")
                or row.get("sku")
                or (vals[0] if vals else f"INBOUND-{idx:05d}")
            ).strip()

            raw_gtin = str(
                (row.get(gtin_col) if gtin_col else None)
                or row.get("ma_vach_gtin")
                or row.get("ma_gtin_13")
                or row.get("gtin")
                or ""
            ).strip()

            legacy_cat = str(
                (row.get(legacy_col) if legacy_col else None)
                or row.get("danh_muc_cu_erp")
                or row.get("nhom_legacy_cu")
                or row.get("danh_muc_san_ecomm")
                or row.get("legacyCat")
                or ""
            ).strip()

            gln = str(row.get("ma_gln_kho") or row.get("kho_gln_nhan") or "").strip()
            sscc = str(row.get("ma_sscc_pallet") or "").strip()

            norm_desc = normalize_description(desc)
            extracted_inputs.append(
                {
                    "sku": sku or f"INBOUND-{idx:05d}",
                    "desc": desc,
                    "norm_desc": norm_desc,
                    "gtin": raw_gtin,
                    "legacy_cat": legacy_cat,
                    "gln": gln,
                    "sscc": sscc,
                }
            )
            prep_texts.append(self._prep_text(desc))

        # Vectorized ML prediction for the entire batch
        if prep_texts:
            X_batch = self.vectorizer.transform(prep_texts)
            probs_matrix = self.model.predict_proba(X_batch)
            best_indices = np.argmax(probs_matrix, axis=1)
        else:
            probs_matrix = np.empty((0, 0))
            best_indices = np.array([])

        # Track seen GTINs to detect implicit duplicates (different desc sharing same GTIN)
        seen_gtins: dict[str, tuple[str, str]] = {}
        results: list[dict[str, Any]] = []

        for idx, item_in in enumerate(extracted_inputs):
            sku = item_in["sku"]
            desc = item_in["desc"]
            norm_desc = item_in["norm_desc"]
            raw_gtin = item_in["gtin"]
            legacy_cat = item_in["legacy_cat"]

            # Stage 1: NER Attributes
            attr_info = extract_attributes(desc)

            # Stage 2: Deterministic GS1 Rule Engine
            gtin_digits = re.sub(r"\D", "", raw_gtin)
            gtin_check = inspect_gs1_number(raw_gtin, "GTIN") if raw_gtin else None
            gln_check = inspect_gs1_number(item_in["gln"], "GLN") if item_in["gln"] else None
            sscc_check = inspect_gs1_number(item_in["sscc"], "SSCC") if item_in["sscc"] else None

            # Stage 3: Active Learning Override Check -> else ML Prediction
            override_hit = self.overrides.get(norm_desc) or self.overrides.get(desc.lower().strip())
            if override_hit:
                gpc_code = override_hit["gpc_code"]
                gpc_meta = get_gpc_hierarchy(gpc_code)
                gpc_name = gpc_meta["name"]
                confidence = 99
                source_tag = "Active Learning"
            else:
                pred_idx = int(best_indices[idx])
                gpc_code = self.classes_[pred_idx]
                raw_prob = float(probs_matrix[idx, pred_idx])
                confidence = self._calibrate_confidence(raw_prob, norm_desc, gpc_code)
                if confidence < 50:
                    gpc_code = "10000999"
                gpc_meta = get_gpc_hierarchy(gpc_code)
                gpc_name = gpc_meta["name"]
                source_tag = "Hybrid RF"

            status = "valid"
            status_text = "Khớp chuẩn"
            error_reason = ""

            # Rule priority 1: GTIN Checksum failure
            if gtin_check is not None and not gtin_check["valid"]:
                status = "error"
                status_text = "Lỗi Checksum GTIN"
                confidence = 0
                error_reason = gtin_check["message"]
            elif standard_target == "GLN" and gln_check is not None and not gln_check["valid"]:
                status = "error"
                status_text = "Lỗi Định Dạng GLN"
                confidence = 0
                error_reason = gln_check["message"]
            elif standard_target == "SSCC" and sscc_check is not None and not sscc_check["valid"]:
                status = "error"
                status_text = "Lỗi Định Dạng SSCC"
                confidence = 0
                error_reason = sscc_check["message"]
            # Rule priority 2: Duplicate GTIN detection
            elif gtin_digits and gtin_digits in seen_gtins:
                prev_sku, prev_norm = seen_gtins[gtin_digits]
                if prev_norm != norm_desc or prev_sku != sku:
                    status = "warning"
                    status_text = "Cảnh báo trùng lặp"
                    confidence = min(confidence, 74)
                    error_reason = f"Trùng mã GTIN {gtin_digits} với bản ghi {prev_sku} (Cần khử trùng lặp MDG)"
            # Rule priority 3: Active Learning already verified
            elif override_hit:
                status = "manual"
                status_text = "Đã học từ Active Learning"
                confidence = 99
            # Rule priority 4: Low ML confidence (<85%)
            elif confidence < CONFIDENCE_THRESHOLD:
                status = "warning"
                status_text = "Cảnh báo sai nhóm"
                error_reason = (
                    f"Độ tin cậy AI đạt {confidence}% (< {CONFIDENCE_THRESHOLD}%), "
                    "cần chuyên viên thẩm định (Human-in-the-Loop)."
                )
            # Rule priority 5: Missing mandatory GS1 attributes (Brand or Net Content)
            elif attr_info["missing_fields"]:
                status = "warning"
                status_text = "Cảnh báo thiếu thuộc tính"
                confidence = min(confidence, 72)
                missing_str = ", ".join(attr_info["missing_fields"])
                error_reason = f"Thiếu thuộc tính bắt buộc GS1 ({missing_str}) trong mô tả gốc."

            if gtin_digits and gtin_digits not in seen_gtins:
                seen_gtins[gtin_digits] = (sku, norm_desc)

            results.append(
                {
                    "sku": sku,
                    "gtin": raw_gtin or "",
                    "desc": desc,
                    "gpcCode": gpc_code,
                    "gpcName": gpc_name,
                    "legacyCat": legacy_cat,
                    "gln": item_in["gln"],
                    "sscc": item_in["sscc"],
                    "attributes": attr_info["attributes"],
                    "confidence": confidence,
                    "status": status,
                    "statusText": status_text,
                    "errorReason": error_reason,
                    "source": source_tag,
                }
            )

        elapsed_total_ms = (time.perf_counter() - t_start) * 1000
        per_sku_ms = round(elapsed_total_ms / max(1, len(results)), 3)
        stats = {
            "total": len(results),
            "elapsed_ms": round(elapsed_total_ms, 1),
            "ms_per_sku": per_sku_ms,
            "valid": sum(1 for r in results if r["status"] == "valid"),
            "warning": sum(1 for r in results if r["status"] == "warning"),
            "error": sum(1 for r in results if r["status"] == "error"),
            "manual": sum(1 for r in results if r["status"] == "manual"),
        }
        return results, stats
