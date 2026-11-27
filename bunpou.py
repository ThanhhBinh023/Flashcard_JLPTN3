import json
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

PROGRESS_FILE = "grammar_progress.json"

CARDS = [{'id': 1, 'jp': '～たばかり', 'vi': 'Vừa mới làm'},
 {'id': 2, 'jp': '～ようになる', 'vi': 'Trở nên, cố gắng làm'},
 {'id': 3, 'jp': '～ことになる', 'vi': 'Được quyết định, được sắp xếp là, trở nên'},
 {'id': 4, 'jp': 'とても～ない', 'vi': 'Không thể nào mà'},
 {'id': 5, 'jp': '～らしい', 'vi': 'Có vẻ là, dường như là'},
 {'id': 6, 'jp': '～て初めて', 'vi': 'Có ~ mới'},
 {'id': 7, 'jp': '～ないで', 'vi': 'Xin đừng ~'},
 {'id': 8, 'jp': '～によって', 'vi': 'Do, vì, bởi, tùy vào'},
 {'id': 9, 'jp': '～のような', 'vi': 'Giống như, như là~'},
 {'id': 10, 'jp': '～ば～ほど', 'vi': 'Càng ~ càng~'},
 {'id': 11, 'jp': '～N+ばかり', 'vi': 'Toàn là, chỉ là ~'},
 {'id': 12, 'jp': '～は～で有名', 'vi': 'Nổi tiếng với, vì ~'},
 {'id': 13, 'jp': 'Ｎ＋を始め', 'vi': 'Trước tiền là, trước hết là'},
 {'id': 14, 'jp': '～的', 'vi': 'Mang tính ~'},
 {'id': 15, 'jp': '～は～くらいです', 'vi': 'Khoảng cỡ, đến mức, như là ~'},
 {'id': 16, 'jp': '～さえ～ば', 'vi': 'Chỉ cần, ngay cả, thậm chí'},
 {'id': 17, 'jp': '～ほど/ ～くらい/～ぐらい', 'vi': 'Đến mức, nhất là, như là'},
 {'id': 18, 'jp': '～まま', 'vi': 'Cứ để nguyên, giữ nguyên'},
 {'id': 19, 'jp': '～わざわざ', 'vi': 'Có nhã ý, có thành ý'},
 {'id': 20, 'jp': '～としたら', 'vi': 'Giả sử, nếu là'},
 {'id': 21, 'jp': '～たものだ', 'vi': 'Thường hay'},
 {'id': 22, 'jp': '～たて', 'vi': 'Vừa mới'},
 {'id': 23, 'jp': '～ぐらい', 'vi': 'Đến mức, đến độ, khoảng'},
 {'id': 24, 'jp': '～かえって', 'vi': 'Ngược lại, trái lại'},
 {'id': 25, 'jp': '～には～の～がある', 'vi': 'Đối với ~ sẽ có'},
 {'id': 26, 'jp': '～っぽい', 'vi': 'Như là, giống như'},
 {'id': 27, 'jp': 'まさか', 'vi': 'Chắc chắn rằng ~ không'},
 {'id': 28, 'jp': '～まい', 'vi': 'Quyết không, không định'},
 {'id': 29, 'jp': '～きり', 'vi': 'Kể từ khi, sau khi'},
 {'id': 30, 'jp': '～いったい', 'vi': 'Hẳn là'},
 {'id': 31, 'jp': '～ふりをする', 'vi': 'Giả vờ, giả bộ'},
 {'id': 32, 'jp': '～どうやら', 'vi': 'Hình như, giống như là, cuối cùng'},
 {'id': 33, 'jp': '～おかげで/ ～おかげだ', 'vi': 'Nhờ ơn'},
 {'id': 34, 'jp': '～さらに', 'vi': 'Thêm nữa, hơn nữa'},
 {'id': 35, 'jp': '～すでに', 'vi': 'Đã rồi, hoàn thành'},
 {'id': 36, 'jp': '～つい', 'vi': 'Lỡ'},
 {'id': 37, 'jp': '～むしろ', 'vi': 'Trái lại, ngược lại'},
 {'id': 38, 'jp': '～になれる', 'vi': 'Trở nên, trở thành'},
 {'id': 39, 'jp': '～なかなか ～ない', 'vi': 'Mãi không'},
 {'id': 40, 'jp': '～ために', 'vi': 'Vì, để vì (vì lợi ích)'},
 {'id': 41, 'jp': '～ずに', 'vi': 'Không làm'},
 {'id': 42, 'jp': '～によると/～によれば', 'vi': 'Dựa theo'},
 {'id': 43, 'jp': '～かわりに', 'vi': 'Thay cho, đổi lại'},
 {'id': 44, 'jp': '～ようにする', 'vi': 'Chắc chắn làm, cố làm'},
 {'id': 45, 'jp': '～始める', 'vi': 'Sẽ bắt đầu'},
 {'id': 46, 'jp': '～ても', 'vi': 'Cho dù ~cũng'},
 {'id': 47, 'jp': '～として', 'vi': 'Với tư cách là, xem như là'},
 {'id': 48, 'jp': '～ように', 'vi': 'Để (phòng tránh)'},
 {'id': 49, 'jp': '～こそ/ ～からそこ', 'vi': 'Chính vì'},
 {'id': 50, 'jp': '～どうしても', 'vi': 'Dù thế nào cũng, nhất định'},
 {'id': 51, 'jp': '～がちだ/ ～がちの', 'vi': 'Có khuynh hướng, thường là'},
 {'id': 52, 'jp': '～せいぜい', 'vi': 'Tối đa, không hơn được nữa'},
 {'id': 53, 'jp': '～に限る', 'vi': 'Chỉ có, chỉ giới hạn ở'},
 {'id': 54, 'jp': '～とともに', 'vi': 'Cùng với, đi kèm, càng ~ càng'},
 {'id': 55, 'jp': '～たび（に）', 'vi': 'Mỗi khi, mỗi lần'},
 {'id': 56, 'jp': '～に過ぎない', 'vi': 'Chỉ là, khôn hơn'},
 {'id': 57, 'jp': '～げ', 'vi': 'Có vẻ'},
 {'id': 58, 'jp': '～つもりで', 'vi': 'Có ý định'},
 {'id': 59, 'jp': '～Vるうちに/V～ないうち', 'vi': 'Trong lúc, trong lúc chưa'},
 {'id': 60, 'jp': '～うる、える', 'vi': 'Có thể, đạt được'},
 {'id': 61, 'jp': '～たとたん（に）', 'vi': 'Ngay sau đó'},
 {'id': 62, 'jp': '～ばかりに', 'vi': 'Chỉ vì'},
 {'id': 63, 'jp': '～だけあって/～だけに/だけ/～だけの', 'vi': 'Quả đúng là, tương xứng với'},
 {'id': 64, 'jp': '～だらけ', 'vi': 'Toàn là, đầy là'},
 {'id': 65, 'jp': '～っけ', 'vi': 'Đúng không'},
 {'id': 66, 'jp': '～っこない', 'vi': 'Tuyệt đối không'},
 {'id': 67, 'jp': '～っぱい', 'vi': 'Thấy như là'},
 {'id': 68, 'jp': '～ついでに', 'vi': 'Nhân tiện'},
 {'id': 69, 'jp': '～つつある', 'vi': 'Dần dần đang'},
 {'id': 70, 'jp': '～つつも/ ～つつ', 'vi': 'Trong khi, đang'},
 {'id': 71, 'jp': '～て以来', 'vi': 'Kể từ, suốt từ'},
 {'id': 72, 'jp': '～てからでないと /からでなければ', 'vi': 'Nếu không ~ thì cũng không'},
 {'id': 73, 'jp': '～てしかたがない', 'vi': 'Không thể chịu được'},
 {'id': 74, 'jp': '～てたまらない/ ～てしようがない', 'vi': 'Rất, Không thể chịu được'},
 {'id': 75, 'jp': '～でさえ/～さえ', 'vi': 'Đến cả'},
 {'id': 76, 'jp': '～てならい', 'vi': 'Hết sức, vô cùng, chịu không nổi'},
 {'id': 77, 'jp': '～ということだ', 'vi': 'Nghe thấy nói là'},
 {'id': 78, 'jp': '～というものだ', 'vi': 'Nhằm, có nội dung'},
 {'id': 79, 'jp': '～というものでもない / ～というものではない', 'vi': 'Không thể nói hết'},
 {'id': 80, 'jp': '～というより', 'vi': 'Hơn là nói'},
 {'id': 81, 'jp': '～と言えば/というと', 'vi': 'Nói về'},
 {'id': 82, 'jp': '～と言ったら', 'vi': 'Nói đến'},
 {'id': 83, 'jp': '～と言っても', 'vi': 'Dù nói là ~ nhưng'},
 {'id': 84, 'jp': '～としたら/～とすれば', 'vi': 'Nếu'},
 {'id': 85, 'jp': '～ないことには', 'vi': 'Nếu không~'},
 {'id': 86, 'jp': '～ながら（も）', 'vi': 'ấy thế mà, tuy nhiên'},
 {'id': 87, 'jp': '～など/なんか/なんて', 'vi': 'Cỡ như, đến như, chẳn hạn như'},
 {'id': 88, 'jp': '～にあって', 'vi': 'Vì'},
 {'id': 89, 'jp': '～に応じて', 'vi': 'ứng với, đối với'},
 {'id': 90, 'jp': '～における/ ～において', 'vi': 'ở, tại, trong'},
 {'id': 91, 'jp': '～にかかわらず/ ～かかわりなく', 'vi': 'Bất chấp, không liên quan'},
 {'id': 92, 'jp': '～に代わって', 'vi': 'Thay cho'},
 {'id': 93, 'jp': '～に関する/に関して', 'vi': 'Liên quan về'},
 {'id': 94, 'jp': '～に従って', 'vi': 'Cùng với, dựa theo'},
 {'id': 95, 'jp': '～にしろ/ ～にしても/～にせよ', 'vi': 'Dẫu là'},
 {'id': 96, 'jp': '～に対する', 'vi': 'Đối với'},
 {'id': 97, 'jp': '～に違いない', 'vi': 'Nhất định, chắc chắn'},
 {'id': 98, 'jp': '～について', 'vi': 'Về việc'},
 {'id': 99, 'jp': '～につれて', 'vi': 'Cùng với'},
 {'id': 100, 'jp': '～にとって', 'vi': 'Đối với'},
 {'id': 101, 'jp': '～にともなって', 'vi': 'Cùng với, càng ~ càng ~'},
 {'id': 102, 'jp': '～に反する', 'vi': 'Trái lại'},
 {'id': 103, 'jp': '～にわたる/にわたって', 'vi': 'Suốt, trải suốt, trải khắp'},
 {'id': 104, 'jp': '～はともかく（として）', 'vi': 'Để sau, khoan bàn'},
 {'id': 105, 'jp': '～はもとより/～はもちろん', 'vi': 'Không chỉ, nói chi'},
 {'id': 106, 'jp': '～はぬきにして/ をぬぎにして', 'vi': 'Hãy bỏ ~ ra, bỏ đi'},
 {'id': 107, 'jp': '～反面/ ～半面', 'vi': 'Ngược lại, mặt khác'},
 {'id': 108, 'jp': '～Ｖることだ/ Ｖないことだ', 'vi': 'Nên làm V/ không nên làm V'},
 {'id': 109, 'jp': '～べき/～べきではない', 'vi': 'Nên, không nên'},
 {'id': 110, 'jp': '～向きだ/～向きに/～向きの', 'vi': 'Phù hợp, dành cho'},
 {'id': 111, 'jp': '～向けだ/～向けに/～向けの', 'vi': 'Thích hợp với'},
 {'id': 112, 'jp': '～も～なら～も、も～ば～も', 'vi': 'Cũng ~ cũng'},
 {'id': 113, 'jp': '～やら～やら', 'vi': 'Nào là ~ nào là'},
 {'id': 114, 'jp': '～よりほかない', 'vi': 'Chẳng còn cách nào khác'},
 {'id': 115, 'jp': '～わけない', 'vi': 'Lẽ nào lại, làm sao ~ được'},
 {'id': 116, 'jp': '～わけだ', 'vi': 'Phải rồi, là vì'},
 {'id': 117, 'jp': '～わけではない/ ～わけでもない', 'vi': 'Không nhất thiết là, không phải'},
 {'id': 118, 'jp': '～わけはない/わけがない', 'vi': 'Nên không thể, làm không được'},
 {'id': 119, 'jp': '～わけにはいかない/ ～わけにもいかない', 'vi': 'Phải'},
 {'id': 120, 'jp': '～を中心に（して）/～中心として', 'vi': 'Lấy ~ làm trung tâm'},
 {'id': 121, 'jp': '～をつうじて/～をとおして', 'vi': 'Thông qua'},
 {'id': 122, 'jp': '～を問わず/ ～は問わず', 'vi': 'Không liên quan đến'},
 {'id': 123, 'jp': '～だけしか～ない', 'vi': 'Chỉ'},
 {'id': 124, 'jp': '～てごらん（なさい）', 'vi': 'Thử làm'},
 {'id': 125, 'jp': '～ものだ/ ～もんだ', 'vi': 'Thường là'},
 {'id': 126, 'jp': '～ものだから/ もので', 'vi': 'Vì'},
 {'id': 127, 'jp': '～ものか', 'vi': 'Nhất định không làm thế'},
 {'id': 128, 'jp': '～っぱなし', 'vi': 'Để nguyên'},
 {'id': 129, 'jp': '～わりに（は）', 'vi': 'So với, vậy mà'},
 {'id': 130, 'jp': '～くせに', 'vi': 'Mặc dù ~ thế mà'},
 {'id': 131, 'jp': '～せいで', 'vi': 'Tại, tại vì'},
 {'id': 132, 'jp': '～ことはない', 'vi': 'Không cần, không phải'},
 {'id': 133, 'jp': 'どんな\u3000～ことか', 'vi': '~ Biết bao'},
 {'id': 134, 'jp': '～しかない/ ほかない/ よりない/ ほかしかない/ よりほかない', 'vi': 'Phải, chỉ còn cách làm'},
 {'id': 135, 'jp': '～（んだ）って', 'vi': 'Nghe nói'},
 {'id': 136, 'jp': '～ばかりか', 'vi': 'Không chỉ mà còn'},
 {'id': 137, 'jp': '～比べて', 'vi': 'So với, so sánh'},
 {'id': 138, 'jp': '～V(bỏ masu)あげる/～あげる', 'vi': 'Làm xong, hoàn thành'},
 {'id': 139, 'jp': '～V(bỏ masu)きる/～きれる', 'vi': 'Làm hết'},
 {'id': 140, 'jp': '～V(bỏ masu)かける', 'vi': 'Đang làm'},
 {'id': 141, 'jp': '～なあ', 'vi': 'Mong sao, ước gì, phải chi'},
 {'id': 142, 'jp': '～ばよかった/ ～たらよかった', 'vi': 'Giá như, phải chi…. thì'},
 {'id': 143, 'jp': 'Vる/Vない\u3000かな（あ）', 'vi': 'Không nhỉ'},
 {'id': 144, 'jp': '～ところで', 'vi': 'À này'},
 {'id': 145, 'jp': '～としても/ ～としたって', 'vi': 'Cho dù'},
 {'id': 146, 'jp': 'めったに～ない', 'vi': 'Hiếm khi'},
 {'id': 147, 'jp': '少しも～ない', 'vi': 'Một chút cũng không'},
 {'id': 148, 'jp': 'まったく～ない', 'vi': 'Hoàn toàn không'},
 {'id': 149, 'jp': 'けっして～ない', 'vi': 'Không bao giờ'},
 {'id': 150, 'jp': 'その上/それに', 'vi': 'Hơn nữa'},
 {'id': 151, 'jp': 'それと/あと', 'vi': 'Và'},
 {'id': 152, 'jp': '～のではないだろうか/～ないかと思う', 'vi': 'Ý kiến, chủ trương'},
 {'id': 153, 'jp': '～んじゃない？/んじゃないかと思う', 'vi': 'Biểu hiện trạng thái'},
 {'id': 154, 'jp': '～てしまう ＝ちゃう\n～でしまう ＝じゃう', 'vi': 'Sẽ làm, phải làm'},
 {'id': 155, 'jp': '～ている ＝てる\n～でいる ＝でる', 'vi': 'Đang làm'},
 {'id': 156, 'jp': '～ておく ＝とく\n～でおく ＝どく', 'vi': 'Làm trước'},
 {'id': 157, 'jp': '～なければ ＝なきゃ', 'vi': 'Phải'},
 {'id': 158, 'jp': '～から\u3000～にかけて', 'vi': 'Từ ~ đến'},
 {'id': 159, 'jp': '～に加え', 'vi': 'Thêm vào'},
 {'id': 160, 'jp': '～とは/ ～というのは', 'vi': 'Nói về'},
 {'id': 161, 'jp': '最中', 'vi': 'Đúng lúc đang làm'},
 {'id': 162, 'jp': '一方', 'vi': 'Mặt khác, ngày càng'},
 {'id': 163, 'jp': '～からには', 'vi': 'Vì đương nhiên'},
 {'id': 164, 'jp': '～ぎみ', 'vi': 'Cảm thấy'},
 {'id': 165, 'jp': '～に決まっている', 'vi': 'Chắc chắn rằng'},
 {'id': 166, 'jp': '～からといって', 'vi': 'Trường hợp'},
 {'id': 167, 'jp': '～に基づき', 'vi': 'Dựa trên, làm cơ sở'},
 {'id': 168, 'jp': '～をもとに（して）', 'vi': 'Dựa trên cơ sở'},
 {'id': 169, 'jp': '～とか', 'vi': 'Hoặc là, và, nghe rằng'},
 {'id': 170, 'jp': '～ばかりでなく', 'vi': 'Không chỉ ~ mà còn'},
 {'id': 171, 'jp': '～をこめて', 'vi': 'Dành cả ( tình cảm)'},
 {'id': 172, 'jp': '～をきっかけに', 'vi': 'Cơ hội'},
 {'id': 173, 'jp': '～際に（は）', 'vi': 'Lúc, khi'},
 {'id': 174, 'jp': '～おそれがある', 'vi': 'Lo sợ, e rằng'}]


class GrammarFlashcardApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Flashcard Ngữ Pháp Tiếng Nhật (174 mẫu)")
        self.root.geometry("760x520")
        self.root.minsize(680, 460)
        self.root.configure(bg="#f1f5f9")

        self.mastered_ids = self.load_progress()
        self.deck = list(CARDS)
        self.index = 0
        self.is_flipped = False

        self.reverse_mode = tk.BooleanVar(value=False)
        self.only_unmastered = tk.BooleanVar(value=False)
        self.range_var = tk.StringVar(value="Tất cả (1 - 174)")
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
                json.dump({"mastered": sorted(self.mastered_ids)}, f, ensure_ascii=False, indent=2)
        except OSError:
            pass

    def _build_ui(self):
        # Thanh lọc & thống kê
        top_bar = tk.Frame(self.root, bg="#f1f5f9")
        top_bar.pack(fill="x", padx=24, pady=(14, 6))

        tk.Label(top_bar, text="Phạm vi:", font=("Segoe UI", 10), bg="#f1f5f9", fg="#334155").pack(side="left")

        ranges = [
            "Tất cả (1 - 174)",
            "1 - 30",
            "31 - 60",
            "61 - 90",
            "91 - 120",
            "121 - 150",
            "151 - 174",
        ]
        range_box = ttk.Combobox(
            top_bar, textvariable=self.range_var, values=ranges, state="readonly", width=16
        )
        range_box.pack(side="left", padx=(6, 14))
        range_box.bind("<<ComboboxSelected>>", lambda e: self.apply_filters())

        tk.Checkbutton(
            top_bar,
            text="Chỉ học thẻ chưa thuộc",
            variable=self.only_unmastered,
            command=self.apply_filters,
            bg="#f1f5f9",
            font=("Segoe UI", 10),
        ).pack(side="left", padx=(0, 12))

        tk.Checkbutton(
            top_bar,
            text="Đảo mặt (Việt → Nhật)",
            variable=self.reverse_mode,
            command=self.on_toggle_reverse,
            bg="#f1f5f9",
            font=("Segoe UI", 10),
        ).pack(side="left")

        # Thanh tiến độ & tìm kiếm nhanh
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
        tk.Label(search_frame, text="Tìm:", font=("Segoe UI", 10), bg="#f1f5f9", fg="#475569").pack(side="left")
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=18, font=("Segoe UI", 10))
        search_entry.pack(side="left", padx=(4, 0))
        search_entry.bind("<KeyRelease>", lambda e: self.apply_filters())

        # Khung thẻ Flashcard
        self.card_frame = tk.Frame(
            self.root, bg="#ffffff", bd=1, relief="solid", cursor="hand2"
        )
        self.card_frame.pack(fill="both", expand=True, padx=24, pady=6)
        self.card_frame.bind("<Button-1>", lambda e: self.flip_card())

        card_top = tk.Frame(self.card_frame, bg="#ffffff")
        card_top.pack(fill="x", padx=18, pady=(14, 0))
        card_top.bind("<Button-1>", lambda e: self.flip_card())
        self.card_top = card_top

        self.id_badge = tk.Label(
            card_top, text="", font=("Segoe UI", 10, "bold"), bg="#e2e8f0", fg="#334155", padx=8, pady=2
        )
        self.id_badge.pack(side="left")

        self.side_label = tk.Label(
            card_top, text="", font=("Segoe UI", 10, "bold"), bg="#ffffff"
        )
        self.side_label.pack(side="left", padx=12)
        self.side_label.bind("<Button-1>", lambda e: self.flip_card())

        self.status_badge = tk.Label(
            card_top, text="", font=("Segoe UI", 9, "bold"), padx=8, pady=2
        )
        self.status_badge.pack(side="right")

        self.main_text = tk.Label(
            self.card_frame,
            text="",
            font=("Yu Gothic UI", 24, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            wraplength=650,
            justify="center",
        )
        self.main_text.pack(expand=True, padx=24)
        self.main_text.bind("<Button-1>", lambda e: self.flip_card())

        self.hint_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 10, "italic"),
            bg="#ffffff",
            fg="#64748b",
        )
        self.hint_label.pack(pady=(0, 16))
        self.hint_label.bind("<Button-1>", lambda e: self.flip_card())

        # Nút điều khiển chính
        controls = tk.Frame(self.root, bg="#f1f5f9")
        controls.pack(pady=(8, 6))

        btn_cfg = {"font": ("Segoe UI", 10, "bold"), "width": 14, "pady": 6, "cursor": "hand2"}

        tk.Button(controls, text="← Trước", command=self.prev_card, **btn_cfg).grid(row=0, column=0, padx=5)
        tk.Button(
            controls, text="Lật thẻ (Space)", command=self.flip_card, bg="#2563eb", fg="white", **btn_cfg
        ).grid(row=0, column=1, padx=5)
        tk.Button(controls, text="Tiếp →", command=self.next_card, **btn_cfg).grid(row=0, column=2, padx=5)
        self.master_btn = tk.Button(
            controls, text="✓ Đã thuộc (M)", command=self.toggle_mastered, bg="#16a34a", fg="white", **btn_cfg
        )
        self.master_btn.grid(row=0, column=3, padx=5)

        # Hàng nút phụ
        sub_controls = tk.Frame(self.root, bg="#f1f5f9")
        sub_controls.pack(pady=(2, 14))

        sub_cfg = {"font": ("Segoe UI", 9), "padx": 10, "pady": 4, "cursor": "hand2"}
        tk.Button(sub_controls, text="🔀 Trộn thẻ (S)", command=self.shuffle_cards, **sub_cfg).pack(side="left", padx=5)
        tk.Button(sub_controls, text="↺ Sắp xếp lại 1→174", command=self.reset_order, **sub_cfg).pack(side="left", padx=5)
        tk.Button(sub_controls, text="🗑 Reset tiến độ", command=self.reset_progress, **sub_cfg).pack(side="left", padx=5)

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

    def _get_range_bounds(self):
        val = self.range_var.get()
        if "Tất cả" in val:
            return 1, 174
        parts = val.split("-")
        return int(parts[0].strip()), int(parts[1].strip())

    def apply_filters(self):
        low, high = self._get_range_bounds()
        keyword = self.search_var.get().strip().lower()

        filtered = []
        for card in CARDS:
            if not (low <= card["id"] <= high):
                continue
            if self.only_unmastered.get() and card["id"] in self.mastered_ids:
                continue
            if keyword:
                if (
                    keyword not in str(card["id"])
                    and keyword not in card["jp"].lower()
                    and keyword not in card["vi"].lower()
                ):
                    continue
            filtered.append(card)

        self.deck = filtered
        self.index = 0
        self.is_flipped = False
        self.render_card()

    def on_toggle_reverse(self):
        self.is_flipped = False
        self.render_card()

    def render_card(self):
        self.mastered_label.config(text=f"Đã thuộc: {len(self.mastered_ids)} / {len(CARDS)}")

        if not self.deck:
            self.progress_label.config(text="Thẻ 0 / 0")
            self.id_badge.config(text="#--")
            self.side_label.config(text="KHÔNG CÓ THẺ PHÙ HỢP", fg="#64748b", bg="#ffffff")
            self.status_badge.config(text="", bg="#ffffff")
            self.card_frame.config(bg="#ffffff")
            self.card_top.config(bg="#ffffff")
            self.main_text.config(
                text="Không còn thẻ nào trong bộ lọc hiện tại.\nHãy đổi phạm vi hoặc bỏ lọc 'Chỉ học thẻ chưa thuộc'.",
                font=("Segoe UI", 14),
                bg="#ffffff",
                fg="#64748b",
            )
            self.hint_label.config(text="", bg="#ffffff")
            return

        card = self.deck[self.index]
        is_mastered = card["id"] in self.mastered_ids

        self.progress_label.config(text=f"Thẻ {self.index + 1} / {len(self.deck)}")
        self.id_badge.config(text=f"#{card['id']}")

        if is_mastered:
            self.status_badge.config(text="✓ Đã thuộc", bg="#dcfce7", fg="#15803d")
            self.master_btn.config(text="✗ Bỏ đã thuộc (M)", bg="#f59e0b")
        else:
            self.status_badge.config(text="Chưa thuộc", bg="#fee2e2", fg="#b91c1c")
            self.master_btn.config(text="✓ Đã thuộc (M)", bg="#16a34a")

        show_vi = self.is_flipped ^ self.reverse_mode.get()

        if not self.is_flipped:
            bg = "#ffffff"
            side_color = "#2563eb"
            side_text = "MẶT TRƯỚC • NGHĨA TIẾNG VIỆT" if show_vi else "MẶT TRƯỚC • MẪU NGỮ PHÁP"
            hint = "(Bấm vào thẻ hoặc nhấn Space để lật xem đáp án)"
        else:
            bg = "#f0fdf4"
            side_color = "#16a34a"
            side_text = "MẶT SAU • NGHĨA TIẾNG VIỆT" if show_vi else "MẶT SAU • MẪU NGỮ PHÁP"
            hint = "(Nhấn M để đánh dấu Đã thuộc • ← / → để chuyển thẻ)"

        self.card_frame.config(bg=bg)
        self.card_top.config(bg=bg)
        self.side_label.config(text=side_text, fg=side_color, bg=bg)
        self.hint_label.config(text=hint, bg=bg)

        if show_vi:
            self.main_text.config(
                text=card["vi"],
                font=("Segoe UI", 20, "bold"),
                bg=bg,
                fg="#0f766e",
            )
        else:
            self.main_text.config(
                text=card["jp"],
                font=("Yu Gothic UI", 24, "bold"),
                bg=bg,
                fg="#0f172a",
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
        if messagebox.askyesno("Xác nhận", "Xóa toàn bộ tiến độ 'Đã thuộc' để học lại từ đầu?"):
            self.mastered_ids.clear()
            self.save_progress()
            self.apply_filters()


if __name__ == "__main__":
    root = tk.Tk()
    app = GrammarFlashcardApp(root)
    root.mainloop()