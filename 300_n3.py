import json
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

PROGRESS_FILE = "jlpt_n3_anki_progress.json"

CARDS = json.loads('[{"id": 1, "kanji": "預ける", "furigana": "あずける", "meaning": "Gửi, phó thác"}, {"id": 2, "kanji": "預かる", "furigana": "あずかる", "meaning": "Giữ hộ, nhận trông"}, {"id": 3, "kanji": "当たる", "furigana": "あたる", "meaning": "Trúng, đúng, va phải"}, {"id": 4, "kanji": "当てる", "furigana": "あてる", "meaning": "Đoán trúng, chiếu vào"}, {"id": 5, "kanji": "慌てる", "furigana": "あわてる", "meaning": "Hoảng hốt, vội vàng"}, {"id": 6, "kanji": "抱く", "furigana": "いだく / だく", "meaning": "Ôm; ấp ủ (ước mơ)"}, {"id": 7, "kanji": "移る", "furigana": "うつる", "meaning": "Di chuyển, chuyển sang"}, {"id": 8, "kanji": "移す", "furigana": "うつす", "meaning": "Dời đi, truyền (bệnh)"}, {"id": 9, "kanji": "奪う", "furigana": "うばう", "meaning": "Cướp đoạt"}, {"id": 10, "kanji": "敬う", "furigana": "うやまう", "meaning": "Kính trọng"}, {"id": 11, "kanji": "得る", "furigana": "える / うる", "meaning": "Đạt được, thu được"}, {"id": 12, "kanji": "追う", "furigana": "おう", "meaning": "Đuổi theo"}, {"id": 13, "kanji": "追いつく", "furigana": "おいつく", "meaning": "Đuổi kịp"}, {"id": 14, "kanji": "追い越す", "furigana": "おいこす", "meaning": "Vượt qua"}, {"id": 15, "kanji": "覆う", "furigana": "おおう", "meaning": "Che phủ, bao trùm"}, {"id": 16, "kanji": "補う", "furigana": "おぎなう", "meaning": "Bổ sung, bù đắp"}, {"id": 17, "kanji": "収める", "furigana": "おさめる", "meaning": "Thu được, giành được"}, {"id": 18, "kanji": "納める", "furigana": "おさめる", "meaning": "Nộp (tiền, thuế)"}, {"id": 19, "kanji": "恐れる", "furigana": "おそれる", "meaning": "Sợ hãi, e ngại"}, {"id": 20, "kanji": "劣る", "furigana": "おとる", "meaning": "Kém hơn, thua kém"}, {"id": 21, "kanji": "省く", "furigana": "はぶく", "meaning": "Lược bỏ, tiết kiệm"}, {"id": 22, "kanji": "励ます", "furigana": "はげます", "meaning": "Khích lệ, động viên"}, {"id": 23, "kanji": "測る / 量る", "furigana": "はかる", "meaning": "Đo đạc, cân đo"}, {"id": 24, "kanji": "外す", "furigana": "はずす", "meaning": "Tháo ra, rời khỏi"}, {"id": 25, "kanji": "離れる", "furigana": "はなれる", "meaning": "Rời xa, cách xa"}, {"id": 26, "kanji": "省みる", "furigana": "かえりみる", "meaning": "Nhìn lại, suy ngẫm"}, {"id": 27, "kanji": "掲げる", "furigana": "かかげる", "meaning": "Giương cao, nêu ra (mục tiêu)"}, {"id": 28, "kanji": "招く", "furigana": "まねく", "meaning": "Mời; dẫn đến (hậu quả)"}, {"id": 29, "kanji": "守る", "furigana": "まもる", "meaning": "Bảo vệ, tuân thủ"}, {"id": 30, "kanji": "迷う", "furigana": "まよう", "meaning": "Lạc đường, phân vân"}, {"id": 31, "kanji": "認める", "furigana": "みとめる", "meaning": "Công nhận, thừa nhận"}, {"id": 32, "kanji": "見直す", "furigana": "みなおす", "meaning": "Xem xét lại, đánh giá lại"}, {"id": 33, "kanji": "見慣れる", "furigana": "みなれる", "meaning": "Quen mắt"}, {"id": 34, "kanji": "結ぶ", "furigana": "むすぶ", "meaning": "Buộc, thắt, kết nối"}, {"id": 35, "kanji": "向き合う", "furigana": "むきあう", "meaning": "Đối mặt"}, {"id": 36, "kanji": "許す", "furigana": "ゆるす", "meaning": "Tha thứ, cho phép"}, {"id": 37, "kanji": "避ける", "furigana": "さける", "meaning": "Tránh né"}, {"id": 38, "kanji": "支える", "furigana": "ささえる", "meaning": "Chống đỡ, hỗ trợ"}, {"id": 39, "kanji": "誘う", "furigana": "さそう", "meaning": "Rủ rê, mời mọc"}, {"id": 40, "kanji": "従う", "furigana": "したがう", "meaning": "Tuân theo, đi theo"}, {"id": 41, "kanji": "増える", "furigana": "ふえる", "meaning": "Tăng lên"}, {"id": 42, "kanji": "増やす", "furigana": "ふやす", "meaning": "Làm tăng lên"}, {"id": 43, "kanji": "減る", "furigana": "へる", "meaning": "Giảm xuống"}, {"id": 44, "kanji": "減らす", "furigana": "へらす", "meaning": "Làm giảm đi"}, {"id": 45, "kanji": "含む", "furigana": "ふくむ", "meaning": "Bao gồm, chứa đựng"}, {"id": 46, "kanji": "防ぐ", "furigana": "ふせぐ", "meaning": "Phòng chống, ngăn chặn"}, {"id": 47, "kanji": "ぶつかる", "furigana": "ぶつかる", "meaning": "Va chạm, đụng phải"}, {"id": 48, "kanji": "断る", "furigana": "ことわる", "meaning": "Từ chối"}, {"id": 49, "kanji": "異なる", "furigana": "ことなる", "meaning": "Khác nhau"}, {"id": 50, "kanji": "済む", "furigana": "すむ", "meaning": "Xong xuôi, kết thúc"}, {"id": 51, "kanji": "済ませる", "furigana": "すませる", "meaning": "Hoàn thành, làm cho xong"}, {"id": 52, "kanji": "進める", "furigana": "すすめる", "meaning": "Tiến hành, thúc đẩy"}, {"id": 53, "kanji": "勧める", "furigana": "すすめる", "meaning": "Khuyên nhủ, tiến cử"}, {"id": 54, "kanji": "優れる", "furigana": "すぐれる", "meaning": "Vượt trội, ưu tú"}, {"id": 55, "kanji": "救う", "furigana": "すくう", "meaning": "Cứu giúp"}, {"id": 56, "kanji": "過ぎる", "furigana": "すぎる", "meaning": "Trôi qua, vượt quá"}, {"id": 57, "kanji": "過ごす", "furigana": "すごす", "meaning": "Trải qua (thời gian)"}, {"id": 58, "kanji": "抱える", "furigana": "かかえる", "meaning": "Ôm, gánh vác (vấn đề)"}, {"id": 59, "kanji": "限る", "furigana": "かぎる", "meaning": "Giới hạn"}, {"id": 60, "kanji": "欠ける", "furigana": "かける", "meaning": "Thiếu, sứt mẻ"}, {"id": 61, "kanji": "飾る", "furigana": "かざる", "meaning": "Trang trí"}, {"id": 62, "kanji": "稼ぐ", "furigana": "かせぐ", "meaning": "Kiếm (tiền)"}, {"id": 63, "kanji": "傾く", "furigana": "かたむく", "meaning": "Nghiêng, ngả về"}, {"id": 64, "kanji": "語る", "furigana": "かたる", "meaning": "Kể, tâm sự"}, {"id": 65, "kanji": "構う", "furigana": "かまう", "meaning": "Bận tâm, quan tâm"}, {"id": 66, "kanji": "枯れる", "furigana": "かれる", "meaning": "Khô héo (cây cối)"}, {"id": 67, "kanji": "可愛がる", "furigana": "かわいがる", "meaning": "Yêu thương, cưng chiều"}, {"id": 68, "kanji": "気づく", "furigana": "きづく", "meaning": "Nhận ra, để ý thấy"}, {"id": 69, "kanji": "気に入る", "furigana": "きにいる", "meaning": "Ưng ý, thích"}, {"id": 70, "kanji": "嫌う", "furigana": "きらう", "meaning": "Ghét"}, {"id": 71, "kanji": "崩れる", "furigana": "くずれる", "meaning": "Sụp đổ, suy sụp"}, {"id": 72, "kanji": "暮らす", "furigana": "くらす", "meaning": "Sinh sống"}, {"id": 73, "kanji": "繰り返す", "furigana": "くりかえす", "meaning": "Lặp đi lặp lại"}, {"id": 74, "kanji": "試す", "furigana": "ためす", "meaning": "Thử, thử nghiệm"}, {"id": 75, "kanji": "頼る", "furigana": "たよる", "meaning": "Nhờ cậy, dựa dẫm"}, {"id": 76, "kanji": "散らかる", "furigana": "ちらかる", "meaning": "Bừa bộn"}, {"id": 77, "kanji": "散らかす", "furigana": "ちらかす", "meaning": "Làm bừa bộn"}, {"id": 78, "kanji": "詰まる", "furigana": "つまる", "meaning": "Tắc nghẽn, chật cứng"}, {"id": 79, "kanji": "溶ける", "furigana": "とける", "meaning": "Tan chảy, hòa tan"}, {"id": 80, "kanji": "取り替える", "furigana": "とりかえる", "meaning": "Thay thế, đổi mới"}, {"id": 81, "kanji": "影響", "furigana": "えいきょう", "meaning": "Ảnh hưởng"}, {"id": 82, "kanji": "営業", "furigana": "えいぎょう", "meaning": "Kinh doanh"}, {"id": 83, "kanji": "延期", "furigana": "えんき", "meaning": "Hoãn lại"}, {"id": 84, "kanji": "応援", "furigana": "おうえん", "meaning": "Cổ vũ, ủng hộ"}, {"id": 85, "kanji": "応募", "furigana": "おうぼ", "meaning": "Ứng tuyển, đăng ký"}, {"id": 86, "kanji": "解決", "furigana": "かいけつ", "meaning": "Giải quyết"}, {"id": 87, "kanji": "快適", "furigana": "かいてき", "meaning": "Thoải mái, dễ chịu"}, {"id": 88, "kanji": "開発", "furigana": "かいはつ", "meaning": "Phát triển, khai phá"}, {"id": 89, "kanji": "確認", "furigana": "かくにん", "meaning": "Xác nhận"}, {"id": 90, "kanji": "覚悟", "furigana": "かくご", "meaning": "Sẵn sàng tinh thần, quyết tâm"}, {"id": 91, "kanji": "活動", "furigana": "かつどう", "meaning": "Hoạt động"}, {"id": 92, "kanji": "活用", "furigana": "かつよう", "meaning": "Tận dụng, vận dụng"}, {"id": 93, "kanji": "我慢", "furigana": "がまん", "meaning": "Chịu đựng, nhẫn nhịn"}, {"id": 94, "kanji": "観察", "furigana": "かんさつ", "meaning": "Quan sát"}, {"id": 95, "kanji": "感謝", "furigana": "かんしゃ", "meaning": "Cảm tạ, biết ơn"}, {"id": 96, "kanji": "感情", "furigana": "かんじょう", "meaning": "Cảm xúc, tình cảm"}, {"id": 97, "kanji": "完成", "furigana": "かんせい", "meaning": "Hoàn thành"}, {"id": 98, "kanji": "感想", "furigana": "かんそう", "meaning": "Cảm tưởng"}, {"id": 99, "kanji": "管理", "furigana": "かんり", "meaning": "Quản lý"}, {"id": 100, "kanji": "記憶", "furigana": "きおく", "meaning": "Ký ức, trí nhớ"}, {"id": 101, "kanji": "機会", "furigana": "きかい", "meaning": "Cơ hội"}, {"id": 102, "kanji": "期限", "furigana": "きげん", "meaning": "Kỳ hạn, hạn chót"}, {"id": 103, "kanji": "基準", "furigana": "きじゅん", "meaning": "Tiêu chuẩn"}, {"id": 104, "kanji": "期待", "furigana": "きたい", "meaning": "Kỳ vọng"}, {"id": 105, "kanji": "記入", "furigana": "きにゅう", "meaning": "Điền vào (giấy tờ)"}, {"id": 106, "kanji": "記念", "furigana": "きねん", "meaning": "Kỷ niệm"}, {"id": 107, "kanji": "希望", "furigana": "きぼう", "meaning": "Hy vọng, nguyện vọng"}, {"id": 108, "kanji": "義務", "furigana": "ぎむ", "meaning": "Nghĩa vụ"}, {"id": 109, "kanji": "疑問", "furigana": "ぎもん", "meaning": "Nghi vấn, thắc mắc"}, {"id": 110, "kanji": "吸収", "furigana": "きゅうしゅう", "meaning": "Hấp thụ"}, {"id": 111, "kanji": "急速", "furigana": "きゅうそく", "meaning": "Nhanh chóng, cấp tốc"}, {"id": 112, "kanji": "許可", "furigana": "きょか", "meaning": "Cho phép, giấy phép"}, {"id": 113, "kanji": "協力", "furigana": "きょうりょく", "meaning": "Hợp tác"}, {"id": 114, "kanji": "競争", "furigana": "きょうそう", "meaning": "Cạnh tranh"}, {"id": 115, "kanji": "共通", "furigana": "きょうつう", "meaning": "Chung, điểm chung"}, {"id": 116, "kanji": "記録", "furigana": "きろく", "meaning": "Kỷ lục, ghi chép"}, {"id": 117, "kanji": "緊張", "furigana": "きんちょう", "meaning": "Căng thẳng"}, {"id": 118, "kanji": "工夫", "furigana": "くふう", "meaning": "Sáng kiến, tìm tòi cách làm"}, {"id": 119, "kanji": "訓練", "furigana": "くんれん", "meaning": "Huấn luyện"}, {"id": 120, "kanji": "傾向", "furigana": "けいこう", "meaning": "Khuynh hướng, xu hướng"}, {"id": 121, "kanji": "警告", "furigana": "けいこく", "meaning": "Cảnh báo"}, {"id": 122, "kanji": "計算", "furigana": "けいさん", "meaning": "Tính toán"}, {"id": 123, "kanji": "現象", "furigana": "げんしょう", "meaning": "Hiện tượng"}, {"id": 124, "kanji": "現実", "furigana": "げんじつ", "meaning": "Hiện thực"}, {"id": 125, "kanji": "限界", "furigana": "げんかい", "meaning": "Giới hạn"}, {"id": 126, "kanji": "権利", "furigana": "けんり", "meaning": "Quyền lợi"}, {"id": 127, "kanji": "効果", "furigana": "こうか", "meaning": "Hiệu quả"}, {"id": 128, "kanji": "交換", "furigana": "こうかん", "meaning": "Trao đổi"}, {"id": 129, "kanji": "行動", "furigana": "こうどう", "meaning": "Hành động"}, {"id": 130, "kanji": "候補", "furigana": "こうほ", "meaning": "Ứng cử viên"}, {"id": 131, "kanji": "誤解", "furigana": "ごかい", "meaning": "Hiểu lầm"}, {"id": 132, "kanji": "故障", "furigana": "こしょう", "meaning": "Hỏng hóc"}, {"id": 133, "kanji": "個人", "furigana": "こじん", "meaning": "Cá nhân"}, {"id": 134, "kanji": "混雑", "furigana": "こんざつ", "meaning": "Đông đúc, hỗn loạn"}, {"id": 135, "kanji": "賛成", "furigana": "さんせい", "meaning": "Tán thành"}, {"id": 136, "kanji": "表現", "furigana": "ひょうげん", "meaning": "Biểu hiện, diễn đạt"}, {"id": 137, "kanji": "評価", "furigana": "ひょうか", "meaning": "Đánh giá"}, {"id": 138, "kanji": "表面", "furigana": "ひょうめん", "meaning": "Bề mặt"}, {"id": 139, "kanji": "不安", "furigana": "ふあん", "meaning": "Bất an, lo lắng"}, {"id": 140, "kanji": "不足", "furigana": "ふそく", "meaning": "Thiếu hụt"}, {"id": 141, "kanji": "負担", "furigana": "ふたん", "meaning": "Gánh nặng"}, {"id": 142, "kanji": "変化", "furigana": "へんか", "meaning": "Thay đổi, biến hóa"}, {"id": 143, "kanji": "返事", "furigana": "へんじ", "meaning": "Trả lời, hồi âm"}, {"id": 144, "kanji": "変更", "furigana": "へんこう", "meaning": "Thay đổi (lịch, kế hoạch)"}, {"id": 145, "kanji": "報告", "furigana": "ほうこく", "meaning": "Báo cáo"}, {"id": 146, "kanji": "方針", "furigana": "ほうしん", "meaning": "Phương châm"}, {"id": 147, "kanji": "放送", "furigana": "ほうそう", "meaning": "Phát sóng"}, {"id": 148, "kanji": "募集", "furigana": "ぼしゅう", "meaning": "Tuyển dụng, chiêu mộ"}, {"id": 149, "kanji": "保存", "furigana": "ほぞん", "meaning": "Bảo quản, lưu trữ"}, {"id": 150, "kanji": "満足", "furigana": "まんぞく", "meaning": "Hài lòng, thỏa mãn"}, {"id": 151, "kanji": "魅力", "furigana": "みりょく", "meaning": "Sức hấp dẫn"}, {"id": 152, "kanji": "目的", "furigana": "もくてき", "meaning": "Mục đích"}, {"id": 153, "kanji": "目標", "furigana": "もくひょう", "meaning": "Mục tiêu"}, {"id": 154, "kanji": "要求", "furigana": "ようきゅう", "meaning": "Yêu cầu, đòi hỏi"}, {"id": 155, "kanji": "用意", "furigana": "ようい", "meaning": "Chuẩn bị"}, {"id": 156, "kanji": "様子", "furigana": "ようす", "meaning": "Tình hình, dáng vẻ"}, {"id": 157, "kanji": "予定", "furigana": "よてい", "meaning": "Dự định"}, {"id": 158, "kanji": "予防", "furigana": "よぼう", "meaning": "Dự phòng, phòng ngừa"}, {"id": 159, "kanji": "余裕", "furigana": "よゆう", "meaning": "Dư dả (thời gian, tiền bạc)"}, {"id": 160, "kanji": "理解", "furigana": "りかい", "meaning": "Thấu hiểu"}, {"id": 161, "kanji": "利益", "furigana": "りえき", "meaning": "Lợi ích, lợi nhuận"}, {"id": 162, "kanji": "理想", "furigana": "りそう", "meaning": "Lý tưởng"}, {"id": 163, "kanji": "留学", "furigana": "りゅうがく", "meaning": "Du học"}, {"id": 164, "kanji": "流行", "furigana": "りゅうこう", "meaning": "Thịnh hành, mốt"}, {"id": 165, "kanji": "理由", "furigana": "りゆう", "meaning": "Lý do"}, {"id": 166, "kanji": "利用", "furigana": "りよう", "meaning": "Sử dụng"}, {"id": 167, "kanji": "料金", "furigana": "りょうきん", "meaning": "Tiền phí, cước phí"}, {"id": 168, "kanji": "了解", "furigana": "りょうかい", "meaning": "Đã hiểu, nhất trí"}, {"id": 169, "kanji": "練習", "furigana": "れんしゅう", "meaning": "Luyện tập"}, {"id": 170, "kanji": "連絡", "furigana": "れんらく", "meaning": "Liên lạc"}, {"id": 171, "kanji": "連続", "furigana": "れんぞく", "meaning": "Liên tục"}, {"id": 172, "kanji": "労働", "furigana": "ろうどう", "meaning": "Lao động"}, {"id": 173, "kanji": "話題", "furigana": "わだい", "meaning": "Đề tài, chủ đề nói chuyện"}, {"id": 174, "kanji": "割引", "furigana": "わりびき", "meaning": "Giảm giá"}, {"id": 175, "kanji": "相手", "furigana": "あいて", "meaning": "Đối phương"}, {"id": 176, "kanji": "合図", "furigana": "あいず", "meaning": "Ra hiệu, tín hiệu"}, {"id": 177, "kanji": "位置", "furigana": "いち", "meaning": "Vị trí"}, {"id": 178, "kanji": "印象", "furigana": "いんしょう", "meaning": "Ấn tượng"}, {"id": 179, "kanji": "運転", "furigana": "うんてん", "meaning": "Lái xe, vận hành"}, {"id": 180, "kanji": "価値", "furigana": "かち", "meaning": "Giá trị"}, {"id": 181, "kanji": "環境", "furigana": "かんきょう", "meaning": "Môi trường"}, {"id": 182, "kanji": "関係", "furigana": "かんけい", "meaning": "Quan hệ"}, {"id": 183, "kanji": "企業", "furigana": "きぎょう", "meaning": "Doanh nghiệp"}, {"id": 184, "kanji": "技術", "furigana": "ぎじゅつ", "meaning": "Kỹ thuật"}, {"id": 185, "kanji": "規則", "furigana": "きそく", "meaning": "Quy tắc"}, {"id": 186, "kanji": "基礎", "furigana": "きそ", "meaning": "Cơ sở, nền tảng"}, {"id": 187, "kanji": "結果", "furigana": "けっか", "meaning": "Kết quả"}, {"id": 188, "kanji": "欠点", "furigana": "けってん", "meaning": "Khuyết điểm"}, {"id": 189, "kanji": "原因", "furigana": "げんいん", "meaning": "Nguyên nhân"}, {"id": 190, "kanji": "怪しい", "furigana": "あやしい", "meaning": "Đáng ngờ, kỳ lạ"}, {"id": 191, "kanji": "荒い", "furigana": "あらい", "meaning": "Thô bạo, dữ dội"}, {"id": 192, "kanji": "偉い", "furigana": "えらい", "meaning": "Vĩ đại, giỏi giang"}, {"id": 193, "kanji": "惜しい", "furigana": "おしい", "meaning": "Đáng tiếc"}, {"id": 194, "kanji": "賢い", "furigana": "かしこい", "meaning": "Thông minh, lanh lợi"}, {"id": 195, "kanji": "痒い", "furigana": "かゆい", "meaning": "Ngứa"}, {"id": 196, "kanji": "厳しい", "furigana": "きびしい", "meaning": "Nghiêm khắc, khắc nghiệt"}, {"id": 197, "kanji": "悔しい", "furigana": "くやしい", "meaning": "Cay cú, ấm ức, tiếc nuối"}, {"id": 198, "kanji": "濃い", "furigana": "こい", "meaning": "Đậm (vị, màu)"}, {"id": 199, "kanji": "恋しい", "furigana": "こいしい", "meaning": "Nhớ nhung, tha thiết"}, {"id": 200, "kanji": "細かい", "furigana": "こまかい", "meaning": "Nhỏ nhặt, chi tiết"}, {"id": 201, "kanji": "寂しい", "furigana": "さびしい", "meaning": "Cô đơn, buồn tẻ"}, {"id": 202, "kanji": "親しい", "furigana": "したしい", "meaning": "Thân thiết"}, {"id": 203, "kanji": "鋭い", "furigana": "するどい", "meaning": "Sắc bén, nhạy bén"}, {"id": 204, "kanji": "狭い", "furigana": "せまい", "meaning": "Chật hẹp"}, {"id": 205, "kanji": "粗末", "furigana": "そまつ", "meaning": "Sơ sài, tồi tàn"}, {"id": 206, "kanji": "退屈", "furigana": "たいくつ", "meaning": "Nhàm chán"}, {"id": 207, "kanji": "頼もしい", "furigana": "たのもしい", "meaning": "Đáng tin cậy"}, {"id": 208, "kanji": "懐かしい", "furigana": "なつかしい", "meaning": "Hoài niệm, nhớ nhung"}, {"id": 209, "kanji": "苦い", "furigana": "にがい", "meaning": "Đắng"}, {"id": 210, "kanji": "激しい", "furigana": "はげしい", "meaning": "Dữ dội, mãnh liệt"}, {"id": 211, "kanji": "等しい", "furigana": "ひとしい", "meaning": "Ngang bằng, tương đương"}, {"id": 212, "kanji": "貧しい", "furigana": "まずしい", "meaning": "Nghèo khó"}, {"id": 213, "kanji": "勿体ない", "furigana": "もったいない", "meaning": "Lãng phí, uổng phí"}, {"id": 214, "kanji": "緩い", "furigana": "ゆるい", "meaning": "Lỏng lẻo"}, {"id": 215, "kanji": "明らか", "furigana": "あきらか", "meaning": "Rõ ràng, hiển nhiên"}, {"id": 216, "kanji": "豊か", "furigana": "ゆたか", "meaning": "Phong phú, giàu có"}, {"id": 217, "kanji": "穏やか", "furigana": "おだやか", "meaning": "Ôn hòa, điềm tĩnh"}, {"id": 218, "kanji": "確か", "furigana": "たしか", "meaning": "Chắc chắn, xác thực"}, {"id": 219, "kanji": "複雑", "furigana": "ふくざつ", "meaning": "Phức tạp"}, {"id": 220, "kanji": "単純", "furigana": "たんじゅん", "meaning": "Đơn giản, đơn thuần"}, {"id": 221, "kanji": "貴重", "furigana": "きちょう", "meaning": "Quý giá"}, {"id": 222, "kanji": "奇妙", "furigana": "きみょう", "meaning": "Kỳ lạ, quái dị"}, {"id": 223, "kanji": "器用", "furigana": "きよう", "meaning": "Khéo tay"}, {"id": 224, "kanji": "謙虚", "furigana": "けんきょ", "meaning": "Khiêm tốn"}, {"id": 225, "kanji": "豪華", "furigana": "ごうか", "meaning": "Xa hoa, lộng lẫy"}, {"id": 226, "kanji": "困難", "furigana": "こんなん", "meaning": "Khó khăn, gian nan"}, {"id": 227, "kanji": "盛ん", "furigana": "さかん", "meaning": "Thịnh vượng, sôi nổi"}, {"id": 228, "kanji": "重大", "furigana": "じゅうだい", "meaning": "Trọng đại, nghiêm trọng"}, {"id": 229, "kanji": "順調", "furigana": "じゅんちょう", "meaning": "Thuận lợi, trôi chảy"}, {"id": 230, "kanji": "素直", "furigana": "すなお", "meaning": "Ngoan ngoãn, thẳng thắn"}, {"id": 231, "kanji": "性格 / 正確", "furigana": "せいかく", "meaning": "Tính cách (N) / Chính xác (な)"}, {"id": 232, "kanji": "積極的", "furigana": "せっきょくてき", "meaning": "Tích cực, chủ động"}, {"id": 233, "kanji": "消極的", "furigana": "しょうきょくてき", "meaning": "Tiêu cực, thụ động"}, {"id": 234, "kanji": "適切", "furigana": "てきせつ", "meaning": "Thích hợp, thỏa đáng"}, {"id": 235, "kanji": "得意", "furigana": "とくい", "meaning": "Giỏi, sở trường"}, {"id": 236, "kanji": "苦手", "furigana": "にがて", "meaning": "Kém, không giỏi"}, {"id": 237, "kanji": "熱心", "furigana": "ねっしん", "meaning": "Nhiệt tình, hăng hái"}, {"id": 238, "kanji": "平気", "furigana": "へいき", "meaning": "Bình thản, không hề hấn gì"}, {"id": 239, "kanji": "面倒", "furigana": "めんどう", "meaning": "Phiền phức, rắc rối"}, {"id": 240, "kanji": "案外", "furigana": "あんがい", "meaning": "Ngoài dự đoán, không ngờ"}, {"id": 241, "kanji": "一気に", "furigana": "いっきに", "meaning": "Một mạch, liền một lúc"}, {"id": 242, "kanji": "一斉に", "furigana": "いっせいに", "meaning": "Đồng loạt"}, {"id": 243, "kanji": "一層", "furigana": "いっそう", "meaning": "Càng thêm, hơn nữa"}, {"id": 244, "kanji": "一体", "furigana": "いったい", "meaning": "Rốt cuộc là (dùng trong câu hỏi)"}, {"id": 245, "kanji": "いつでも", "furigana": "いつでも", "meaning": "Bất cứ lúc nào"}, {"id": 246, "kanji": "いつの間にか", "furigana": "いつのまにか", "meaning": "Lúc nào không hay"}, {"id": 247, "kanji": "おそらく", "furigana": "おそらく", "meaning": "Có lẽ, e là"}, {"id": 248, "kanji": "思わず", "furigana": "おもわず", "meaning": "Bất giác, vô thức"}, {"id": 249, "kanji": "主に", "furigana": "おもに", "meaning": "Chủ yếu"}, {"id": 250, "kanji": "必ずしも", "furigana": "かならずしも", "meaning": "Không hẳn là (đi với phủ định)"}, {"id": 251, "kanji": "かなり", "furigana": "かなり", "meaning": "Khá là"}, {"id": 252, "kanji": "決して", "furigana": "けっして", "meaning": "Tuyệt đối không (đi với phủ định)"}, {"id": 253, "kanji": "結局", "furigana": "けっきょく", "meaning": "Rốt cuộc, kết cục là"}, {"id": 254, "kanji": "げんに", "furigana": "げんに", "meaning": "Thực tế là"}, {"id": 255, "kanji": "こうやって", "furigana": "こうやって", "meaning": "Làm như thế này"}, {"id": 256, "kanji": "ごく", "furigana": "ごく", "meaning": "Vô cùng, cực kỳ"}, {"id": 257, "kanji": "これから", "furigana": "これから", "meaning": "Từ bây giờ"}, {"id": 258, "kanji": "幸い", "furigana": "さいわい", "meaning": "May mắn thay"}, {"id": 259, "kanji": "さらに", "furigana": "さらに", "meaning": "Hơn nữa, thêm nữa"}, {"id": 260, "kanji": "しかも", "furigana": "しかも", "meaning": "Hơn nữa, mà lại"}, {"id": 261, "kanji": "しばらく", "furigana": "しばらく", "meaning": "Một lát, một thời gian"}, {"id": 262, "kanji": "実は", "furigana": "じつは", "meaning": "Thực ra là"}, {"id": 263, "kanji": "じっと", "furigana": "じっと", "meaning": "Chằm chằm, đứng yên"}, {"id": 264, "kanji": "徐々に", "furigana": "じょじょに", "meaning": "Dần dần, từ từ"}, {"id": 265, "kanji": "すぐ", "furigana": "すぐ", "meaning": "Ngay lập tức"}, {"id": 266, "kanji": "少なくとも", "furigana": "すくなくとも", "meaning": "Ít nhất là"}, {"id": 267, "kanji": "ずっと", "furigana": "ずっと", "meaning": "Suốt, hơn hẳn"}, {"id": 268, "kanji": "せっかく", "furigana": "せっかく", "meaning": "Cất công, hiếm hoi"}, {"id": 269, "kanji": "絶対に", "furigana": "ぜったいに", "meaning": "Tuyệt đối"}, {"id": 270, "kanji": "たちまち", "furigana": "たちまち", "meaning": "Ngay lập tức, chớp mắt"}, {"id": 271, "kanji": "たっぷり", "furigana": "たっぷり", "meaning": "Đầy ắp, dồi dào"}, {"id": 272, "kanji": "たとえ", "furigana": "たとえ", "meaning": "Giả sử, cho dù"}, {"id": 273, "kanji": "すでに", "furigana": "すでに", "meaning": "Đã, rồi"}, {"id": 274, "kanji": "すっかり", "furigana": "すっかり", "meaning": "Hoàn toàn"}, {"id": 275, "kanji": "ずいぶん", "furigana": "ずいぶん", "meaning": "Khá là, tương đối"}, {"id": 276, "kanji": "せめて", "furigana": "せめて", "meaning": "Ít nhất là, chí ít"}, {"id": 277, "kanji": "ぜひ", "furigana": "ぜひ", "meaning": "Nhất định"}, {"id": 278, "kanji": "そういえば", "furigana": "そういえば", "meaning": "Nhắc mới nhớ"}, {"id": 279, "kanji": "それで", "furigana": "それで", "meaning": "Vì thế, do đó"}, {"id": 280, "kanji": "それに", "furigana": "それに", "meaning": "Hơn nữa, thêm vào đó"}, {"id": 281, "kanji": "それとも", "furigana": "それとも", "meaning": "Hay là"}, {"id": 282, "kanji": "大して", "furigana": "たいして", "meaning": "Không đáng kể (đi với phủ định)"}, {"id": 283, "kanji": "ただ", "furigana": "ただ", "meaning": "Chỉ là; nhưng mà"}, {"id": 284, "kanji": "確かに", "furigana": "たしかに", "meaning": "Quả thực là"}, {"id": 285, "kanji": "たまたま", "furigana": "たまたま", "meaning": "Tình cờ, ngẫu nhiên"}, {"id": 286, "kanji": "つまり", "furigana": "つまり", "meaning": "Tức là, tóm lại"}, {"id": 287, "kanji": "とうとう", "furigana": "とうとう", "meaning": "Cuối cùng thì (kết quả sau thời gian dài)"}, {"id": 288, "kanji": "どうしても", "furigana": "どうしても", "meaning": "Dù thế nào cũng"}, {"id": 289, "kanji": "当分", "furigana": "とうぶん", "meaning": "Trong một thời gian nữa"}, {"id": 290, "kanji": "特に", "furigana": "とくに", "meaning": "Đặc biệt là"}, {"id": 291, "kanji": "突然", "furigana": "とつぜん", "meaning": "Đột nhiên"}, {"id": 292, "kanji": "ともかく", "furigana": "ともかく", "meaning": "Khoan bàn đến..., dù sao thì"}, {"id": 293, "kanji": "なかなか", "furigana": "なかなか", "meaning": "Mãi mà không (phủ định) / Khá là (khẳng định)"}, {"id": 294, "kanji": "なぜなら", "furigana": "なぜなら", "meaning": "Bởi vì là"}, {"id": 295, "kanji": "なるべく", "furigana": "なるべく", "meaning": "Càng... càng tốt, cố gắng hết sức"}, {"id": 296, "kanji": "まるで", "furigana": "まるで", "meaning": "Cứ như thể là"}, {"id": 297, "kanji": "めったに", "furigana": "めったに", "meaning": "Hiếm khi (đi với phủ định)"}, {"id": 298, "kanji": "やはり", "furigana": "やはり", "meaning": "Quả nhiên là, đúng như dự đoán"}]')


class JLPTN3AnkiFlashcardApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Flashcard Từ Vựng JLPT N3 - Anki (298 từ)")
        self.root.geometry("780x540")
        self.root.minsize(700, 480)
        self.root.configure(bg="#f1f5f9")

        self.mastered_ids = self.load_progress()
        self.deck = list(CARDS)
        self.index = 0
        self.is_flipped = False

        self.reverse_mode = tk.BooleanVar(value=False)
        self.only_unmastered = tk.BooleanVar(value=False)
        self.range_var = tk.StringVar(value="Tất cả (1 - 298)")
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
            top_bar, text="Phạm vi:", font=("Segoe UI", 10), bg="#f1f5f9", fg="#334155"
        ).pack(side="left")

        ranges = [
            "Tất cả (1 - 298)",
            "1 - 50",
            "51 - 100",
            "101 - 150",
            "151 - 200",
            "201 - 250",
            "251 - 298",
        ]
        range_box = ttk.Combobox(
            top_bar,
            textvariable=self.range_var,
            values=ranges,
            state="readonly",
            width=18,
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
            text="Đảo mặt (Nghĩa → Kanji)",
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

        self.center_box = tk.Frame(self.card_frame, bg="#ffffff")
        self.center_box.pack(expand=True, fill="both", padx=24)
        self.center_box.bind("<Button-1>", lambda e: self.flip_card())

        self.primary_text = tk.Label(
            self.center_box,
            text="",
            font=("Yu Gothic UI", 40, "bold"),
            bg="#ffffff",
            fg="#0f172a",
            wraplength=660,
            justify="center",
        )
        self.primary_text.pack(expand=True, anchor="s", pady=(10, 6))
        self.primary_text.bind("<Button-1>", lambda e: self.flip_card())

        self.secondary_text = tk.Label(
            self.center_box,
            text="",
            font=("Segoe UI", 20, "bold"),
            bg="#ffffff",
            fg="#0f766e",
            wraplength=660,
            justify="center",
        )
        self.secondary_text.pack(expand=True, anchor="n", pady=(4, 8))
        self.secondary_text.bind("<Button-1>", lambda e: self.flip_card())

        self.hint_label = tk.Label(
            self.card_frame,
            text="",
            font=("Segoe UI", 10, "italic"),
            bg="#ffffff",
            fg="#64748b",
        )
        self.hint_label.pack(pady=(0, 14))
        self.hint_label.bind("<Button-1>", lambda e: self.flip_card())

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
            text="↺ Sắp xếp lại 1→298",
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

    def _get_range_bounds(self):
        val = self.range_var.get()
        if "Tất cả" in val:
            return 1, len(CARDS)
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
                    and keyword not in card["kanji"].lower()
                    and keyword not in card["furigana"].lower()
                    and keyword not in card["meaning"].lower()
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

    def _set_card_bg(self, bg: str):
        for widget in (
            self.card_frame,
            self.card_top,
            self.center_box,
            self.side_label,
            self.primary_text,
            self.secondary_text,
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
            self.primary_text.config(
                text="Không còn thẻ nào trong bộ lọc hiện tại.",
                font=("Segoe UI", 15, "bold"),
                fg="#64748b",
            )
            self.secondary_text.config(
                text="Hãy đổi phạm vi hoặc bỏ lọc 'Chỉ học thẻ chưa thuộc'.",
                font=("Segoe UI", 12),
                fg="#94a3b8",
            )
            self.hint_label.config(text="")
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

        reverse = self.reverse_mode.get()

        if not self.is_flipped:
            self._set_card_bg("#ffffff")
            if not reverse:
                self.side_label.config(text="MẶT TRƯỚC • KANJI", fg="#2563eb")
                self.primary_text.config(
                    text=card["kanji"],
                    font=("Yu Gothic UI", 42, "bold"),
                    fg="#0f172a",
                )
                self.secondary_text.config(text="")
            else:
                self.side_label.config(text="MẶT TRƯỚC • NGHĨA TIẾNG VIỆT", fg="#2563eb")
                self.primary_text.config(
                    text=card["meaning"],
                    font=("Segoe UI", 22, "bold"),
                    fg="#0f766e",
                )
                self.secondary_text.config(text="")
            self.hint_label.config(
                text="(Bấm vào thẻ hoặc nhấn Space để lật xem mặt sau)"
            )
        else:
            self._set_card_bg("#f0fdf4")
            if not reverse:
                self.side_label.config(
                    text="MẶT SAU • FURIGANA & NGHĨA", fg="#16a34a"
                )
                self.primary_text.config(
                    text=card["furigana"],
                    font=("Yu Gothic UI", 26, "bold"),
                    fg="#1d4ed8",
                )
                self.secondary_text.config(
                    text=card["meaning"],
                    font=("Segoe UI", 20, "bold"),
                    fg="#0f766e",
                )
            else:
                self.side_label.config(
                    text="MẶT SAU • KANJI & FURIGANA", fg="#16a34a"
                )
                self.primary_text.config(
                    text=card["kanji"],
                    font=("Yu Gothic UI", 36, "bold"),
                    fg="#0f172a",
                )
                self.secondary_text.config(
                    text=card["furigana"],
                    font=("Yu Gothic UI", 20, "bold"),
                    fg="#1d4ed8",
                )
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
    app = JLPTN3AnkiFlashcardApp(root)
    root.mainloop()
