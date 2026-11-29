# -*- coding: utf-8 -*-
import re

with open(r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update Header Badges
old_header_actions = """      <!-- Action Buttons & Badges -->
      <div class="flex items-center gap-3">

        </div>"""

new_header_actions = """      <!-- Action Buttons & Badges (Excel & PDF Alignment) -->
      <div class="flex flex-wrap items-center gap-2.5">
        <span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-amber-50 text-amber-900 border border-amber-200 hidden sm:inline-flex items-center gap-1.5">
          <i class="fa-solid fa-file-powerpoint text-amber-600"></i> Hướng 1: Poster (CLO2, CLO3, CLO5)
        </span>
        <span class="px-2.5 py-1 rounded-lg text-xs font-bold bg-blue-50 text-gs1-navy border border-blue-200 hidden sm:inline-flex items-center gap-1.5">
          <i class="fa-solid fa-globe text-blue-600"></i> Hướng 2: Website (CLO2, CLO3, CLO4, CLO5)
        </span>
        <a href="poster.html" target="_blank" class="px-3 py-1.5 rounded-xl bg-orange-600 hover:bg-orange-500 text-white text-xs font-bold transition flex items-center gap-1.5 shadow-sm">
          <i class="fa-solid fa-file-image"></i> Xem Poster A0
        </a>
        <a href="GS1_AI_Logistics_Presentation.pptx" download class="px-3 py-1.5 rounded-xl bg-gs1-navy hover:bg-blue-900 text-white text-xs font-bold transition flex items-center gap-1.5 shadow-sm">
          <i class="fa-solid fa-download"></i> Tải PPTX (22 Trang)
        </a>
      </div>"""

if old_header_actions in html:
    html = html.replace(old_header_actions, new_header_actions)

# 2. Update Sidebar Navigation
old_sidebar_nav = """        <!-- Mở rộng chuyên đề học thuật từ PPTX -->
       """

new_sidebar_nav = """        <!-- Phân hệ nâng cao & Bổ sung từ PDF bài giảng GS1 -->
        <div>
          <div class="text-[11px] font-bold text-slate-400 uppercase tracking-wider px-3 mb-2">Chuyên Đề & Báo Cáo</div>
          <nav class="space-y-1">
            <button onclick="switchTab('dedupSim')" id="nav-dedupSim" class="w-full flex items-center justify-between px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <div class="flex items-center gap-2.5">
                <i class="fa-solid fa-filter-circle-dollar text-emerald-600 w-4 text-center"></i>
                <span>5. Lọc Trùng Quét (PDF)</span>
              </div>
              <span class="px-1.5 py-0.5 rounded text-[9px] font-mono font-bold bg-emerald-100 text-emerald-700">5W1H</span>
            </button>
            <button onclick="switchTab('slidesTab')" id="nav-slidesTab" class="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <i class="fa-solid fa-presentation-screen text-orange-500 w-4 text-center"></i>
              <span>6. Slide 22 Trang</span>
            </button>
            <button onclick="switchTab('posterTab')" id="nav-posterTab" class="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <i class="fa-solid fa-scroll text-purple-600 w-4 text-center"></i>
              <span>7. Poster Khoa Học A0</span>
            </button>
            <button onclick="switchTab('teamTab')" id="nav-teamTab" class="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <i class="fa-solid fa-users text-blue-600 w-4 text-center"></i>
              <span>8. Phân Công 6 Thành Viên</span>
            </button>
            <button onclick="switchTab('architectureTab')" id="nav-architectureTab" class="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <i class="fa-solid fa-microchip text-indigo-600 w-4 text-center"></i>
              <span>9. Kiến Trúc AI & Modulo 10</span>
            </button>
            <button onclick="switchTab('journeyTab')" id="nav-journeyTab" class="w-full flex items-center gap-2.5 px-3 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition text-left">
              <i class="fa-solid fa-route text-amber-500 w-4 text-center"></i>
              <span>10. Hành Trình 5 Mắt Xích</span>
            </button>
          </nav>
        </div>"""

if old_sidebar_nav in html:
    html = html.replace(old_sidebar_nav, new_sidebar_nav)

# 3. Add Section tab-dedupSim (Interactive Event Stream Deduplication Simulator)
dedup_section_html = """      <!-- ==================== TAB 5: MÔ PHỎNG LỌC TRÙNG SỰ KIỆN QUÉT & EPCIS 2.0 (PDF TRANG 7-9) ==================== -->
      <section id="tab-dedupSim" class="hidden space-y-6">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-100 text-emerald-800">PDF Trang 7 & 8</span>
              <h2 class="text-xl font-bold text-slate-800">Mô Phỏng Lọc Trùng Quét & Sự Kiện Truy Xuất EPCIS 2.0 (5W1H)</h2>
            </div>
            <p class="text-xs text-slate-500 max-w-2xl">
              Chứng minh nguyên lý cốt lõi: <em>"Dữ liệu thô từ Reader quét nhiều lần &ne; Nhập hàng nhiều lần"</em>. Hệ thống middleware tự động gộp các xung quét thô và phát hành sự kiện quản lý duy nhất.
            </p>
          </div>
          <button onclick="runDeduplicationSimulation()" id="btnRunDedup" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 text-white text-xs font-bold shadow-md transition flex items-center gap-2">
            <i class="fa-solid fa-play"></i> Bắt Đầu Quét Thử Tại Gate_01
          </button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <!-- Col 6: Raw Readings Stream -->
          <div class="lg:col-span-6 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <div class="flex items-center gap-2">
                <span class="w-7 h-7 rounded-lg bg-orange-100 text-gs1-orange flex items-center justify-center font-bold text-xs">5.1</span>
                <h3 class="text-sm font-bold text-slate-800">Luồng Bản Ghi Đọc Thô (Raw RF/Barcode Readings)</h3>
              </div>
              <span class="text-[10px] font-mono text-slate-400">Sensor Stream</span>
            </div>
            <div class="p-3 bg-slate-900 text-slate-200 rounded-xl font-mono text-xs space-y-2 h-64 overflow-y-auto custom-scrollbar" id="raw-stream-display">
              <div class="text-slate-500">// Nhấn "Bắt Đầu Quét Thử" để mô phỏng luồng đọc quét tại cửa kho Gate_01...</div>
            </div>
            <div class="text-[11px] text-slate-500 flex items-center gap-2">
              <i class="fa-solid fa-info-circle text-blue-500"></i>
              <span>Đầu đọc RFID tại cửa xuất/nhập ghi nhận 4 xung sóng liên tục khi pallet di chuyển qua.</span>
            </div>
          </div>

          <!-- Col 6: Consolidated EPCIS Event -->
          <div class="lg:col-span-6 bg-white p-6 rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex items-center justify-between pb-3 border-b border-slate-100">
              <div class="flex items-center gap-2">
                <span class="w-7 h-7 rounded-lg bg-emerald-100 text-emerald-800 flex items-center justify-center font-bold text-xs">5.2</span>
                <h3 class="text-sm font-bold text-slate-800">Sự Kiện Sau Xử Lý EPCIS 2.0 (5W1H Formatted)</h3>
              </div>
              <span class="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">1 Duy Nhất</span>
            </div>
            <div class="p-3 bg-slate-900 text-emerald-400 rounded-xl font-mono text-xs h-64 overflow-y-auto custom-scrollbar leading-relaxed" id="consolidated-event-display">
              <div class="text-slate-500">// Middleware sẽ hiển thị sự kiện EPCIS 2.0 JSON-LD đã lọc trùng tại đây...</div>
            </div>
            <div class="text-[11px] text-emerald-700 font-bold flex items-center gap-2">
              <i class="fa-solid fa-circle-check text-emerald-500"></i>
              <span>Duplicate Reduction: 100%. Tránh tạo 4 đơn nhập kho ảo trong hệ thống WMS!</span>
            </div>
          </div>
        </div>
      </section>
"""

# Insert tab-dedupSim right before section tab-teamTab
if '<section id="tab-teamTab"' in html and '<section id="tab-dedupSim"' not in html:
    html = html.replace('<section id="tab-teamTab"', dedup_section_html + '\n      <section id="tab-teamTab"')

# 4. Update Tab Analytics KPIs Cards to show all 6 metrics
old_analytics_kpi_cards = """        <!-- 4 KPI CARDS (SLIDE 16) -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
            <div class="flex justify-between items-start mb-2">
              <span class="text-xs font-bold text-slate-400 uppercase tracking-wider">F1-Score Đạt Được</span>
              <span class="w-8 h-8 rounded-lg bg-blue-100 text-gs1-blue flex items-center justify-center text-sm">
                <i class="fa-solid fa-bullseye"></i>
              </span>
            </div>
            <div class="text-2xl font-black text-slate-800 font-mono" id="kpi-f1">97.1%</div>
            <div class="text-[11px] text-emerald-600 font-semibold mt-1 flex items-center gap-1">
              <i class="fa-solid fa-arrow-trend-up"></i> Mô hình lai PhoBERT + RF
            </div>
            <div class="text-[10px] text-slate-400 mt-2">Tăng từ 94.2% lên 97.1% sau Active Learning</div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
            <div class="flex justify-between items-start mb-2">
              <span class="text-xs font-bold text-slate-400 uppercase tracking-wider">Tỷ Lệ Phát Hiện Lỗi</span>
              <span class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-600 flex items-center justify-center text-sm">
                <i class="fa-solid fa-magnifying-glass-chart"></i>
              </span>
            </div>
            <div class="text-2xl font-black text-emerald-600 font-mono">98.4%</div>
            <div class="text-[11px] text-slate-600 font-semibold mt-1">
              Mã sai check digit & trùng ngầm
            </div>
            <div class="text-[10px] text-slate-400 mt-2">Dựa trên mẫu 1,248 SKU thực tế</div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
            <div class="flex justify-between items-start mb-2">
              <span class="text-xs font-bold text-slate-400 uppercase tracking-wider">Giảm Thao Tác Thủ Công</span>
              <span class="w-8 h-8 rounded-lg bg-orange-100 text-gs1-orange flex items-center justify-center text-sm">
                <i class="fa-solid fa-hand-sparkles"></i>
              </span>
            </div>
            <div class="text-2xl font-black text-gs1-orange font-mono" id="kpi-automation">88.5%</div>
            <div class="text-[11px] text-emerald-600 font-semibold mt-1">
              1,104 / 1,248 tự động duyệt
            </div>
            <div class="text-[10px] text-slate-400 mt-2">Chỉ 11.5% cần con người rà soát</div>
          </div>

          <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-sm">
            <div class="flex justify-between items-start mb-2">
              <span class="text-xs font-bold text-slate-400 uppercase tracking-wider">Tốc Độ Xử Lý / SKU</span>
              <span class="w-8 h-8 rounded-lg bg-purple-100 text-purple-600 flex items-center justify-center text-sm">
                <i class="fa-solid fa-gauge-high"></i>
              </span>
            </div>
            <div class="text-2xl font-black text-purple-600 font-mono">12 ms</div>
            <div class="text-[11px] text-blue-600 font-semibold mt-1">
              Đáp ứng API realtime kho bãi
            </div>
            <div class="text-[10px] text-slate-400 mt-2">Xử lý 1,248 SKU trong 1.4 giây</div>
          </div>
        </div>"""

new_analytics_kpi_cards = """        <!-- BỘ CHỈ SỐ TOÀN DIỆN (ĐỐI CHIẾU EXCEL & PDF TRANG 13) -->
        <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">Accuracy</span>
            <div class="text-xl font-black text-blue-700 font-mono">96.8%</div>
            <div class="text-[10px] text-slate-500 mt-1 font-semibold">Excel Hướng 2</div>
          </div>
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">F1-Score</span>
            <div class="text-xl font-black text-gs1-navy font-mono" id="kpi-f1">97.1%</div>
            <div class="text-[10px] text-emerald-600 mt-1 font-semibold">PhoBERT + MLP/RF</div>
          </div>
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">Precision</span>
            <div class="text-xl font-black text-emerald-600 font-mono">98.2%</div>
            <div class="text-[10px] text-slate-500 mt-1 font-semibold">Excel Hướng 1</div>
          </div>
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">Recall</span>
            <div class="text-xl font-black text-purple-600 font-mono">96.1%</div>
            <div class="text-[10px] text-slate-500 mt-1 font-semibold">Excel Hướng 1</div>
          </div>
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">Giảm Thủ Công</span>
            <div class="text-xl font-black text-gs1-orange font-mono" id="kpi-automation">88.5%</div>
            <div class="text-[10px] text-slate-500 mt-1 font-semibold">1,104 / 1,248 duyệt</div>
          </div>
          <div class="bg-white p-4 rounded-2xl border border-slate-200 shadow-sm">
            <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block mb-1">Tốc Độ / SKU</span>
            <div class="text-xl font-black text-slate-800 font-mono">12 ms</div>
            <div class="text-[10px] text-blue-600 mt-1 font-semibold">Realtime API</div>
          </div>
        </div>"""

if old_analytics_kpi_cards in html:
    html = html.replace(old_analytics_kpi_cards, new_analytics_kpi_cards)

# 5. Update SKU Detail Modal: Add switcher between GS1 XML and JSON-LD EPCIS 2.0
old_modal_payload = """        <!-- Row 4: GS1 XML / EDI Payload Preview -->
        <div>
          <span class="text-[11px] font-bold text-slate-700 block mb-1.5 flex items-center justify-between">
            <span>GS1 XML / EDI Payload Snippet:</span>
            <span class="text-[10px] font-mono text-slate-400">GS1 eCom 3.5 Ready</span>
          </span>
          <pre id="modal-sku-edi" class="p-3 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded-xl overflow-x-auto custom-scrollbar border border-slate-800 leading-relaxed"></pre>
        </div>"""

new_modal_payload = """        <!-- Row 4: GS1 XML / EDI & JSON-LD EPCIS 2.0 Switcher -->
        <div>
          <div class="flex items-center justify-between mb-2">
            <span class="text-[11px] font-bold text-slate-700">Định Dạng Dữ Liệu Trao Đổi Chuẩn Quốc Tế:</span>
            <div class="flex items-center gap-1 bg-slate-100 p-0.5 rounded-lg border border-slate-200">
              <button type="button" onclick="setModalPayloadTab('xml')" id="btn-tab-xml" class="px-2.5 py-1 text-[10px] font-bold rounded-md bg-white text-gs1-navy shadow-sm transition">
                GS1 XML (GDSN 3.5)
              </button>
              <button type="button" onclick="setModalPayloadTab('epcis')" id="btn-tab-epcis" class="px-2.5 py-1 text-[10px] font-bold rounded-md text-slate-600 hover:text-slate-900 transition">
                JSON-LD (EPCIS 2.0 5W1H)
              </button>
            </div>
          </div>
          <pre id="modal-sku-edi" class="p-3 bg-slate-900 text-emerald-400 font-mono text-[11px] rounded-xl overflow-x-auto custom-scrollbar border border-slate-800 leading-relaxed max-h-48"></pre>
        </div>"""

if old_modal_payload in html:
    html = html.replace(old_modal_payload, new_modal_payload)

# 6. Update JavaScript: add functions and switchTab list
old_switch_tab = "const tabs = ['import', 'classification', 'errorReview', 'analytics', 'teamTab', 'journeyTab', 'architectureTab', 'slidesTab', 'posterTab', 'refTab'];"
new_switch_tab = "const tabs = ['import', 'classification', 'errorReview', 'analytics', 'dedupSim', 'teamTab', 'journeyTab', 'architectureTab', 'slidesTab', 'posterTab', 'refTab'];"
html = html.replace(old_switch_tab, new_switch_tab)

# Update buildDataset to include SGTIN
old_build_sample = """        {
          sku: 'SKU-00121',
          desc: 'Sữa tươi 1L hộp (Vinamilk ít đường)',
          gpcCode: '10000027',
          gpcName: 'Sữa & thức uống từ sữa',
          attributes: [{ key: 'Thương hiệu', val: 'Vinamilk' }, { key: 'Thể tích', val: '1L' }, { key: 'Đóng gói', val: 'Hộp giấy' }],
          confidence: 96,
          status: 'valid',
          statusText: 'Khớp chuẩn',
          errorReason: ''
        },"""

new_build_sample = """        {
          sku: 'SKU-00121',
          sgtin: '8935000102343-SN10021',
          desc: 'Sữa tươi 1L hộp (Vinamilk ít đường)',
          gpcCode: '10000027',
          gpcName: 'Sữa & thức uống từ sữa',
          attributes: [{ key: 'Thương hiệu', val: 'Vinamilk' }, { key: 'Thể tích', val: '1L' }, { key: 'Đóng gói', val: 'Hộp giấy' }, { key: 'SGTIN', val: 'urn:epc:id:sgtin:8935000.010234.10021' }],
          confidence: 96,
          status: 'valid',
          statusText: 'Khớp chuẩn',
          errorReason: ''
        },"""

if old_build_sample in html:
    html = html.replace(old_build_sample, new_build_sample)

# Add JavaScript helpers for Modal Payload and Deduplication Simulation
js_helpers = """
    // MODAL PAYLOAD SWITCHER (XML vs JSON-LD EPCIS 2.0)
    let currentModalSku = null;
    let currentModalFormat = 'xml';

    function setModalPayloadTab(format) {
      currentModalFormat = format;
      const btnXml = document.getElementById('btn-tab-xml');
      const btnEpcis = document.getElementById('btn-tab-epcis');
      const preEl = document.getElementById('modal-sku-edi');

      if (format === 'xml') {
        btnXml.className = 'px-2.5 py-1 text-[10px] font-bold rounded-md bg-white text-gs1-navy shadow-sm transition';
        btnEpcis.className = 'px-2.5 py-1 text-[10px] font-bold rounded-md text-slate-600 hover:text-slate-900 transition';
        if (currentModalSku) {
          const item = itemsData.find(i => i.sku === currentModalSku);
          const gtinSample = item.sku === 'SKU-00125' ? '8935000102349' : '8935000102343';
          preEl.innerText = `<?xml version="1.0" encoding="UTF-8"?>
<catalogueItemNotification messageVersionID="3.5">
  <tradeItem>
    <gtin>${gtinSample}</gtin>
    <additionalTradeItemIdentification>${item.sku}</additionalTradeItemIdentification>
    <gpcCategoryCode>${item.gpcCode}</gpcCategoryCode>
    <tradeItemDescription>${item.desc}</tradeItemDescription>
    <validationStatus>${item.status.toUpperCase()}</validationStatus>
  </tradeItem>
</catalogueItemNotification>`;
        }
      } else {
        btnEpcis.className = 'px-2.5 py-1 text-[10px] font-bold rounded-md bg-white text-emerald-800 shadow-sm transition';
        btnXml.className = 'px-2.5 py-1 text-[10px] font-bold rounded-md text-slate-600 hover:text-slate-900 transition';
        if (currentModalSku) {
          const item = itemsData.find(i => i.sku === currentModalSku);
          const sgtinSample = item.sgtin || 'urn:epc:id:sgtin:8935000.010234.99823101';
          preEl.innerText = JSON.stringify({
            "@context": ["https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld"],
            "type": "ObjectEvent",
            "action": "OBSERVE",
            "bizStep": "receiving",
            "disposition": "in_progress",
            "epcList": [sgtinSample],
            "eventTime": "2026-11-09T10:30:14.000Z",
            "eventTimeZoneOffset": "+07:00",
            "readPoint": { "id": "urn:epc:id:sgln:8935000.00001.Gate01" },
            "bizLocation": { "id": "urn:epc:id:sgln:8935000.00001.0" },
            "gpcCategory": item.gpcCode,
            "status": item.statusText
          }, null, 2);
        }
      }
    }

    // SIMULATE EVENT STREAM DEDUPLICATION (PDF TRANG 7)
    function runDeduplicationSimulation() {
      const btn = document.getElementById('btnRunDedup');
      const rawBox = document.getElementById('raw-stream-display');
      const eventBox = document.getElementById('consolidated-event-display');

      btn.disabled = true;
      btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Đang nhận luồng sóng RF...';
      rawBox.innerHTML = '';
      eventBox.innerHTML = '<div class="text-amber-400"><i class="fa-solid fa-hourglass-start animate-spin"></i> Middleware đang nhận xung đọc & khử nhiễu...</div>';

      const timestamps = ['10:30:11.120', '10:30:12.045', '10:30:13.210', '10:30:14.005'];
      const rssi = ['-58 dBm', '-52 dBm', '-55 dBm', '-61 dBm'];
      let step = 0;

      const timer = setInterval(() => {
        if (step < timestamps.length) {
          const line = document.createElement('div');
          line.className = 'text-orange-300 border-b border-slate-800 pb-1';
          line.innerHTML = `[RAW READ #${step + 1}] Timestamp: <span class="text-white">${timestamps[step]}</span> | EPC: <span class="text-emerald-400">urn:epc:id:sgtin:8935000.010234.99823</span> | Gate: <span class="text-sky-300">Gate_01</span> | Signal: ${rssi[step]}`;
          rawBox.appendChild(line);
          step++;
        } else {
          clearInterval(timer);
          btn.disabled = false;
          btn.innerHTML = '<i class="fa-solid fa-rotate-right"></i> Quét Thử Lại';

          eventBox.innerHTML = `<span class="text-sky-300">// EPCIS 2.0 Consolidated Event (Time-Window Deduplicated)</span>\\n` + JSON.stringify({
            "@context": ["https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld"],
            "type": "ObjectEvent",
            "action": "OBSERVE",
            "bizStep": "receiving",
            "disposition": "in_progress",
            "epcList": ["urn:epc:id:sgtin:8935000.010234.99823"],
            "eventTime": "2026-11-09T10:30:14.000Z",
            "readPoint": { "id": "urn:epc:id:sgln:8935000.00001.Gate01" },
            "bizLocation": { "id": "urn:epc:id:sgln:8935000.00001.0" },
            "middlewareSummary": {
              "rawReadsCount": 4,
              "deduplicationWindowSeconds": 4,
              "status": "CONSOLIDATED_SINGLE_EVENT",
              "duplicateEliminated": 3
            }
          }, null, 2);

          showToast('Lọc Trùng Thành Công', '4 bản ghi đọc thô đã được gộp thành 1 sự kiện EPCIS 2.0 duy nhất!');
        }
      }, 400);
    }
"""

# Insert js_helpers before document.addEventListener
if 'document.addEventListener' in html:
    html = html.replace('document.addEventListener', js_helpers + '\n    document.addEventListener')

# Hook openSkuDetailModal to set currentModalSku
old_open_modal = "function openSkuDetailModal(sku) {"
new_open_modal = """function openSkuDetailModal(sku) {
      currentModalSku = sku;
      currentModalFormat = 'xml';"""
html = html.replace(old_open_modal, new_open_modal)

with open(r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Successfully updated index.html with all required features!")
