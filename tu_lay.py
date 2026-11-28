import json
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

PROGRESS_FILE = "tu_lay_progress.json"

CARDS = [
  {
    "id": 1,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "いらいら",
    "reading": "iraira",
    "meaning": "Bực bội, sốt ruột, cáu kỉnh",
    "example_jp": "渋滞でいらいらする",
    "example_vi": "Bực mình vì tắc đường"
  },
  {
    "id": 2,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "わくわく",
    "reading": "wakuwaku",
    "meaning": "Háo hức, hồi hộp mong chờ",
    "example_jp": "旅行が楽しみでわくわくする",
    "example_vi": "Háo hức mong chờ chuyến du lịch"
  },
  {
    "id": 3,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "どきどき",
    "reading": "dokidoki",
    "meaning": "Hồi hộp, tim đập thình thịch (lo lắng hoặc rung động)",
    "example_jp": "発表の前で胸がどきどきする",
    "example_vi": "Tim đập thình thịch trước khi thuyết trình"
  },
  {
    "id": 4,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "うきうき",
    "reading": "ukiuki",
    "meaning": "Vui vẻ, phơi phới, lâng lâng",
    "example_jp": "ボーナスが出てうきうきする",
    "example_vi": "Vui phơi phới vì nhận được thưởng"
  },
  {
    "id": 5,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "がっかり",
    "reading": "gakkari",
    "meaning": "Thất vọng, chán nản",
    "example_jp": "試験に落ちてがっかりした",
    "example_vi": "Thất vọng vì trượt kỳ thi"
  },
  {
    "id": 6,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "ほっと",
    "reading": "hotto",
    "meaning": "Thở phào nhẹ nhõm",
    "example_jp": "無事に終わってほっとした",
    "example_vi": "Thở phào nhẹ nhõm vì đã xong xuôi"
  },
  {
    "id": 7,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "ぼんやり",
    "reading": "bonyari",
    "meaning": "Lơ đãng, thẫn thờ; mờ nhạt",
    "example_jp": "窓の外をぼんやり眺める",
    "example_vi": "Nhìn lơ đãng ra ngoài cửa sổ"
  },
  {
    "id": 8,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "うっかり",
    "reading": "ukkari",
    "meaning": "Lơ đễnh, sơ ý, vô tình",
    "example_jp": "うっかり約束を忘れていた",
    "example_vi": "Sơ ý quên mất lời hẹn"
  },
  {
    "id": 9,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "しっかり",
    "reading": "shikkari",
    "meaning": "Chắc chắn, vững vàng, nghiêm túc",
    "example_jp": "基礎をしっかり勉強する",
    "example_vi": "Học chắc phần cơ bản"
  },
  {
    "id": 10,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "はっきり",
    "reading": "hakkiri",
    "meaning": "Rõ ràng, rành mạch",
    "example_jp": "意見をはっきり言う",
    "example_vi": "Nói rõ ý kiến"
  },
  {
    "id": 11,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "のんびり",
    "reading": "nonbiri",
    "meaning": "Thong thả, thảnh thơi, thư giãn",
    "example_jp": "休日は家でのんびり過ごす",
    "example_vi": "Ngày nghỉ thư giãn thong thả ở nhà"
  },
  {
    "id": 12,
    "category": "1. Trạng thái cảm xúc & Tính cách",
    "word": "すっきり",
    "reading": "sukkiri",
    "meaning": "Sảng khoái, nhẹ nhõm; gọn gàng",
    "example_jp": "運動して気分がすっきりした",
    "example_vi": "Tập thể dục xong tinh thần sảng khoái"
  },
  {
    "id": 13,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "こつこつ",
    "reading": "kotsukotsu",
    "meaning": "Kiên trì, cần mẫn, từng chút một",
    "example_jp": "毎日こつこつ単語を覚える",
    "example_vi": "Mỗi ngày kiên trì nhớ từ vựng"
  },
  {
    "id": 14,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "さっさと",
    "reading": "sassato",
    "meaning": "Nhanh chóng, dứt khoát (thường dùng để thúc giục)",
    "example_jp": "さっさと宿題を済ませなさい",
    "example_vi": "Làm xong bài tập nhanh lên"
  },
  {
    "id": 15,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "どんどん",
    "reading": "dondon",
    "meaning": "Liên tục, nhanh chóng, tiến triển mạnh",
    "example_jp": "日本語がどんどん上手になる",
    "example_vi": "Tiếng Nhật giỏi lên nhanh chóng"
  },
  {
    "id": 16,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "ぐずぐず",
    "reading": "guzuguzu",
    "meaning": "Lề mề, chần chừ, do dự",
    "example_jp": "ぐずぐずしていると遅れるよ",
    "example_vi": "Cứ lề mề là trễ giờ đấy"
  },
  {
    "id": 17,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "うろうろ",
    "reading": "urouro",
    "meaning": "Đi đi lại lại, lảng vảng (không mục đích)",
    "example_jp": "駅の周りをうろうろする",
    "example_vi": "Đi loanh quanh khu vực nhà ga"
  },
  {
    "id": 18,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "ぶらぶら",
    "reading": "burabura",
    "meaning": "Đi dạo thong dong; lủng lẳng; ăn không ngồi rồi",
    "example_jp": "公園をぶらぶら散歩する",
    "example_vi": "Đi dạo thong dong trong công viên"
  },
  {
    "id": 19,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "ばったり",
    "reading": "battari",
    "meaning": "Tình cờ chạm mặt",
    "example_jp": "駅で昔の友達にばったり会った",
    "example_vi": "Tình cờ gặp bạn cũ ở nhà ga"
  },
  {
    "id": 20,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "じっと",
    "reading": "jitto",
    "meaning": "Chằm chằm; ngồi yên không nhúc nhích",
    "example_jp": "先生の顔をじっと見る",
    "example_vi": "Nhìn chằm chằm vào mặt thầy giáo"
  },
  {
    "id": 21,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "そっと",
    "reading": "sotto",
    "meaning": "Nhẹ nhàng, khe khẽ, bí mật",
    "example_jp": "赤ちゃんが起きないようにそっと歩く",
    "example_vi": "Đi nhẹ nhàng để em bé không thức giấc"
  },
  {
    "id": 22,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "ぎっしり",
    "reading": "gisshiri",
    "meaning": "Chật ních, dày đặc, kín mít",
    "example_jp": "スケジュールがぎっしり詰まっている",
    "example_vi": "Lịch trình dày đặc kín mít"
  },
  {
    "id": 23,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "たっぷり",
    "reading": "tappuri",
    "meaning": "Đầy đủ, dồi dào, thoải mái",
    "example_jp": "野菜をたっぷり食べる",
    "example_vi": "Ăn thật nhiều rau"
  },
  {
    "id": 24,
    "category": "2. Hành động & Thói quen làm việc",
    "word": "ぴったり",
    "reading": "pittari",
    "meaning": "Vừa khít, chính xác, hợp nhau",
    "example_jp": "この靴はサイズぴったりだ",
    "example_vi": "Đôi giày này vừa khít cỡ chân"
  },
  {
    "id": 25,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "ぐっすり",
    "reading": "gussuri",
    "meaning": "Ngủ say giấc",
    "example_jp": "昨夜はぐっすり眠れた",
    "example_vi": "Tối qua tôi đã ngủ rất say"
  },
  {
    "id": 26,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "うとうと",
    "reading": "utouto",
    "meaning": "Ngủ gật, thiu thiu ngủ",
    "example_jp": "授業中にうとうとする",
    "example_vi": "Ngủ gật trong giờ học"
  },
  {
    "id": 27,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "ふらふら",
    "reading": "furafura",
    "meaning": "Choáng váng, loạng choạng; không kiên định",
    "example_jp": "熱があって頭がふらふらする",
    "example_vi": "Bị sốt nên đầu óc choáng váng"
  },
  {
    "id": 28,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "ずきずき",
    "reading": "zukizuki",
    "meaning": "Đau nhức nhối, đau giật từng cơn (đầu, răng)",
    "example_jp": "虫歯がずきずき痛む",
    "example_vi": "Răng sâu đau nhức nhối"
  },
  {
    "id": 29,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "ぺこぺこ",
    "reading": "pekopeko",
    "meaning": "Đói meo, bụng đói cồn cào; cúi rạp người",
    "example_jp": "お腹がぺこぺこだ",
    "example_vi": "Bụng đói meo rồi"
  },
  {
    "id": 30,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "へとへと",
    "reading": "hetoheto",
    "meaning": "Kiệt sức, mệt rã rời",
    "example_jp": "残業続きでへとへとだ",
    "example_vi": "Tăng ca liên tục nên mệt rã rời"
  },
  {
    "id": 31,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "くたくた",
    "reading": "kutakuta",
    "meaning": "Mệt bở hơi tai; mềm nhũn (đồ ăn nấu kỹ)",
    "example_jp": "一日中歩いてくたくたになった",
    "example_vi": "Đi bộ cả ngày nên mệt bở hơi tai"
  },
  {
    "id": 32,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "すやすや",
    "reading": "suyasuya",
    "meaning": "Ngủ ngon lành, yên bình (thường dùng cho trẻ nhỏ)",
    "example_jp": "赤ちゃんがすやすや寝ている",
    "example_vi": "Em bé đang ngủ ngon lành"
  },
  {
    "id": 33,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "びっしょり",
    "reading": "bisshori",
    "meaning": "Ướt đẫm, ướt sũng (mồ hôi, nước mưa)",
    "example_jp": "汗でシャツがびっしょりだ",
    "example_vi": "Áo sơ mi ướt đẫm mồ hôi"
  },
  {
    "id": 34,
    "category": "3. Trạng thái cơ thể & Sức khỏe",
    "word": "さっぱり",
    "reading": "sappari",
    "meaning": "Thanh đạm, sảng khoái; hoàn toàn không (đi với phủ định)",
    "example_jp": "シャワーを浴びてさっぱりした",
    "example_vi": "Tắm xong thấy sảng khoái hẳn"
  },
  {
    "id": 35,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "ぴかぴか",
    "reading": "pikapika",
    "meaning": "Sáng loáng, lấp lánh, mới tinh",
    "example_jp": "靴をぴかぴかに磨く",
    "example_vi": "Đánh giày sáng bóng"
  },
  {
    "id": 36,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "きらきら",
    "reading": "kirakira",
    "meaning": "Lấp lánh, rực rỡ (ánh sao, mặt nước)",
    "example_jp": "星がきらきら光っている",
    "example_vi": "Ngôi sao đang tỏa sáng lấp lánh"
  },
  {
    "id": 37,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "つるつる",
    "reading": "tsurutsuru",
    "meaning": "Trơn trượt, nhẵn bóng",
    "example_jp": "氷で道がつるつる滑る",
    "example_vi": "Đường đóng băng trơn trượt"
  },
  {
    "id": 38,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "ざらざら",
    "reading": "zarazara",
    "meaning": "Thô ráp, sần sùi",
    "example_jp": "砂がついて手がざらざらする",
    "example_vi": "Dính cát nên tay thấy nhám/ráp"
  },
  {
    "id": 39,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "べたべた",
    "reading": "betabeta",
    "meaning": "Dính nhớp nháp; quấn quýt quá mức",
    "example_jp": "汗で体がべたべたする",
    "example_vi": "Người dính nhớp nháp vì mồ hôi"
  },
  {
    "id": 40,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "さらさら",
    "reading": "sarasara",
    "meaning": "Mềm mượt, suôn mượt; khô ráo, trôi chảy",
    "example_jp": "髪がさらさらしている",
    "example_vi": "Tóc suôn mượt"
  },
  {
    "id": 41,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "ふわふわ",
    "reading": "fuwafuwa",
    "meaning": "Bồng bềnh, mềm mại, xốp nhẹ",
    "example_jp": "雲がふわふわ浮かんでいる",
    "example_vi": "Mây trôi bồng bềnh"
  },
  {
    "id": 42,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "ぼろぼろ",
    "reading": "boroboro",
    "meaning": "Rách nát, tả tơi; rơi lả tả",
    "example_jp": "古くて服がぼろぼろだ",
    "example_vi": "Cũ quá nên quần áo rách tả tơi"
  },
  {
    "id": 43,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "ざあざあ",
    "reading": "zaazaa",
    "meaning": "Mưa rào rào, mưa nặng hạt",
    "example_jp": "雨がざあざあ降っている",
    "example_vi": "Mưa đang rơi rào rào"
  },
  {
    "id": 44,
    "category": "4. Mô tả sự vật, bề mặt & Thời tiết",
    "word": "じめじめ",
    "reading": "jimejime",
    "meaning": "Ẩm ướt, nồm ẩm; tính cách u ám",
    "example_jp": "梅雨の時期はじめじめする",
    "example_vi": "Mùa mưa thời tiết rất ẩm ướt"
  },
  {
    "id": 45,
    "category": "5. Mức độ & Âm thanh",
    "word": "だんだん",
    "reading": "dandan",
    "meaning": "Dần dần, từng bước một",
    "example_jp": "だんだん暖かくなってきた",
    "example_vi": "Trời dần dần ấm lên rồi"
  },
  {
    "id": 46,
    "category": "5. Mức độ & Âm thanh",
    "word": "ますます",
    "reading": "masumasu",
    "meaning": "Ngày càng, càng thêm",
    "example_jp": "これからますます寒くなる",
    "example_vi": "Từ giờ trời sẽ ngày càng lạnh hơn"
  },
  {
    "id": 47,
    "category": "5. Mức độ & Âm thanh",
    "word": "たまたま",
    "reading": "tamatama",
    "meaning": "Tình cờ, ngẫu nhiên",
    "example_jp": "たまたまテレビで見かけた",
    "example_vi": "Tình cờ bắt gặp trên tivi"
  },
  {
    "id": 48,
    "category": "5. Mức độ & Âm thanh",
    "word": "めっきり",
    "reading": "mekkiri",
    "meaning": "Rõ rệt, hẳn đi (thường dùng cho thời tiết, sức khỏe)",
    "example_jp": "最近めっきり寒くなった",
    "example_vi": "Gần đây trời lạnh đi rõ rệt"
  },
  {
    "id": 49,
    "category": "5. Mức độ & Âm thanh",
    "word": "ぺらぺら",
    "reading": "perapera",
    "meaning": "Lưu loát, trôi chảy (ngoại ngữ); mỏng dính",
    "example_jp": "英語がぺらぺら話せる",
    "example_vi": "Nói tiếng Anh lưu loát"
  },
  {
    "id": 50,
    "category": "5. Mức độ & Âm thanh",
    "word": "しいんと",
    "reading": "shiinto",
    "meaning": "Yên tĩnh tuyệt đối, im phăng phắc",
    "example_jp": "教室がしいんと静まり返る",
    "example_vi": "Lớp học im phăng phắc"
  }
]

CATEGORIES = [
    "Tất cả (50 từ)",
    "1. Trạng thái cảm xúc & Tính cách",
    "2. Hành động & Thói quen làm việc",
    "3. Trạng thái cơ thể & Sức khỏe",
    "4. Mô tả sự vật, bề mặt & Thời tiết",
    "5. Mức độ & Âm thanh",
]


class TuLayFlashcardApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Flashcard Từ Láy Tiếng Nhật (50 từ)")
        self.root.geometry("780x540")
        self.root.minsize(700, 480)
        self.root.configure(bg="#f1f5f9")

        self.mastered_ids = self.load_progress()
        self.deck = list(CARDS)
        self.index = 0
        self.is_flipped = False

        self.reverse_mode = tk.BooleanVar(value=False)
        self.only_unmastered = tk.BooleanVar(value=False)
        self.category_var = tk.StringVar(value=CATEGORIES[0])
        self.search_var = tk.StringVar()

        self._build_ui()
        self._bind_shortcuts()
        self.apply_filters()

    def load_progress(self) -> set:
        if os.path.exists(PROGRESS_FILE):
            try:
                with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return set(data.get("mastered", []))
            except (json.JSONDecodeError, OSError):
                return set()
        return set()

    def save_progress(self):
        try:
            with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
                json.dump(
                    {"mastered": sorted(self.mastered_ids)},
                    f,
                    ensure_ascii=False,
                    indent=2,
                )
        except OSError:
            pass

    def _build_ui(self):
        top_bar = tk.Frame(self.root, bg="#f1f5f9")
        top_bar.pack(fill="x", padx=24, pady=(14, 6))

        tk.Label(
            top_bar, text="Chủ đề:", font=("Segoe UI", 10), bg="#f1f5f9", fg="#334155"
        ).pack(side="left")

        cat_box = ttk.Combobox(
            top_bar,
            textvariable=self.category_var,
            values=CATEGORIES,
            state="readonly",
            width=30,
        )
        cat_box.pack(side="left", padx=(6, 14))
        cat_box.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        tk.Checkbutton(
            top_bar,
            text="Chưa thuộc",
            variable=self.only_unmastered,
            command=self.apply_filters,
            bg="#f1f5f9",
            font=("Segoe UI", 10),
        ).pack(side="left", padx=(0, 10))

        tk.Checkbutton(
            top_bar,
            text="Đảo mặt (Nghĩa → Từ láy)",
            variable=self.reverse_mode,
            command=self.on_toggle_reverse,
            bg="#f1f5f9",
            font=("Segoe UI", 10),
        ).pack(side="left")

        info_bar = tk.Frame(self.root, bg="#f1f5f9")
        info_bar.pack(fill="x", padx=24, pady=(2, 8))

        self.progress_label = tk.Label(
            info_bar, text="", font=("Segoe UI", 11, "bold"), bg="#f1f5f9", fg="#1e293b"
        )
        self.progress_label.pack(side="left")

        self.mastered_label = tk.Label(
            info_bar, text="", font=("Segoe UI", 10, "bold"), bg="#f1f5f9", fg="#16a34a"
        )
        self.mastered_label.pack(side="left", padx=(16, 0))

        search_frame = tk.Frame(info_bar, bg="#f1f5f9")
        search_frame.pack(side="right")
        tk.Label(
            search_frame, text="Tìm:", font=("Segoe UI", 10), bg="#f1f5f9", fg="#475569"
        ).pack(side="left")
        search_entry = tk.Entry(
            search_frame, textvariable=self.search_var, width=20, font=("Segoe UI", 10)
        )
        search_entry.pack(side="left", padx=(4, 0))
        search_entry.bind("<KeyRelease>", lambda e: self.apply_filters())

        # Khung thẻ Flashcard
        self.card_frame = tk.Frame(
            self.root, bg="#ffffff", bd=1, relief="solid", cursor="hand2"
        )
        self.card_frame.pack(fill="both", expand=True, padx=24, pady=6)
        self.card_frame.bind("<Button-1>", lambda e: self.flip_card())

        self.card_top = tk.Frame(self.card_frame, bg="#ffffff")
        self.card_top.pack(fill="x", padx=18, pady=(14, 0))
        self.card_top.bind("<Button-1>", lambda e: self.flip_card())

        self.id_badge = tk.Label(
            self.card_top,
            text="",
            font=("Segoe UI", 10, "bold"),
            bg="#e2e8f0",
            fg="#334155",
            padx=8,
            pady=2,
        )
        self.id_badge.pack(side="left")

        self.side_label = tk.Label(
            self.card_top, text="", font=("Segoe UI", 10, "bold"), bg="#ffffff"
        )
        self.side_label.pack(side="left", padx=12)
        self.side_label.bind("<Button-1>", lambda e: self.flip_card())

        self.status_badge = tk.Label(
            self.card_top, text="", font=("Segoe UI", 9, "bold"), padx=8, pady=2
        )
        self.status_badge.pack(side="right")

        self.category_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 9),
            bg="#ffffff",
            fg="#64748b",
        )
        self.category_label.pack(pady=(6, 0))
        self.category_label.bind("<Button-1>", lambda e: self.flip_card())

        self.center_box = tk.Frame(self.card_frame, bg="#ffffff")
        self.center_box.pack(expand=True, fill="both", padx=28)
        self.center_box.bind("<Button-1>", lambda e: self.flip_card())

        self.primary_text = tk.Label(
            self.center_box,
            text="",
            font=("Yu Gothic UI", 42, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            wraplength=660,
            justify="center",
        )
        self.primary_text.pack(expand=True, anchor="s", pady=(8, 6))
        self.primary_text.bind("<Button-1>", lambda e: self.flip_card())

        self.reading_label = tk.Label(
            self.center_box,
            text="",
            font=("Segoe UI", 13, "italic"),
            bg="#ffffff",
            fg="#64748b",
            justify="center",
        )
        self.reading_label.pack(pady=(0, 8))
        self.reading_label.bind("<Button-1>", lambda e: self.flip_card())

        self.example_jp_label = tk.Label(
            self.center_box,
            text="",
            font=("Yu Gothic UI", 16, "bold"),
            bg="#ffffff",
            fg="#1e40af",
            wraplength=660,
            justify="center",
        )
        self.example_jp_label.pack(pady=(4, 2))
        self.example_jp_label.bind("<Button-1>", lambda e: self.flip_card())

        self.example_vi_label = tk.Label(
            self.center_box,
            text="",
            font=("Segoe UI", 12),
            bg="#ffffff",
            fg="#334155",
            wraplength=660,
            justify="center",
        )
        self.example_vi_label.pack(expand=True, anchor="n", pady=(0, 8))
        self.example_vi_label.bind("<Button-1>", lambda e: self.flip_card())

        self.hint_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 10, "italic"),
            bg="#ffffff",
            fg="#64748b",
        )
        self.hint_label.pack(pady=(0, 14))
        self.hint_label.bind("<Button-1>", lambda e: self.flip_card())

        # Nút điều khiển
        controls = tk.Frame(self.root, bg="#f1f5f9")
        controls.pack(pady=(8, 6))

        btn_cfg = {
            "font": ("Segoe UI", 10, "bold"),
            "width": 15,
            "pady": 6,
            "cursor": "hand2",
        }

        tk.Button(controls, text="← Trước", command=self.prev_card, **btn_cfg).grid(
            row=0, column=0, padx=5
        )
        tk.Button(
            controls,
            text="Lật thẻ (Space)",
            command=self.flip_card,
            bg="#2563eb",
            fg="white",
            **btn_cfg,
        ).grid(row=0, column=1, padx=5)
        tk.Button(controls, text="Tiếp →", command=self.next_card, **btn_cfg).grid(
            row=0, column=2, padx=5
        )
        self.master_btn = tk.Button(
            controls,
            text="✓ Đã thuộc (M)",
            command=self.toggle_mastered,
            bg="#16a34a",
            fg="white",
            **btn_cfg,
        )
        self.master_btn.grid(row=0, column=3, padx=5)

        sub_controls = tk.Frame(self.root, bg="#f1f5f9")
        sub_controls.pack(pady=(2, 14))

        sub_cfg = {"font": ("Segoe UI", 9), "padx": 10, "pady": 4, "cursor": "hand2"}
        tk.Button(
            sub_controls, text="🔀 Trộn thẻ (S)", command=self.shuffle_cards, **sub_cfg
        ).pack(side="left", padx=5)
        tk.Button(
            sub_controls,
            text="↺ Sắp xếp lại 1→50",
            command=self.reset_order,
            **sub_cfg,
        ).pack(side="left", padx=5)
        tk.Button(
            sub_controls,
            text="🗑 Reset tiến độ",
            command=self.reset_progress,
            **sub_cfg,
        ).pack(side="left", padx=5)

    def _bind_shortcuts(self):
        def guard(fn):
            def handler(event):
                if isinstance(event.widget, tk.Entry):
                    return
                fn()

            return handler

        self.root.bind("<space>", guard(self.flip_card))
        self.root.bind("<Right>", guard(self.next_card))
        self.root.bind("<Left>", guard(self.prev_card))
        self.root.bind("m", guard(self.toggle_mastered))
        self.root.bind("M", guard(self.toggle_mastered))
        self.root.bind("s", guard(self.shuffle_cards))
        self.root.bind("S", guard(self.shuffle_cards))

    def apply_filters(self):
        selected_cat = self.category_var.get()
        keyword = self.search_var.get().strip().lower()

        filtered = []
        for card in CARDS:
            if selected_cat != CATEGORIES[0] and card["category"] != selected_cat:
                continue
            if self.only_unmastered.get() and card["id"] in self.mastered_ids:
                continue
            if keyword:
                haystack = " ".join(
                    [
                        str(card["id"]),
                        card["word"],
                        card["reading"],
                        card["meaning"],
                        card["example_jp"],
                        card["example_vi"],
                    ]
                ).lower()
                if keyword not in haystack:
                    continue
            filtered.append(card)

        self.deck = filtered
        self.index = 0
        self.is_flipped = False
        self.render_card()

    def on_toggle_reverse(self):
        self.is_flipped = False
        self.render_card()

    def _set_card_bg(self, bg: str):
        for widget in (
            self.card_frame,
            self.card_top,
            self.category_label,
            self.center_box,
            self.side_label,
            self.primary_text,
            self.reading_label,
            self.example_jp_label,
            self.example_vi_label,
            self.hint_label,
        ):
            widget.config(bg=bg)

    def render_card(self):
        self.mastered_label.config(
            text=f"Đã thuộc: {len(self.mastered_ids)} / {len(CARDS)}"
        )

        if not self.deck:
            self._set_card_bg("#ffffff")
            self.progress_label.config(text="Thẻ 0 / 0")
            self.id_badge.config(text="#--")
            self.side_label.config(text="KHÔNG CÓ THẺ PHÙ HỢP", fg="#64748b")
            self.status_badge.config(text="", bg="#ffffff")
            self.category_label.config(text="")
            self.primary_text.config(
                text="Không còn thẻ nào trong bộ lọc hiện tại.",
                font=("Segoe UI", 15, "bold"),
                fg="#64748b",
            )
            self.reading_label.config(text="")
            self.example_jp_label.config(text="")
            self.example_vi_label.config(
                text="Hãy đổi chủ đề hoặc bỏ lọc 'Chưa thuộc'."
            )
            self.hint_label.config(text="")
            return

        card = self.deck[self.index]
        is_mastered = card["id"] in self.mastered_ids

        self.progress_label.config(text=f"Thẻ {self.index + 1} / {len(self.deck)}")
        self.id_badge.config(text=f"#{card['id']}")
        self.category_label.config(text=card["category"])

        if is_mastered:
            self.status_badge.config(text="✓ Đã thuộc", bg="#dcfce7", fg="#15803d")
            self.master_btn.config(text="✗ Bỏ đã thuộc (M)", bg="#f59e0b")
        else:
            self.status_badge.config(text="Chưa thuộc", bg="#fee2e2", fg="#b91c1c")
            self.master_btn.config(text="✓ Đã thuộc (M)", bg="#16a34a")

        reverse = self.reverse_mode.get()

        if not self.is_flipped:
            self._set_card_bg("#ffffff")
            if not reverse:
                self.side_label.config(text="MẶT TRƯỚC • TỪ LÁY", fg="#2563eb")
                self.primary_text.config(
                    text=card["word"],
                    font=("Yu Gothic UI", 44, "bold"),
                    fg="#0f172a",
                )
                self.reading_label.config(text="")
                self.example_jp_label.config(text="")
                self.example_vi_label.config(text="")
            else:
                self.side_label.config(text="MẶT TRƯỚC • NGHĨA TIẾNG VIỆT", fg="#2563eb")
                self.primary_text.config(
                    text=card["meaning"],
                    font=("Segoe UI", 22, "bold"),
                    fg="#0f766e",
                )
                self.reading_label.config(text="")
                self.example_jp_label.config(text="")
                self.example_vi_label.config(text="")
            self.hint_label.config(
                text="(Bấm vào thẻ hoặc nhấn Space để lật xem mặt sau)"
            )
        else:
            self._set_card_bg("#f0fdf4")
            if not reverse:
                self.side_label.config(
                    text="MẶT SAU • NGHĨA & VÍ DỤ", fg="#16a34a"
                )
                self.primary_text.config(
                    text=card["meaning"],
                    font=("Segoe UI", 21, "bold"),
                    fg="#0f766e",
                )
                self.reading_label.config(
                    text=f"{card['word']} ({card['reading']})"
                )
                self.example_jp_label.config(text=f"Ví dụ: {card['example_jp']}")
                self.example_vi_label.config(text=f"({card['example_vi']})")
            else:
                self.side_label.config(
                    text="MẶT SAU • TỪ LÁY & VÍ DỤ", fg="#16a34a"
                )
                self.primary_text.config(
                    text=card["word"],
                    font=("Yu Gothic UI", 38, "bold"),
                    fg="#0f172a",
                )
                self.reading_label.config(text=f"({card['reading']})")
                self.example_jp_label.config(text=f"Ví dụ: {card['example_jp']}")
                self.example_vi_label.config(text=f"({card['example_vi']})")
            self.hint_label.config(
                text="(Nhấn M để đánh dấu Đã thuộc • ← / → để chuyển thẻ)"
            )

    def flip_card(self):
        if not self.deck:
            return
        self.is_flipped = not self.is_flipped
        self.render_card()

    def next_card(self):
        if not self.deck:
            return
        self.index = (self.index + 1) % len(self.deck)
        self.is_flipped = False
        self.render_card()

    def prev_card(self):
        if not self.deck:
            return
        self.index = (self.index - 1) % len(self.deck)
        self.is_flipped = False
        self.render_card()

    def toggle_mastered(self):
        if not self.deck:
            return
        card_id = self.deck[self.index]["id"]
        if card_id in self.mastered_ids:
            self.mastered_ids.remove(card_id)
        else:
            self.mastered_ids.add(card_id)
        self.save_progress()

        if self.only_unmastered.get() and card_id in self.mastered_ids:
            self.deck.pop(self.index)
            if self.deck:
                self.index %= len(self.deck)
            else:
                self.index = 0
            self.is_flipped = False

        self.render_card()

    def shuffle_cards(self):
        if not self.deck:
            return
        random.shuffle(self.deck)
        self.index = 0
        self.is_flipped = False
        self.render_card()

    def reset_order(self):
        self.apply_filters()

    def reset_progress(self):
        if messagebox.askyesno(
            "Xác nhận", "Xóa toàn bộ tiến độ 'Đã thuộc' để học lại từ đầu?"
        ):
            self.mastered_ids.clear()
            self.save_progress()
            self.apply_filters()


if __name__ == "__main__":
    root = tk.Tk()
    app = TuLayFlashcardApp(root)
    root.mainloop()
