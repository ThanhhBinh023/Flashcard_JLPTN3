import random
import tkinter as tk

# Dữ liệu 11 cặp câu giao tiếp (始めの文 -> 返事の文の例)
CARDS = [
    {
        "front": "お先に失礼します。",
        "front_reading": "おさきに しつれいします。",
        "back": "お疲れ様でした。",
        "back_reading": "おつかれさまでした。",
        "meaning": "Tôi xin phép về trước. -> Anh/chị đã vất vả rồi.",
    },
    {
        "front": "すみません。／失礼しました。",
        "front_reading": "すみません。／しつれいしました。",
        "back": "いいえ。／どういたしまして。",
        "back_reading": "いいえ。／どういたしまして。",
        "meaning": "Xin lỗi / Thất lễ rồi. -> Không có gì đâu.",
    },
    {
        "front": "いらっしゃい。",
        "front_reading": "いらっしゃい。",
        "back": "おじゃまします。",
        "back_reading": "おじゃまします。",
        "meaning": "Chào mừng bạn đến chơi. -> Xin phép làm phiền ạ.",
    },
    {
        "front": "おじゃましました。",
        "front_reading": "おじゃましました。",
        "back": "またいらしてください。／\nまたいらっしゃってください。",
        "back_reading": "またいらしてください。／またいらっしゃってください。",
        "meaning": "Xin lỗi đã làm phiền (khi ra về). -> Lần sau lại đến nhé.",
    },
    {
        "front": "ごめんください。",
        "front_reading": "ごめんください。",
        "back": "はい、どちら様ですか。／\nどなたですか。",
        "back_reading": "はい、どちらさまですか。／どなたですか。",
        "meaning": "Có ai ở nhà không ạ? -> Vâng, xin hỏi ai đấy ạ?",
    },
    {
        "front": "お時間、ありますか。／\n今、ちょっとよろしいですか。",
        "front_reading": "おじかん、ありますか。／いま、ちょっとよろしいですか。",
        "back": "ええ、何でしょうか。",
        "back_reading": "ええ、なんでしょうか。",
        "meaning": "Bạn có thời gian không? / Bây giờ có tiện không? -> Vâng, có chuyện gì thế ạ?",
    },
    {
        "front": "お元気ですか。",
        "front_reading": "おげんきですか。",
        "back": "ええ、おかげさまで。",
        "back_reading": "ええ、おかげさまで。",
        "meaning": "Bạn có khỏe không? -> Vâng, nhờ trời tôi vẫn khỏe.",
    },
    {
        "front": "お世話になりました。",
        "front_reading": "おせわになりました。",
        "back": "いいえ、こちらこそ。",
        "back_reading": "いいえ、こちらこそ。",
        "meaning": "Cảm ơn bạn đã giúp đỡ tôi. -> Không có gì, chính tôi mới phải cảm ơn.",
    },
    {
        "front": "どうぞおかけください。／\nお入りください。",
        "front_reading": "どうぞおかけください。／おはいりください。",
        "back": "失礼します。",
        "back_reading": "しつれいします。",
        "meaning": "Mời bạn ngồi. / Mời bạn vào. -> Tôi xin phép.",
    },
    {
        "front": "どうぞごゆっくり。",
        "front_reading": "どうぞごゆっくり。",
        "back": "ありがとうございます。",
        "back_reading": "ありがとうございます。",
        "meaning": "Cứ tự nhiên, thong thả nhé. -> Xin cảm ơn ạ.",
    },
    {
        "front": "お口に合うかどうか。／\nコーヒーでもいかがですか。",
        "front_reading": "おくちにあうかどうか。／コーヒーでもいかがですか。",
        "back": "どうぞおかまいなく。／\nいただきます。",
        "back_reading": "どうぞおかまいなく。／いただきます。",
        "meaning": "Không biết có hợp khẩu vị không / Dùng chút cà phê nhé? -> Đừng khách sáo / Xin phép tôi dùng ạ.",
    },
]


class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Flashcard Hội Thoại Tiếng Nhật (始めの文 ⇄ 返事の文)")
        self.root.geometry("680x440")
        self.root.configure(bg="#f4f6f9")

        self.deck = CARDS.copy()
        self.index = 0
        self.is_flipped = False
        self.show_hint = tk.BooleanVar(value=True)

        # Thanh tiêu đề & tiến độ
        header = tk.Frame(root, bg="#f4f6f9")
        header.pack(fill="x", padx=24, pady=(16, 8))

        self.progress_label = tk.Label(
            header, text="", font=("Segoe UI", 11, "bold"), bg="#f4f6f9", fg="#475569"
        )
        self.progress_label.pack(side="left")

        hint_check = tk.Checkbutton(
            header,
            text="Hiện cách đọc (Furigana)",
            variable=self.show_hint,
            command=self.render_card,
            bg="#f4f6f9",
            font=("Segoe UI", 10),
        )
        hint_check.pack(side="right")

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
            font=("Yu Gothic UI", 22, "bold"),
            bg="#ffffff",
            fg="#1e293b",
            wraplength=580,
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
            wraplength=580,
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
            wraplength=580,
            justify="center",
        )
        self.meaning_text.pack(pady=(0, 18))
        self.meaning_text.bind("<Button-1>", lambda e: self.flip_card())

        # Hàng nút điều khiển
        controls = tk.Frame(root, bg="#f4f6f9")
        controls.pack(pady=(8, 18))

        btn_style = {"font": ("Segoe UI", 10, "bold"), "width": 12, "pady": 6}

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
            controls, text="Trộn thẻ", command=self.shuffle_cards, **btn_style
        ).grid(row=0, column=3, padx=6)

        # Phím tắt
        root.bind("<space>", lambda e: self.flip_card())
        root.bind("<Right>", lambda e: self.next_card())
        root.bind("<Left>", lambda e: self.prev_card())

        self.render_card()

    def render_card(self):
        card = self.deck[self.index]
        self.progress_label.config(text=f"Thẻ {self.index + 1} / {len(self.deck)}")

        if not self.is_flipped:
            self.card_frame.config(bg="#ffffff")
            self.side_label.config(
                text="MẶT TRƯỚC • 始めの文 (Câu mở đầu)", fg="#2563eb", bg="#ffffff"
            )
            self.main_text.config(text=card["front"], bg="#ffffff")
            self.reading_text.config(
                text=card["front_reading"] if self.show_hint.get() else "", bg="#ffffff"
            )
            self.meaning_text.config(text="(Bấm vào thẻ hoặc Space để xem câu đáp lại)", bg="#ffffff")
        else:
            self.card_frame.config(bg="#f0fdf4")
            self.side_label.config(
                text="MẶT SAU • 返事の文の例 (Câu đáp lại)", fg="#16a34a", bg="#f0fdf4"
            )
            self.main_text.config(text=card["back"], bg="#f0fdf4")
            self.reading_text.config(
                text=card["back_reading"] if self.show_hint.get() else "", bg="#f0fdf4"
            )
            self.meaning_text.config(text=card["meaning"], bg="#f0fdf4")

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
    app = FlashcardApp(root)
    root.mainloop()