# -*- coding: utf-8 -*-
import re

html_template = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Slide Thuyết Trình 22 Trang - GS1 AI Logistics Navigator (Nhóm 6 Thành Viên)</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com">
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            gs1: {
              navy: '#002C6C',
              dark: '#0A2540',
              blue: '#0284C7',
              orange: '#F97316',
              green: '#10B981',
              emerald: '#059669',
              amber: '#F59E0B',
              purple: '#9333EA',
              card: '#F8FAFC'
            }
          },
          fontFamily: {
            sans: ['"Plus Jakarta Sans"', 'sans-serif'],
            mono: ['"Space Grotesk"', 'monospace']
          }
        }
      }
    }
  </script>

  <style>
    body {
      font-family: 'Plus Jakarta Sans', sans-serif;
      background-color: #0b1120;
      color: #0f172a;
    }
    .slide-canvas {
      width: 1200px;
      height: 675px;
      max-width: 100%;
      aspect-ratio: 16 / 9;
      background: #ffffff;
      box-shadow: 0 25px 60px -15px rgba(0, 0, 0, 0.6);
      border-radius: 20px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      position: relative;
    }
    .slide-hidden {
      display: none !important;
    }
    .slide-active {
      display: flex !important;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col items-center justify-center p-4 select-none">

  <!-- TOP BAR CONTROL -->
  <div class="w-full max-w-[1200px] mb-3 flex items-center justify-between text-white text-xs font-semibold px-2">
    <div class="flex items-center gap-2">
      <span class="w-7 h-7 rounded-lg bg-gs1-navy flex items-center justify-center font-black text-white text-xs">GS1</span>
      <span class="text-slate-300 font-bold">Đồ Án Logistics 4.0 &bull; Nhóm 6 Thành Viên &bull; 22 Slides Chuẩn GS1</span>
    </div>
    <div class="flex items-center gap-3">
      <a href="GS1_AI_Logistics_Presentation.pptx" download class="px-3 py-1.5 rounded-lg bg-orange-600 hover:bg-orange-500 text-white font-bold transition flex items-center gap-1.5 shadow-sm">
        <i class="fa-solid fa-download"></i> Tải PPTX (22 Trang)
      </a>
      <a href="index.html" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold transition flex items-center gap-1.5">
        <i class="fa-solid fa-globe"></i> Về Website Demo
      </a>
    </div>
  </div>

  <!-- MAIN SLIDE CONTAINER -->
  <div class="slide-canvas" id="slideContainer">
    __SLIDES_PLACEHOLDER__
  </div>

  <!-- BOTTOM NAVIGATION CONTROLS -->
  <div class="w-full max-w-[1200px] mt-4 flex items-center justify-between text-white text-xs px-2">
    <div class="flex items-center gap-2 text-slate-400">
      <span>Dùng phím <kbd class="px-1.5 py-0.5 rounded bg-slate-800 border border-slate-700 text-slate-300 font-mono text-[10px]">&larr;</kbd> <kbd class="px-1.5 py-0.5 rounded bg-slate-800 border border-slate-700 text-slate-300 font-mono text-[10px]">&rarr;</kbd> hoặc nút điều hướng</span>
    </div>
    
    <div class="flex items-center gap-3">
      <button onclick="prevSlide()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-bold transition flex items-center gap-2">
        <i class="fa-solid fa-chevron-left"></i> Trang Trước
      </button>
      <span class="font-mono font-bold text-sm text-orange-400 bg-slate-900 px-3 py-1.5 rounded-xl border border-slate-800">
        <span id="currentSlideNum">1</span> / 22
      </span>
      <button onclick="nextSlide()" class="px-4 py-2 rounded-xl bg-gs1-blue hover:bg-blue-600 text-white font-bold transition flex items-center gap-2">
        Trang Sau <i class="fa-solid fa-chevron-right"></i>
      </button>
    </div>
  </div>

  <script>
    let currentSlide = 1;
    const totalSlides = 22;

    function showSlide(num) {
      if (num < 1) num = 1;
      if (num > totalSlides) num = totalSlides;
      currentSlide = num;

      for (let i = 1; i <= totalSlides; i++) {
        const el = document.getElementById('slide-' + i);
        if (el) {
          if (i === currentSlide) {
            el.classList.remove('slide-hidden');
            el.classList.add('slide-active');
          } else {
            el.classList.remove('slide-active');
            el.classList.add('slide-hidden');
          }
        }
      }

      document.getElementById('currentSlideNum').innerText = currentSlide;
    }

    function prevSlide() {
      if (currentSlide > 1) {
        showSlide(currentSlide - 1);
      }
    }

    function nextSlide() {
      if (currentSlide < totalSlides) {
        showSlide(currentSlide + 1);
      }
    }

    document.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') prevSlide();
      if (e.key === 'ArrowRight' || e.key === ' ') nextSlide();
    });

    showSlide(1);
  </script>
</body>
</html>"""

slides_data = [
    # Slide 1: Cover
    """<section id="slide-1" class="slide-active h-full flex flex-col justify-between bg-gs1-navy text-white p-12">
      <div>
        <div class="text-orange-400 font-extrabold text-sm tracking-wider uppercase mb-2">BÁO CÁO NGHIÊN CỨU & BẢO VỆ ĐỒ ÁN LOGISTICS 4.0 &bull; NHÓM 6 THÀNH VIÊN</div>
        <h1 class="text-3xl lg:text-4xl font-black uppercase tracking-tight leading-tight">
          AI KIỂM TRA CHẤT LƯỢNG & ĐỐI SOÁT<br><span class="text-orange-400">DỮ LIỆU GS1</span> TRONG CHUỖI LOGISTICS
        </h1>
        <p class="text-sm text-sky-200 mt-4 max-w-3xl leading-relaxed">
          Giải pháp lai Rule-based (Modulo 10 Checksum) & Machine Learning (PhoBERT + MLP & Random Forest) tối ưu hóa phân loại GPC Brick, lọc trùng sự kiện EPCIS, làm sạch Master Data và đảm bảo truy xuất nguồn gốc end-to-end.
        </p>
      </div>

      <div class="flex flex-wrap gap-2.5 my-3">
        <span class="px-3 py-1.5 rounded-lg bg-orange-500/20 text-orange-300 border border-orange-400/30 text-xs font-bold">Chương 3: GS1 Logistics</span>
        <span class="px-3 py-1.5 rounded-lg bg-blue-500/20 text-blue-200 border border-blue-400/30 text-xs font-bold">CLO2: GS1 Core Standards</span>
        <span class="px-3 py-1.5 rounded-lg bg-emerald-500/20 text-emerald-200 border border-emerald-400/30 text-xs font-bold">CLO3: AI & NLP Models</span>
        <span class="px-3 py-1.5 rounded-lg bg-purple-500/20 text-purple-200 border border-purple-400/30 text-xs font-bold">CLO4: Metrics & KPIs</span>
        <span class="px-3 py-1.5 rounded-lg bg-amber-500/20 text-amber-200 border border-amber-400/30 text-xs font-bold">CLO5: Master Data MDG</span>
      </div>

      <div class="pt-4 border-t border-white/20 text-xs text-slate-300 flex justify-between items-center">
        <div>Nhóm 6 thành viên: TV1 (Bối cảnh) &bull; TV2 (Chuẩn GS1) &bull; TV3 (AI Kép) &bull; TV4 (Web Demo) &bull; TV5 (Ngoại lệ) &bull; TV6 (KPIs & MDG)</div>
        <div class="font-mono text-orange-400 font-bold">Slide 1 / 22</div>
      </div>
    </section>""",

    # Slide 2: Phân công
    """<section id="slide-2" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">TỔNG QUAN PHÂN CÔNG BÁO CÁO</div><h2 class="text-lg font-black">Phân Công Nhiệm Vụ 6 Thành Viên Thuyết Trình</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-white/10 text-white font-bold text-xs">CLO2 - CLO5</span>
      </div>
      <div class="p-6 grid grid-cols-3 gap-4 my-auto text-xs">
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-orange-500 space-y-1"><strong class="text-orange-600 block text-xs">TV1 &bull; Slide 3-5 (Trưởng nhóm)</strong><div class="font-bold text-slate-900">Đặt Vấn Đề & Bối Cảnh</div><p class="text-[11px] text-slate-500">Bối cảnh chuỗi số, thách thức dữ liệu bẩn và thất thoát truy xuất (Chương 3, CLO2).</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-blue-600 space-y-1"><strong class="text-blue-600 block text-xs">TV2 &bull; Slide 6-9 (Chuẩn GS1)</strong><div class="font-bold text-slate-900">Bộ Chuẩn GS1 & Modulo 10</div><p class="text-[11px] text-slate-500">GTIN, SGTIN, SSCC, GLN, GRAI, GPC Brick. Modulo 10 Checksum, mã 1D/2D/RFID.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-emerald-600 space-y-1"><strong class="text-emerald-600 block text-xs">TV3 &bull; Slide 10-12 (Kỹ sư AI)</strong><div class="font-bold text-slate-900">Kiến Trúc AI Kép & EPCIS</div><p class="text-[11px] text-slate-500">Rule-based + PhoBERT & MLP/RF. Chuẩn sự kiện EPCIS 2.0 (5W1H) & Lọc trùng quét.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-purple-600 space-y-1"><strong class="text-purple-600 block text-xs">TV4 &bull; Slide 13-14 (Web Demo)</strong><div class="font-bold text-slate-900">Hệ Thống Web Đối Soát</div><p class="text-[11px] text-slate-500">Demo Form 1 (Import & Mapping) và Form 2 (Dashboard, Quick Filter, Slider 85%).</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-amber-600 space-y-1"><strong class="text-amber-600 block text-xs">TV5 &bull; Slide 15-16 (Chuyên viên HITL)</strong><div class="font-bold text-slate-900">Ngoại Lệ & Active Learning</div><p class="text-[11px] text-slate-500">Case study PROD-99823 (Nước rửa chén nhầm nước ngọt), vòng lặp phản hồi mô hình.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border-t-4 border-t-cyan-600 space-y-1"><strong class="text-cyan-600 block text-xs">TV6 &bull; Slide 17-22 (Chuyên viên KPIs)</strong><div class="font-bold text-slate-900">KPIs & Quản Trị Master Data</div><p class="text-[11px] text-slate-500">Hiệu năng CLO4 (Accuracy 96.8%, F1 97.1%), 5 bước MDG (CLO5), thảo luận & định hướng.</p></div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Cơ cấu 6 mắt xích hoàn chỉnh đáp ứng toàn diện môn học</span>
        <span>Slide 2 / 22</span>
      </div>
    </section>""",

    # Slide 3: Bối cảnh
    """<section id="slide-3" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">CHƯƠNG 3: GS1 TRONG LOGISTICS &bull; CLO2</div><h2 class="text-lg font-black">Bối Cảnh Chuỗi Logistics & Thách Thức Dữ Liệu Rác</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-orange-500/20 text-orange-300 font-bold text-xs border border-orange-400/30">THÀNH VIÊN 1 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-6 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <h4 class="font-bold text-sm text-gs1-navy">Thách Thức Dữ Liệu Đa Nguồn (Omnichannel)</h4>
          <p class="text-slate-600 leading-relaxed">&bull; Hàng hóa lưu chuyển đồng thời qua ERP (SAP/Oracle), WMS (Kho), TMS (Vận tải) và sàn TMĐT.</p>
          <p class="text-slate-600 leading-relaxed">&bull; Hơn 60% dữ liệu ban đầu do nhân viên gõ tay, dẫn đến lỗi chính tả, sai mã và thiếu thuộc tính.</p>
          <p class="text-slate-600 leading-relaxed">&bull; Đứt gãy liên thông: Mã nội bộ không đồng nhất khiến hàng hóa bị kẹt tại các hub trung chuyển.</p>
        </div>
        <div class="p-4 rounded-xl bg-red-50 border border-red-200 space-y-2">
          <h4 class="font-bold text-sm text-red-700">Hệ Quả Đến Năng Lực Truy Xuất Nguồn Gốc (Recall)</h4>
          <p class="text-red-900 leading-relaxed">Khi xảy ra sự cố thu hồi sản phẩm khẩn cấp:</p>
          <div class="p-3 bg-white rounded-lg border border-red-300 space-y-1">
            <div class="text-red-600 font-bold">&bull; Dữ liệu sai mã: Mất 3 - 7 NGÀY rà soát thủ công, chi phí hàng trăm triệu đồng!</div>
            <div class="text-emerald-700 font-bold">&bull; Dữ liệu chuẩn GS1: Chỉ mất DƯỚI 15 PHÚT để định vị chính xác vị trí lô hàng lỗi!</div>
          </div>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Rút ngắn thời gian định vị lô hàng từ 3-7 ngày xuống dưới 15 phút</span>
        <span>Slide 3 / 22</span>
      </div>
    </section>""",

    # Slide 4: Khảo sát 50.000 SKU
    """<section id="slide-4" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">CHƯƠNG 3: GS1 TRONG LOGISTICS &bull; CLO2</div><h2 class="text-lg font-black">Phân Bố Lỗi Dữ Liệu Thường Gặp (Khảo Sát 50.000 SKU)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-orange-500/20 text-orange-300 font-bold text-xs border border-orange-400/30">THÀNH VIÊN 1 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-4 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border-l-4 border-l-red-500 space-y-1">
          <div class="text-2xl font-black text-red-600 font-mono">34.1%</div>
          <div class="font-bold text-slate-900 text-sm">Trùng Lặp Bản Ghi Ngầm (Duplicate Records)</div>
          <p class="text-slate-500 text-[11px]">Cùng một mặt hàng nhưng mỗi chi nhánh/kênh bán đặt tên và gán mã khác nhau.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border-l-4 border-l-orange-500 space-y-1">
          <div class="text-2xl font-black text-orange-600 font-mono">28.4%</div>
          <div class="font-bold text-slate-900 text-sm">Sai Check Digit GTIN (Modulo 10 Checksum)</div>
          <p class="text-slate-500 text-[11px]">Mã vạch gõ sai số cuối, máy quét barcode báo lỗi không đọc được tại cổng kho.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border-l-4 border-l-amber-500 space-y-1">
          <div class="text-2xl font-black text-amber-600 font-mono">22.8%</div>
          <div class="font-bold text-slate-900 text-sm">Thiếu Thuộc Tính Bắt Buộc (Brand, Net Content)</div>
          <p class="text-slate-500 text-[11px]">Thiếu dung tích, khối lượng, hạn dùng khiến hệ thống điều phối xe xếp sai tải trọng.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border-l-4 border-l-blue-500 space-y-1">
          <div class="text-2xl font-black text-blue-600 font-mono">14.7%</div>
          <div class="font-bold text-slate-900 text-sm">Sai Lệch Địa Điểm Kho Bãi (GLN / Location)</div>
          <p class="text-slate-500 text-[11px]">Mã GLN điểm giao nhận không trùng khớp với hệ thống điều vận vận tải TMS.</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Cơ cấu lỗi dữ liệu thực tế khảo sát n = 50,000 SKU</span>
        <span>Slide 4 / 22</span>
      </div>
    </section>""",

    # Slide 5: Hành trình 5 mắt xích
    """<section id="slide-5" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; CHƯƠNG 3: GS1 LOGISTICS &bull; CLO2</div><h2 class="text-lg font-black">Hành Trình Hàng Hóa & Các Điểm Đứt Gãy Dữ Liệu</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-orange-500/20 text-orange-300 font-bold text-xs border border-orange-400/30">THÀNH VIÊN 1 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-5 gap-3 my-auto text-xs">
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><strong class="block text-gs1-navy font-bold">1. Nhà Máy / NCC</strong><span class="text-[10px] text-blue-600 font-mono font-bold block">GTIN &bull; GLN</span><div class="p-2 bg-red-50 text-red-700 rounded text-[10px]">Rủi ro: Thiếu thuộc tính Brand, Net Content</div></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><strong class="block text-gs1-navy font-bold">2. Kho Tổng WMS</strong><span class="text-[10px] text-blue-600 font-mono font-bold block">SSCC &bull; GLN</span><div class="p-2 bg-red-50 text-red-700 rounded text-[10px]">Rủi ro: Sai Check Digit GTIN, máy quét báo lỗi</div></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><strong class="block text-gs1-navy font-bold">3. Vận Tải TMS</strong><span class="text-[10px] text-blue-600 font-mono font-bold block">SSCC Pallet</span><div class="p-2 bg-red-50 text-red-700 rounded text-[10px]">Rủi ro: GLN điểm nhận không khớp điều vận</div></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><strong class="block text-gs1-navy font-bold">4. Cửa Khẩu / Hub</strong><span class="text-[10px] text-blue-600 font-mono font-bold block">GLN &bull; SSCC</span><div class="p-2 bg-red-50 text-red-700 rounded text-[10px]">Rủi ro: Mã sai nhóm GPC, hải quan từ chối</div></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><strong class="block text-gs1-navy font-bold">5. Cửa Hàng / TMĐT</strong><span class="text-[10px] text-blue-600 font-mono font-bold block">GTIN &bull; GPC</span><div class="p-2 bg-red-50 text-red-700 rounded text-[10px]">Rủi ro: Trùng lặp ngầm, mỗi kênh một mã</div></div>
      </div>
      <div class="px-8 py-3 bg-emerald-50 border-t border-emerald-200 text-xs text-emerald-900 font-bold flex justify-between">
        <span>Giải pháp: Đặt tường lửa chất lượng dữ liệu (AI Hybrid + Rule Engine) ngay từ cổng nhập, không để dữ liệu bẩn lan truyền!</span>
        <span>Slide 5 / 22</span>
      </div>
    </section>""",

    # Slide 6: GS1 là gì?
    """<section id="slide-6" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; CHUẨN HÓA DỮ LIỆU QUỐC TẾ &bull; CLO2</div><h2 class="text-lg font-black">GS1 Là Gì? Khung Định Danh – Thu Thập – Chia Sẻ</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 2 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-3 gap-5 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-blue-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-blue-100 text-blue-700 flex items-center justify-center font-bold">1</div>
          <h4 class="font-bold text-sm text-gs1-navy">IDENTIFY (Định Danh)</h4>
          <p class="text-slate-600">Gán mã duy nhất, không trùng lặp toàn cầu: GTIN (sản phẩm), SGTIN (từng chiếc), SSCC (pallet), GLN (địa điểm), GRAI (tài sản quay vòng).</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-emerald-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-emerald-100 text-emerald-700 flex items-center justify-center font-bold">2</div>
          <h4 class="font-bold text-sm text-emerald-800">CAPTURE (Thu Thập)</h4>
          <p class="text-slate-600">Đọc dữ liệu tự động tại kho, POS: Mã vạch 1D (EAN-13, GS1-128), Mã 2D (DataMatrix, GS1 QR Digital Link), Thẻ RFID UHF EPC Gen2.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-purple-200 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-purple-100 text-purple-700 flex items-center justify-center font-bold">3</div>
          <h4 class="font-bold text-sm text-purple-800">SHARE (Chia Sẻ)</h4>
          <p class="text-slate-600">Trao đổi dữ liệu đồng nhất giữa đối tác: GDSN (đồng bộ danh mục sản phẩm), EDI/XML (đơn hàng ASN), EPCIS 2.0 (sự kiện truy xuất 5W1H).</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>GS1 KHÔNG phải một loại thẻ RFID. GS1 là hệ thống tiêu chuẩn dữ liệu toàn diện</span>
        <span>Slide 6 / 22</span>
      </div>
    </section>""",

    # Slide 7: Bộ chuẩn GS1 (Bổ sung SGTIN, GRAI từ PDF)
    """<section id="slide-7" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">CHUẨN HÓA DỮ LIỆU QUỐC TẾ &bull; CLO2</div><h2 class="text-lg font-black">Hệ Thống Mã Định Danh GS1 Toàn Diện Trong Logistics</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 2 TRÌNH BÀY</span>
      </div>
      <div class="p-5 grid grid-cols-3 gap-3 my-auto text-xs">
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-1"><strong class="text-blue-700 font-bold text-xs block">GTIN-13 / 14</strong><div class="font-semibold text-slate-800">Loại Hàng Thương Mại</div><p class="text-[11px] text-slate-500">Global Trade Item Number. Định danh cho sản phẩm bán lẻ và thùng carton.</p></div>
        <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-300 space-y-1"><strong class="text-emerald-700 font-bold text-xs block">SGTIN (GTIN + Serial)</strong><div class="font-semibold text-emerald-900">Từng Chiếc Độc Bản</div><p class="text-[11px] text-emerald-800">Serialized GTIN. Định danh từng chiếc hàng cụ thể trong tuần tự hóa & truy vết.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-1"><strong class="text-orange-600 font-bold text-xs block">SSCC (18 số)</strong><div class="font-semibold text-slate-800">Đơn Vị Logistics / Pallet</div><p class="text-[11px] text-slate-500">Serial Shipping Container Code. Định danh duy nhất từng kiện pallet vận chuyển.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-1"><strong class="text-purple-600 font-bold text-xs block">GLN (13 số)</strong><div class="font-semibold text-slate-800">Địa Điểm / Cơ Sở</div><p class="text-[11px] text-slate-500">Global Location Number. Định danh nhà máy, kho tổng, cửa khẩu, hub trung chuyển.</p></div>
        <div class="p-3.5 rounded-xl bg-amber-50 border border-amber-300 space-y-1"><strong class="text-amber-700 font-bold text-xs block">GRAI & GIAI</strong><div class="font-semibold text-amber-900">Tài Sản Luân Chuyển / Kho</div><p class="text-[11px] text-amber-800">GRAI: Thùng tote, pallet quay vòng. GIAI: Xe nâng AGV, đầu đọc thẻ RFID.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 space-y-1"><strong class="text-gs1-navy font-bold text-xs block">GPC Brick</strong><div class="font-semibold text-slate-800">Phân Loại Quốc Tế</div><p class="text-[11px] text-slate-500">Global Product Classification: Segment > Family > Class > Brick (4 cấp chuẩn).</p></div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Bổ sung đầy đủ chuẩn SGTIN, GRAI, GIAI theo tài liệu GS1 General Specs 26.0</span>
        <span>Slide 7 / 22</span>
      </div>
    </section>""",

    # Slide 8: Modulo 10
    """<section id="slide-8" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">CHUẨN HÓA DỮ LIỆU QUỐC TẾ &bull; CLO2</div><h2 class="text-lg font-black">Cơ Chế Kiểm Tra Check-Digit GTIN (Modulo 10)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 2 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-6 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <h4 class="font-bold text-sm text-gs1-navy">Thuật Toán Modulo 10 Chuẩn GS1</h4>
          <p class="text-slate-600">&bull; <strong>Bước 1:</strong> Đánh số vị trí từ phải qua trái. Vị trí lẻ nhân 3, chẵn nhân 1.</p>
          <p class="text-slate-600">&bull; <strong>Bước 2:</strong> Tính tổng S = (Tổng vị trí lẻ × 3) + (Tổng vị trí chẵn × 1).</p>
          <p class="text-slate-600">&bull; <strong>Bước 3:</strong> Số kiểm tra Check Digit = (10 − (S mod 10)) mod 10.</p>
          <p class="text-emerald-700 font-bold">&bull; Ứng dụng AI Rule Engine: Kiểm tra trong 0.01ms, độ chính xác tuyệt đối 100% Precision đối với lỗi cú pháp.</p>
        </div>
        <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-200 space-y-2">
          <h4 class="font-bold text-sm text-blue-900">Ví Dụ Thực Tế Mã Việt Nam (893)</h4>
          <p class="font-mono font-bold text-slate-800">Mã GTIN: 893 - 50001 - 0234 - [?]</p>
          <div class="bg-white p-2.5 rounded-lg border border-slate-300 font-mono text-[11px] space-y-1">
            <div>S = 8+27+3+15+0+0+0+3+0+6+3+12 = <strong>77</strong></div>
            <div>77 mod 10 = 7 &rarr; Check Digit = (10 − 7) mod 10 = <strong class="text-emerald-600">3</strong></div>
          </div>
          <div class="p-2 rounded bg-emerald-100 text-emerald-900 font-bold text-[11px]">Mã hợp lệ: 8935000102343. Nếu gõ nhầm số 9: Báo cờ đỏ lập tức!</div>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Thuật toán tất định (Deterministic) loại bỏ hoàn toàn nguy cơ ảo giác</span>
        <span>Slide 8 / 22</span>
      </div>
    </section>""",

    # Slide 9: Mã mang dữ liệu & AI
    """<section id="slide-9" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; CHUẨN HÓA DỮ LIỆU QUỐC TẾ &bull; CLO2</div><h2 class="text-lg font-black">Mã Mang Dữ Liệu & Application Identifier (AI)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 2 TRÌNH BÀY</span>
      </div>
      <div class="p-5 grid grid-cols-5 gap-3 my-auto text-xs">
        <div class="p-3 rounded-xl bg-slate-50 border text-center"><strong>EAN-13</strong><div class="text-[10px] text-slate-500 mt-1">Bán lẻ quầy POS</div></div>
        <div class="p-3 rounded-xl bg-slate-50 border text-center"><strong>GS1-128</strong><div class="text-[10px] text-slate-500 mt-1">Pallet, số lô, hạn dùng</div></div>
        <div class="p-3 rounded-xl bg-slate-50 border text-center"><strong>DataMatrix</strong><div class="text-[10px] text-slate-500 mt-1">Mã 2D dược phẩm/FMCG</div></div>
        <div class="p-3 rounded-xl bg-slate-50 border text-center"><strong>GS1 QR Link</strong><div class="text-[10px] text-slate-500 mt-1">Mã 2D Web URI</div></div>
        <div class="p-3 rounded-xl bg-slate-50 border text-center"><strong>RFID (EPC)</strong><div class="text-[10px] text-slate-500 mt-1">Quét sóng hàng loạt</div></div>
      </div>
      <div class="p-4 mx-6 rounded-xl bg-purple-50 border border-purple-200 text-xs text-purple-900 space-y-1">
        <div class="font-bold flex items-center justify-between">
          <span>Tiền tố Application Identifier (AI): (01) GTIN | (00) SSCC | (10) Số lô | (17) Hạn dùng | (21) Serial | (414) GLN</span>
          <span class="bg-purple-200 px-2 py-0.5 rounded font-mono text-[10px]">Sunrise 2027 Ready</span>
        </div>
        <p class="text-[11px] text-purple-800">Lộ trình chuyển đổi toàn cầu sang mã 2D (Sunrise 2027) đòi hỏi master data sạch hơn bao giờ hết.</p>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Tiêu chuẩn dữ liệu mã hóa nhất quán giữa 1D, 2D và RFID</span>
        <span>Slide 9 / 22</span>
      </div>
    </section>""",

    # Slide 10: Kiến trúc AI Kép & MLP
    """<section id="slide-10" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">CÔNG NGHỆ XỬ LÝ DỮ LIỆU &bull; CLO3</div><h2 class="text-lg font-black">Kiến Trúc Mô Hình AI Kép: Rule-Based & NLP/MLP/RF</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 font-bold text-xs border border-emerald-400/30">THÀNH VIÊN 3 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-3 gap-4 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
          <span class="font-bold text-blue-600 block text-[10px]">GIAI ĐOẠN 1</span>
          <h4 class="font-bold text-slate-900">Tiền Xử Lý & Chuẩn Hóa</h4>
          <p class="text-slate-600 text-[11px]">Đọc file/API, tokenize tiếng Việt với Underthesea/PyVi, chuẩn hóa đơn vị (kg, ml, lon, chai), NER trích xuất thực thể.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-orange-300 space-y-1.5">
          <span class="font-bold text-orange-600 block text-[10px]">GIAI ĐOẠN 2</span>
          <h4 class="font-bold text-slate-900">Deterministic Rule Engine</h4>
          <p class="text-slate-600 text-[11px]">Kiểm tra Modulo 10 cho mọi mã GTIN, check độ dài SSCC 18 số, đối soát GLN. 100% Precision đối với lỗi cú pháp trong 0.01ms.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-purple-300 space-y-1.5">
          <span class="font-bold text-purple-600 block text-[10px]">GIAI ĐOẠN 3</span>
          <h4 class="font-bold text-slate-900">PhoBERT + MLP & Random Forest</h4>
          <p class="text-slate-600 text-[11px]">PhoBERT Embeddings (768D) + mạng Nơ-ron MLP & Random Forest phân loại 4,500 mã GPC Brick. &ge;85%: tự duyệt, &lt;85%: HITL.</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Ưu điểm mô hình lai: Tránh ảo giác số mã vạch, tốc độ 12ms/SKU</span>
        <span>Slide 10 / 22</span>
      </div>
    </section>""",

    # Slide 11: So sánh & Ngưỡng 85%
    """<section id="slide-11" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; CÔNG NGHỆ XỬ LÝ DỮ LIỆU &bull; CLO3</div><h2 class="text-lg font-black">Vì Sao Cần Mô Hình Lai? So Sánh & Luồng Quyết Định</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 font-bold text-xs border border-emerald-400/30">THÀNH VIÊN 3 TRÌNH BÀY</span>
      </div>
      <div class="p-5 space-y-3 my-auto text-xs">
        <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
          <div class="grid grid-cols-4 gap-2 font-bold text-center border-b pb-2 mb-2">
            <span class="text-left">Tiêu chí</span><span>Rule-based</span><span>ML thuần</span><span class="text-gs1-navy">Hybrid AI (Đề xuất)</span>
          </div>
          <div class="grid grid-cols-4 gap-2 text-center text-[11px]">
            <span class="text-left font-semibold">Lỗi Checksum</span><span class="text-emerald-600">100%</span><span class="text-rose-500">Dễ sai số</span><span class="text-emerald-600 font-bold">100% Precision</span>
            <span class="text-left font-semibold">Hiểu ngữ nghĩa VN</span><span class="text-rose-500">Không hiểu</span><span class="text-emerald-600">Hiểu tốt</span><span class="text-emerald-600 font-bold">Hiểu nhờ PhoBERT</span>
            <span class="text-left font-semibold">Rủi ro ảo giác</span><span class="text-emerald-600">Không có</span><span class="text-rose-500">Dễ bị</span><span class="text-emerald-600 font-bold">Bị chặn bởi Rule</span>
            <span class="text-left font-semibold">Tốc độ xử lý / SKU</span><span class="text-slate-500">0.01ms</span><span class="text-slate-500">150ms</span><span class="text-gs1-orange font-bold">12ms / SKU</span>
          </div>
        </div>
        <div class="p-3 rounded-xl bg-blue-50 border border-blue-200 text-center font-bold text-blue-900 text-xs">
          Ngưỡng 85% Confidence: Điểm cân bằng tối ưu giữa tự động hóa (88.5%) và độ an toàn dữ liệu.
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Quy trình phân luồng thông minh dựa trên độ tin cậy</span>
        <span>Slide 11 / 22</span>
      </div>
    </section>""",

    # Slide 12: Chuẩn sự kiện EPCIS 2.0 & Lọc trùng quét (Bổ sung mới)
    """<section id="slide-12" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; TRUY XUẤT NGUỒN GỐC &bull; CLO2 - CLO3</div><h2 class="text-lg font-black">Chuẩn Sự Kiện EPCIS 2.0 & Cơ Chế Lọc Trùng Quét</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 font-bold text-xs border border-emerald-400/30">THÀNH VIÊN 3 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-6 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-blue-300 space-y-2">
          <h4 class="font-bold text-sm text-gs1-navy">Mô Hình 5W1H Sự Kiện Truy Xuất (EPCIS 2.0)</h4>
          <div class="space-y-1 text-[11px]">
            <div>&bull; <strong>WHAT:</strong> SGTIN (từng chiếc) hoặc SSCC (pallet).</div>
            <div>&bull; <strong>WHEN:</strong> Dấu thời gian chính xác ISO 8601.</div>
            <div>&bull; <strong>WHERE:</strong> Mã vị trí toàn cầu GLN (Kho, Cổng Gate_01).</div>
            <div>&bull; <strong>WHY:</strong> Bước nghiệp vụ chuẩn CBV (shipping, receiving).</div>
            <div>&bull; <strong>HOW:</strong> Cảm biến Sensor / điều kiện đo (nếu có).</div>
            <div>&bull; Định dạng dữ liệu: JSON/JSON-LD và GS1 XML.</div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-amber-50 border border-amber-300 space-y-2">
          <h4 class="font-bold text-sm text-amber-900">Lọc Trùng Quét (Event Stream Deduplication)</h4>
          <p class="text-red-700 font-bold">&bull; Dữ liệu thô từ Reader đọc nhiều lần &ne; Nhập hàng nhiều lần!</p>
          <div class="bg-white p-2.5 rounded-lg border border-amber-200 text-[11px] font-mono space-y-0.5">
            <div>10:30:11 | EPC-001 | Gate_01</div>
            <div>10:30:12 | EPC-001 | Gate_01</div>
            <div>10:30:13 | EPC-001 | Gate_01</div>
            <div>10:30:14 | EPC-001 | Gate_01</div>
          </div>
          <div class="text-emerald-800 font-bold text-[11px]">&rarr; Middleware gộp 4 lần quét trong 4 giây thành DUY NHẤT 1 sự kiện 'Receiving' trong WMS.</div>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Tuân thủ chuẩn EPCIS 2.0 & CBV 2.0 mới nhất tháng 11/2026</span>
        <span>Slide 12 / 22</span>
      </div>
    </section>""",

    # Slide 13: Web Demo Form 1
    """<section id="slide-13" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">TRỰC QUAN HÓA ỨNG DỤNG THỰC TẾ</div><h2 class="text-lg font-black">Phân Hệ 1: Tải Lên & Ánh Xạ Cột (Import & Mapping)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-purple-500/20 text-purple-300 font-bold text-xs border border-purple-400/30">THÀNH VIÊN 4 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-5 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-2">
          <h4 class="font-bold text-sm text-gs1-navy">Nguồn Đầu Vào & Chuẩn Mục Tiêu</h4>
          <p class="text-slate-600">&bull; Kéo thả Excel (.xlsx), CSV hoặc kết nối API ERP/WMS (SAP S/4HANA MM, Manhattan WMS).</p>
          <p class="text-slate-600">&bull; Hỗ trợ nạp bộ dữ liệu thử nghiệm độc lập 5,000 SKU kho và 8,000 SKU TMĐT.</p>
          <p class="text-slate-600">&bull; Chọn chuẩn đối soát mục tiêu: GPC Brick, GTIN-13/14, GLN, SSCC.</p>
        </div>
        <div class="p-4 rounded-xl bg-blue-50/50 border border-blue-200 space-y-2">
          <h4 class="font-bold text-sm text-blue-900">Semantic Column Mapping (AI Tự Nhận Diện)</h4>
          <div class="space-y-1 text-[11px]">
            <div>&bull; <strong>Cột 1:</strong> ten_sp &rarr; Tên / Mô tả hàng hóa thô (NLP Target)</div>
            <div>&bull; <strong>Cột 2:</strong> ma_noi_bo &rarr; Mã SKU quản lý nội bộ kho</div>
            <div>&bull; <strong>Cột 3:</strong> ma_vach_gtin &rarr; Mã vạch kiểm tra Modulo 10 Checksum</div>
            <div>&bull; <strong>Cột 4:</strong> nhom_cu &rarr; Danh mục cũ đối soát sang GPC Brick</div>
          </div>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Bấm 'Bắt đầu Phân loại & Đối soát': Hoàn tất 1,248 SKU trong 1.4 giây</span>
        <span>Slide 13 / 22</span>
      </div>
    </section>""",

    # Slide 14: Web Demo Form 2
    """<section id="slide-14" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">TRỰC QUAN HÓA ỨNG DỤNG THỰC TẾ</div><h2 class="text-lg font-black">Phân Hệ 2: Bảng Đối Soát Realtime (Main Dashboard)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-purple-500/20 text-purple-300 font-bold text-xs border border-purple-400/30">THÀNH VIÊN 4 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-3 gap-4 my-auto text-xs">
        <div class="p-4 rounded-xl bg-slate-50 border border-blue-300 space-y-2">
          <h4 class="font-bold text-sm text-blue-900">Quick Filter 1-Click</h4>
          <p class="text-slate-600">Lọc tức thì: Tất cả (1,248) | Khớp chuẩn (1,104) | Cảnh báo (112) | Lỗi định dạng (32).</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-orange-300 space-y-2">
          <h4 class="font-bold text-sm text-orange-900">Slider Độ Tin Cậy</h4>
          <p class="text-slate-600">Thanh trượt từ 0% đến 100% kèm vạch mốc an toàn 85% để lọc các bản ghi nghi ngờ.</p>
        </div>
        <div class="p-4 rounded-xl bg-slate-50 border border-emerald-300 space-y-2">
          <h4 class="font-bold text-sm text-emerald-900">Main Data Grid & Phân Trang</h4>
          <p class="text-slate-600">Hiển thị mã SKU, SGTIN, mô tả gốc, GPC đề xuất, tags thuộc tính và phân trang mượt mà.</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Dashboard đối soát trực quan, lọc tức thì theo độ tin cậy</span>
        <span>Slide 14 / 22</span>
      </div>
    </section>""",

    # Slide 15: Case Study PROD-99823
    """<section id="slide-15" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">HUMAN-IN-THE-LOOP &bull; CASE STUDY PROD-99823</div><h2 class="text-lg font-black">Case Study SKU PROD-99823: Dự Đoán Sai & Cách Sửa</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-orange-500/20 text-orange-300 font-bold text-xs border border-orange-400/30">THÀNH VIÊN 5 TRÌNH BÀY</span>
      </div>
      <div class="p-6 space-y-3 my-auto text-xs">
        <div class="grid grid-cols-3 gap-3">
          <div class="p-3 rounded-xl bg-slate-50 border"><strong class="text-slate-500 block text-[10px]">1. DỮ LIỆU THÔ</strong><div class="font-bold">Nước rửa chén LIX hương chanh 1.5kg chai vàng</div></div>
          <div class="p-3 rounded-xl bg-red-50 border border-red-300"><strong class="text-red-600 block text-[10px]">2. AI DỰ ĐOÁN SAI</strong><div class="font-bold text-red-700">10000350 - Nước giải khát (42% < 85%)</div></div>
          <div class="p-3 rounded-xl bg-blue-50 border border-blue-300"><strong class="text-blue-600 block text-[10px]">3. NGUYÊN NHÂN LỖI</strong><div class="text-[11px]">NLP nhầm token 'Nước' thành đồ uống giải khát</div></div>
        </div>
        <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-300 space-y-1.5">
          <div class="font-bold text-emerald-900 text-sm">4. Chuyên Viên Ghi Đè & Trích Xuất Thuộc Tính:</div>
          <div class="grid grid-cols-4 gap-2 text-center text-[11px]">
            <span class="p-1.5 bg-white rounded border">Brand: <strong>LIX</strong></span>
            <span class="p-1.5 bg-white rounded border">KL: <strong>1.5kg</strong></span>
            <span class="p-1.5 bg-white rounded border">Mùi: <strong>Chanh</strong></span>
            <span class="p-1.5 bg-white rounded border">Bao bì: <strong>Chai</strong></span>
          </div>
          <div class="text-emerald-800 font-bold pt-1 text-[11px]">&rarr; Gán lại GPC 10000421 (Chất tẩy rửa chén bát) và bấm 'Lưu & Phản Hồi Cho AI Model'.</div>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Xử lý ngoại lệ chuẩn xác thông qua tương tác người - máy</span>
        <span>Slide 15 / 22</span>
      </div>
    </section>""",

    # Slide 16: Active Learning
    """<section id="slide-16" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">HUMAN-IN-THE-LOOP &bull; ACTIVE LEARNING</div><h2 class="text-lg font-black">Cơ Chế Active Learning (Học Chủ Động)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-orange-500/20 text-orange-300 font-bold text-xs border border-orange-400/30">THÀNH VIÊN 5 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-4 gap-3 my-auto text-xs">
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><span class="w-6 h-6 rounded-full bg-blue-600 text-white inline-flex items-center justify-center font-bold text-xs">1</span><strong class="block text-slate-900">Sửa Trên Form 3</strong><p class="text-[11px] text-slate-500">Chuyên viên hiệu chỉnh khi confidence < 85%.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><span class="w-6 h-6 rounded-full bg-indigo-600 text-white inline-flex items-center justify-center font-bold text-xs">2</span><strong class="block text-slate-900">Ghi Fine-tune</strong><p class="text-[11px] text-slate-500">Lưu cặp (Tên gốc, Nhóm GPC đúng) vào dataset.</p></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><span class="w-6 h-6 rounded-full bg-purple-600 text-white inline-flex items-center justify-center font-bold text-xs">3</span><strong class="block text-slate-900">Tăng Trọng Số</strong><p class="text-[11px] text-slate-500">PhoBERT học cụm từ 'Nước rửa chén', 'Chất tẩy'.</p></div>
        <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-300 text-center space-y-1"><span class="w-6 h-6 rounded-full bg-emerald-600 text-white inline-flex items-center justify-center font-bold text-xs">4</span><strong class="block text-emerald-900">Không Tái Phạm</strong><p class="text-[11px] text-emerald-800">Các SKU sau tự động duyệt, F1 tăng lên 97.1%.</p></div>
      </div>
      <div class="px-8 py-3 bg-emerald-50 border-t border-emerald-200 text-xs text-emerald-900 font-bold flex justify-between">
        <span>Tối ưu hóa nguồn lực: Con người chỉ cần duyệt 14 bản ghi ngoại lệ (&lt; 1.5% tổng số)!</span>
        <span>Slide 16 / 22</span>
      </div>
    </section>""",

    # Slide 17: Báo cáo hiệu năng KPIs (Đầy đủ cả Excel & PDF)
    """<section id="slide-17" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">ĐÁNH GIÁ HIỆU QUẢ &bull; CLO4</div><h2 class="text-lg font-black">Báo Cáo Hiệu Năng Hệ Thống (Đầy Đủ KPIs Excel & PDF)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 6 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-3 gap-3 my-auto text-xs">
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-blue-700 font-mono">96.8%</div><div class="font-bold text-slate-900">Accuracy (Độ chính xác)</div><span class="text-[10px] text-slate-500">Excel Hướng 2</span></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-gs1-navy font-mono">97.1%</div><div class="font-bold text-slate-900">F1-Score Tổng Thể</div><span class="text-[10px] text-slate-500">PhoBERT + MLP/RF</span></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-emerald-600 font-mono">98.2%</div><div class="font-bold text-slate-900">Precision (Độ chuẩn xác)</div><span class="text-[10px] text-slate-500">Excel Hướng 1</span></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-purple-600 font-mono">96.1%</div><div class="font-bold text-slate-900">Recall (Độ bao phủ dị biệt)</div><span class="text-[10px] text-slate-500">Excel Hướng 1</span></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-orange-600 font-mono">88.5%</div><div class="font-bold text-slate-900">Giảm Thao Tác Thủ Công</div><span class="text-[10px] text-slate-500">1,104 / 1,248 tự duyệt</span></div>
        <div class="p-3.5 rounded-xl bg-slate-50 border text-center space-y-1"><div class="text-2xl font-black text-slate-800 font-mono">12 ms</div><div class="font-bold text-slate-900">Tốc Độ Xử Lý / SKU</div><span class="text-[10px] text-slate-500">API Thời Gian Thực</span></div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>KPIs Logistics (PDF trang 13): Read Rate 99.2% &bull; Duplicate Reduction 100% &bull; Traceability 100%</span>
        <span>Slide 17 / 22</span>
      </div>
    </section>""",

    # Slide 18: Quy trình 5 bước MDG
    """<section id="slide-18" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">QUẢN TRỊ DỮ LIỆU CHỦ &bull; CLO5</div><h2 class="text-lg font-black">Quy Trình 5 Bước Quản Trị Master Data (MDG)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 6 TRÌNH BÀY</span>
      </div>
      <div class="p-5 grid grid-cols-5 gap-3 my-auto text-xs">
        <div class="p-3 rounded-xl bg-slate-50 border space-y-1"><strong class="text-blue-600 block">Bước 1: Audit</strong><p class="text-[11px] text-slate-600">Quét SKU trong ERP/WMS, thống kê tỷ lệ lỗi và trường rỗng.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border space-y-1"><strong class="text-gs1-navy block">Bước 2: Cleanse</strong><p class="text-[11px] text-slate-600">Sửa Checksum Modulo 10, Cosine Similarity gộp trùng ngầm.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border space-y-1"><strong class="text-emerald-600 block">Bước 3: GPC Map</strong><p class="text-[11px] text-slate-600">AI tự động dán nhãn chuẩn hóa danh mục GS1 toàn cầu.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border space-y-1"><strong class="text-orange-600 block">Bước 4: Enrich</strong><p class="text-[11px] text-slate-600">Bổ sung bắt buộc: Brand, Khối lượng tịnh, Dạng bao bì.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border space-y-1"><strong class="text-purple-600 block">Bước 5: API Guard</strong><p class="text-[11px] text-slate-600">Tường lửa cổng API: Dữ liệu bẩn không được lưu vào DB.</p></div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Xuất dữ liệu đạt chuẩn quốc tế: Excel (.xlsx), JSON và GS1 XML/EDI</span>
        <span>Slide 18 / 22</span>
      </div>
    </section>""",

    # Slide 19: Thảo luận chuyên sâu (Bổ sung từ PDF trang 14)
    """<section id="slide-19" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; TỔNG KẾT & PHẢN BIỆN &bull; CLO2 - CLO5</div><h2 class="text-lg font-black">Thảo Luận Chuyên Sâu & Tình Huống Thực Tiễn GS1</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 6 TRÌNH BÀY</span>
      </div>
      <div class="p-5 space-y-2 my-auto text-xs">
        <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
          <strong class="text-gs1-navy block">1. Vì sao GTIN không đủ phân biệt 2 chiếc áo cùng mẫu?</strong>
          <p class="text-[11px] text-slate-600">&rarr; GTIN chỉ định danh 'loại hàng'. Để phân biệt từng chiếc cụ thể cần dùng <strong>SGTIN (GTIN + Serial No.)</strong>.</p>
        </div>
        <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
          <strong class="text-gs1-navy block">2. Pallet có mã SSCC, vì sao vẫn cần mã GTIN/SGTIN của sản phẩm bên trong?</strong>
          <p class="text-[11px] text-slate-600">&rarr; SSCC định danh vỏ kiện logistics. Hệ thống vẫn cần GTIN/SGTIN để biết bên trong chứa mặt hàng gì và số lượng bao nhiêu.</p>
        </div>
        <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
          <strong class="text-gs1-navy block">3. Giao thức UHF Gen2 khác chuẩn EPCIS 2.0 ở tầng nào?</strong>
          <p class="text-[11px] text-slate-600">&rarr; UHF Gen2 là tầng vật lý sóng vô tuyến; EPCIS 2.0 là tầng thông tin sự kiện nghiệp vụ 5W1H.</p>
        </div>
        <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200">
          <strong class="text-gs1-navy block">4. Thẻ RFID đọc 20 lần tại cửa, khi nào mới tạo sự kiện 'Receiving'?</strong>
          <p class="text-[11px] text-slate-600">&rarr; Middleware lọc 20 lần đọc thô thành 1 sự kiện 'Có mặt'. Sự kiện 'Receiving' chỉ tạo khi đối chiếu khớp ASN.</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>5 câu hỏi tình huống thực tế bám sát tài liệu giảng dạy GS1</span>
        <span>Slide 19 / 22</span>
      </div>
    </section>""",

    # Slide 20: Lưu ý triển khai & Định hướng
    """<section id="slide-20" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; ĐÁNH GIÁ & ĐỊNH HƯỚNG &bull; CLO4 - CLO5</div><h2 class="text-lg font-black">Lưu Ý Triển Khai Thực Tế & Hướng Phát Triển</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-blue-500/20 text-blue-300 font-bold text-xs border border-blue-400/30">THÀNH VIÊN 6 TRÌNH BÀY</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-5 my-auto text-xs">
        <div class="p-4 rounded-xl bg-amber-50 border border-amber-300 space-y-1.5">
          <h4 class="font-bold text-sm text-amber-900">4 Thách Thức Triển Khai (PDF Trang 12)</h4>
          <p class="text-[11px] text-slate-700">&bull; <strong>Mã & Dữ liệu:</strong> Checksum đúng chưa chắc đã đăng ký; cần đối chiếu Verified by GS1.</p>
          <p class="text-[11px] text-slate-700">&bull; <strong>Thiết bị RF:</strong> Môi trường kim loại/chất lỏng gây suy hao sóng vô tuyến.</p>
          <p class="text-[11px] text-slate-700">&bull; <strong>Tích hợp:</strong> Cần middleware lọc trùng và khử nhiễu trước khi ghi nhận WMS.</p>
          <p class="text-[11px] text-slate-700">&bull; <strong>An toàn:</strong> Phân quyền đọc/ghi thẻ, nhật ký kiểm toán sự kiện.</p>
        </div>
        <div class="p-4 rounded-xl bg-blue-50 border border-blue-300 space-y-1.5">
          <h4 class="font-bold text-sm text-blue-900">Hướng Phát Triển Đề Xuất</h4>
          <p class="text-[11px] text-slate-700">&bull; Sẵn sàng chuẩn Sunrise 2027: Mã 2D GS1 Digital Link cho 100% SKU.</p>
          <p class="text-[11px] text-slate-700">&bull; Mạng lưới GDSN toàn cầu: Tự động đồng bộ Master Data đa kênh.</p>
          <p class="text-[11px] text-slate-700">&bull; EPCIS 2.0 Realtime: Theo dõi hành trình kết hợp cảm biến IoT Cold Chain.</p>
          <p class="text-[11px] text-slate-700">&bull; Mở rộng đa ngôn ngữ phục vụ doanh nghiệp xuất nhập khẩu.</p>
        </div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Sẵn sàng ứng dụng thực tiễn cho doanh nghiệp kho vận và bán lẻ</span>
        <span>Slide 20 / 22</span>
      </div>
    </section>""",

    # Slide 21: Kết luận & Q&A
    """<section id="slide-21" class="slide-hidden h-full flex flex-col justify-between bg-gs1-navy text-white p-10">
      <div>
        <h2 class="text-3xl font-black uppercase tracking-tight text-white mb-4">KẾT LUẬN & PHIÊN HỎI ĐÁP (Q&A)</h2>
        <div class="space-y-3 text-sm text-sky-200 max-w-4xl">
          <p>&bull; <strong>Chuẩn GS1 + Modulo 10 Checksum:</strong> Ngăn chặn triệt để 100% lỗi cú pháp và sai lệch mã vạch.</p>
          <p>&bull; <strong>PhoBERT + MLP & Random Forest:</strong> Tối ưu hóa phân loại danh mục GPC Brick ngữ nghĩa tiếng Việt với tốc độ 12ms/SKU.</p>
          <p>&bull; <strong>Lọc trùng sự kiện & EPCIS 2.0:</strong> Đảm bảo dữ liệu truy xuất 5W1H chính xác, giảm thời gian thu hồi sản phẩm từ 3-7 ngày xuống &lt; 15 phút.</p>
          <p>&bull; <strong>Human-in-the-Loop & Active Learning:</strong> Giảm 88.5% thao tác thủ công, chỉ cần rà soát &lt; 1.5% ngoại lệ.</p>
        </div>
      </div>
      <div class="pt-6 border-t border-white/20 flex items-center justify-between">
        <div class="text-orange-400 font-extrabold text-base">XIN CHÂN THÀNH CẢM ƠN THẦY/CÔ VÀ CÁC BẠN ĐÃ LẮNG NGHE!</div>
        <span class="font-mono text-slate-300">Slide 21 / 22</span>
      </div>
    </section>""",

    # Slide 22: Tài liệu tham khảo
    """<section id="slide-22" class="slide-hidden h-full flex flex-col justify-between bg-white text-slate-800">
      <div class="bg-gs1-navy text-white px-8 py-3.5 flex items-center justify-between border-b-4 border-orange-500">
        <div><div class="text-[10px] uppercase font-bold text-orange-400">BỔ SUNG &bull; TÀI LIỆU THAM KHẢO HỌC THUẬT</div><h2 class="text-lg font-black">Danh Mục Tài Liệu Tham Khảo (References)</h2></div>
        <span class="px-2.5 py-1 rounded-lg bg-slate-500/20 text-slate-300 font-bold text-xs">TIÊU CHUẨN GỐC</span>
      </div>
      <div class="p-6 grid grid-cols-2 gap-3 my-auto text-xs">
        <div class="p-3 rounded-xl bg-slate-50 border"><strong class="text-blue-700 block">GS1 General Specifications 26.0 (01/2026)</strong><p class="text-[10.5px] text-slate-500">Quy chuẩn kỹ thuật cốt lõi về GTIN, SGTIN, SSCC, GLN, GRAI, GIAI, Application Identifiers.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border"><strong class="text-orange-600 block">GS1 Global Product Classification (GPC - 2026)</strong><p class="text-[10.5px] text-slate-500">Từ điển phân loại danh mục sản phẩm toàn cầu theo 4 cấp: Segment, Family, Class, Brick.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border"><strong class="text-emerald-700 block">GS1 EPCIS 2.0 & CBV 2.0 (06/2022)</strong><p class="text-[10.5px] text-slate-500">Khung kiến trúc sự kiện truy xuất 5W1H (JSON-LD & XML) và Core Business Vocabulary.</p></div>
        <div class="p-3 rounded-xl bg-slate-50 border"><strong class="text-purple-700 block">GS1 Tag Data Standard (TDS 2.3.0 - 10/2025)</strong><p class="text-[10.5px] text-slate-500">Quy định mã hóa mã nhận dạng EPC vào bộ nhớ thẻ Gen2 và cách chuyển đổi giữa các dạng mã.</p></div>
      </div>
      <div class="px-8 py-2.5 bg-slate-50 border-t border-slate-200 text-[11px] text-slate-500 flex justify-between">
        <span>Tra cứu trực tiếp tại kho lưu trữ chuẩn GS1 Standards Repository</span>
        <span>Slide 22 / 22</span>
      </div>
    </section>"""
]

full_slides_html = html_template.replace("__SLIDES_PLACEHOLDER__", "\n\n    ".join(slides_data))

with open(r"C:\Users\tan\.gemini\antigravity\scratch\gs1-ai-logistics\slides.html", "w", encoding="utf-8") as f:
    f.write(full_slides_html)

print(f"Successfully generated slides.html with {len(slides_data)} slides!")
