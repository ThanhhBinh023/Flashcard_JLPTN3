import random
import tkinter as tk

# Dữ liệu 15 tình huống & biểu hiện chào hỏi (状況説明文の例 -> 表現の例)
CARDS = [
    {
        "front": "会社でほかの人より自分が先に帰ります。",
        "front_reading": "かいしゃで ほかのひとより じぶんが さきに かえります。",
        "back": "お先に失礼します。",
        "back_reading": "おさきに しつれいします。",
        "meaning": "Ở công ty, mình về trước người khác. -> Tôi xin phép về trước.",
    },
    {
        "front": "会社でほかの人が自分より先に帰ります。",
        "front_reading": "かいしゃで ほかのひとが じぶんより さきに かえります。",
        "back": "お疲れ様でした。",
        "back_reading": "おつかれさまでした。",
        "meaning": "Ở công ty, người khác về trước mình. -> Anh/chị đã vất vả rồi.",
    },
    {
        "front": "ほかの人のうちに入ります。",
        "front_reading": "ほかのひとの うちに はいります。",
        "back": "おじゃまします。",
        "back_reading": "おじゃまします。",
        "meaning": "Bước vào nhà người khác. -> Xin phép làm phiền ạ.",
    },
    {
        "front": "ほかの人のうちを出ます。",
        "front_reading": "ほかのひとの うちを でます。",
        "back": "おじゃましました。",
        "back_reading": "おじゃましました。",
        "meaning": "Rời khỏi nhà người khác. -> Xin lỗi đã làm phiền ạ.",
    },
    {
        "front": "ほかのうちの人に、来たことを知らせます。",
        "front_reading": "ほかのうちの ひとに、きたことを しらせます。",
        "back": "ごめんください。",
        "back_reading": "ごめんください。",
        "meaning": "Báo cho người nhà khác biết mình đã đến. -> Có ai ở nhà không ạ?",
    },
    {
        "front": "先生に今から話せるかどうか聞きます。",
        "front_reading": "せんせいに いまから はなせるかどうか ききます。",
        "back": "お時間、ありますか。／\n今、ちょっとよろしいですか。",
        "back_reading": "おじかん、ありますか。／いま、ちょっとよろしいですか。",
        "meaning": "Hỏi giáo viên xem bây giờ có nói chuyện được không. -> Thầy/cô có thời gian không ạ? / Bây giờ có tiện không ạ?",
    },
    {
        "front": "先生に質問したいです。",
        "front_reading": "せんせいに しつもんしたいです。",
        "back": "質問があるんですが。",
        "back_reading": "しつもんがあるんですが。",
        "meaning": "Muốn hỏi giáo viên. -> Em có câu hỏi muốn nhờ thầy/cô ạ.",
    },
    {
        "front": "受付の人に質問したいことがあります。",
        "front_reading": "うけつけのひとに しつもんしたいことが あります。",
        "back": "うかがいたいんですが。",
        "back_reading": "うかがいたいんですが。",
        "meaning": "Có điều muốn hỏi nhân viên lễ tân. -> Tôi muốn hỏi thăm một chút ạ.",
    },
    {
        "front": "お世話になった人に久しぶりに会いました。",
        "front_reading": "おせわになったひとに ひさしぶりに あいました。",
        "back": "ごぶさたしております。",
        "back_reading": "ごぶさたしております。",
        "meaning": "Lâu ngày mới gặp lại người từng giúp đỡ mình. -> Đã lâu không gặp (và không liên lạc) ạ.",
    },
    {
        "front": "病気の人と別れます。",
        "front_reading": "びょうきのひとと わかれます。",
        "back": "お大事に。",
        "back_reading": "おだいじに。",
        "meaning": "Chào tạm biệt người đang bị bệnh. -> Chúc bạn mau khỏe / giữ gìn sức khỏe nhé.",
    },
    {
        "front": "お客さんにいすを勧めます。",
        "front_reading": "おきゃくさんに いすを すすめます。",
        "back": "どうぞおかけください。",
        "back_reading": "どうぞおかけください。",
        "meaning": "Mời khách ngồi ghế. -> Mời quý khách ngồi ạ.",
    },
    {
        "front": "お客さんに食べ物や飲み物を勧めます。",
        "front_reading": "おきゃくさんに たべものや のみものを すすめます。",
        "back": "お口に合うかどうか。",
        "back_reading": "おくちにあうかどうか。",
        "meaning": "Mời khách đồ ăn hoặc thức uống. -> Không biết có hợp khẩu vị quý khách không ạ.",
    },
    {
        "front": "先輩が自分を待っていました。",
        "front_reading": "せんぱいが じぶんを まっていました。",
        "back": "お待たせしました。",
        "back_reading": "おまたせしました。",
        "meaning": "Tiền bối đã đợi mình. -> Xin lỗi đã để anh/chị phải đợi ạ.",
    },
    {
        "front": "これから長い間会わない人と別れます。",
        "front_reading": "これから ながいあいだ あわないひとと わかれます。",
        "back": "お元気で。",
        "back_reading": "おげんきで。",
        "meaning": "Chia tay người sẽ lâu không gặp lại. -> Bảo trọng / giữ gìn sức khỏe nhé.",
    },
    {
        "front": "旅行に行く人に会いました。",
        "front_reading": "りょこうに いくひとに あいました。",
        "back": "お気をつけて。",
        "back_reading": "おきをつけて。",
        "meaning": "Gặp người sắp đi du lịch. -> Đi đường cẩn thận / thượng lộ bình an nhé.",
    },
]


class AisatsuFlashcardApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Flashcard 挨拶の表現 (15 tình huống)")
        self.root.geometry("720x460")
        self.root.configure(bg="#f4f6f9")

        self.deck = CARDS.copy()
        self.index = 0
        self.is_flipped = False
        self.show_hint = tk.BooleanVar(value=True)
        self.reverse_mode = tk.BooleanVar(value=False)

        # Thanh tiêu đề & tùy chọn
        header = tk.Frame(root, bg="#f4f6f9")
        header.pack(fill="x", padx=24, pady=(16, 8))

        self.progress_label = tk.Label(
            header, text="", font=("Segoe UI", 11, "bold"), bg="#f4f6f9", fg="#475569"
        )
        self.progress_label.pack(side="left")

        tk.Checkbutton(
            header,
            text="Đảo mặt (Biểu hiện → Tình huống)",
            variable=self.reverse_mode,
            command=self.on_toggle_reverse,
            bg="#f4f6f9",
            font=("Segoe UI", 10),
        ).pack(side="right", padx=(12, 0))

        tk.Checkbutton(
            header,
            text="Hiện Furigana",
            variable=self.show_hint,
            command=self.render_card,
            bg="#f4f6f9",
            font=("Segoe UI", 10),
        ).pack(side="right")

        # Khung thẻ Flashcard
        self.card_frame = tk.Frame(
            root, bg="#ffffff", bd=1, relief="solid", cursor="hand2"
        )
        self.card_frame.pack(fill="both", expand=True, padx=24, pady=8)
        self.card_frame.bind("<Button-1>", lambda e: self.flip_card())

        self.side_label = tk.Label(
            self.card_frame, text="", font=("Segoe UI", 10, "bold"), bg="#ffffff"
        )
        self.side_label.pack(pady=(18, 6))
        self.side_label.bind("<Button-1>", lambda e: self.flip_card())

        self.main_text = tk.Label(
            self.card_frame,
            text="",
            font=("Yu Gothic UI", 21, "bold"),
            bg="#ffffff",
            fg="#1e293b",
            wraplength=620,
            justify="center",
        )
        self.main_text.pack(expand=True, padx=20)
        self.main_text.bind("<Button-1>", lambda e: self.flip_card())

        self.reading_text = tk.Label(
            self.card_frame,
            text="",
            font=("Yu Gothic UI", 12),
            bg="#ffffff",
            fg="#64748b",
            wraplength=620,
            justify="center",
        )
        self.reading_text.pack(pady=(0, 8))
        self.reading_text.bind("<Button-1>", lambda e: self.flip_card())

        self.meaning_text = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 10, "italic"),
            bg="#ffffff",
            fg="#0f766e",
            wraplength=620,
            justify="center",
        )
        self.meaning_text.pack(pady=(0, 18))
        self.meaning_text.bind("<Button-1>", lambda e: self.flip_card())

        # Nút điều khiển
        controls = tk.Frame(root, bg="#f4f6f9")
        controls.pack(pady=(8, 18))

        btn_style = {"font": ("Segoe UI", 10, "bold"), "width": 13, "pady": 6, "cursor": "hand2"}

        tk.Button(controls, text="← Trước", command=self.prev_card, **btn_style).grid(
            row=0, column=0, padx=6
        )
        tk.Button(
            controls,
            text="Lật thẻ (Space)",
            command=self.flip_card,
            bg="#2563eb",
            fg="white",
            **btn_style,
        ).grid(row=0, column=1, padx=6)
        tk.Button(controls, text="Tiếp →", command=self.next_card, **btn_style).grid(
            row=0, column=2, padx=6
        )
        tk.Button(
            controls, text="Trộn thẻ (S)", command=self.shuffle_cards, **btn_style
        ).grid(row=0, column=3, padx=6)

        # Phím tắt
        root.bind("<space>", lambda e: self.flip_card())
        root.bind("<Right>", lambda e: self.next_card())
        root.bind("<Left>", lambda e: self.prev_card())
        root.bind("s", lambda e: self.shuffle_cards())
        root.bind("S", lambda e: self.shuffle_cards())

        self.render_card()

    def on_toggle_reverse(self):
        self.is_flipped = False
        self.render_card()

    def render_card(self):
        card = self.deck[self.index]
        self.progress_label.config(text=f"Thẻ {self.index + 1} / {len(self.deck)}")

        show_back_data = self.is_flipped ^ self.reverse_mode.get()

        if not self.is_flipped:
            bg = "#ffffff"
            fg_side = "#2563eb"
            side_title = (
                "MẶT TRƯỚC • 表現の例 (Câu chào hỏi)"
                if show_back_data
                else "MẶT TRƯỚC • 状況説明文の例 (Tình huống)"
            )
            meaning = "(Bấm vào thẻ hoặc Space để xem đáp án)"
        else:
            bg = "#f0fdf4"
            fg_side = "#16a34a"
            side_title = (
                "MẶT SAU • 表現の例 (Câu chào hỏi)"
                if show_back_data
                else "MẶT SAU • 状況説明文の例 (Tình huống)"
            )
            meaning = card["meaning"]

        text = card["back"] if show_back_data else card["front"]
        reading = card["back_reading"] if show_back_data else card["front_reading"]

        self.card_frame.config(bg=bg)
        self.side_label.config(text=side_title, fg=fg_side, bg=bg)
        self.main_text.config(text=text, bg=bg)
        self.reading_text.config(text=reading if self.show_hint.get() else "", bg=bg)
        self.meaning_text.config(text=meaning, bg=bg)

    def flip_card(self):
        self.is_flipped = not self.is_flipped
        self.render_card()

    def next_card(self):
        self.index = (self.index + 1) % len(self.deck)
        self.is_flipped = False
        self.render_card()

    def prev_card(self):
        self.index = (self.index - 1) % len(self.deck)
        self.is_flipped = False
        self.render_card()

    def shuffle_cards(self):
        random.shuffle(self.deck)
        self.index = 0
        self.is_flipped = False
        self.render_card()


if __name__ == "__main__":
    root = tk.Tk()
    app = AisatsuFlashcardApp(root)
    root.mainloop()