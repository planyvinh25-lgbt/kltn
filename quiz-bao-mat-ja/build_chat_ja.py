# Dựng bản tiếng Nhật của trang trợ lý hỏi đáp từ ../quiz-bao-mat/tro-ly-hoi-dap.html (không sửa file gốc)
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, '..', 'quiz-bao-mat', 'tro-ly-hoi-dap.html'), encoding='utf-8').read()
R = [
 ('<html lang="vi">', '<html lang="ja">'),
 ('<title>Trợ lý hỏi đáp · Torilab</title>', '<title>Q&amp;Aチャットボット · Torilab</title>'),
 ('font-family:Inter,"Segoe UI",system-ui', 'font-family:Inter,"Noto Sans JP","Yu Gothic UI","Meiryo","Segoe UI",system-ui'),
 ('<div class="lab">Nền tảng học tập</div>', '<div class="lab">学習プラットフォーム</div>'),
 ('<i>▤</i>Học liệu</a><a><i>✎</i>Luyện tập</a><a class="on"><i>?</i>Trợ lý hỏi đáp</a><a><i>★</i>Bảng xếp hạng</a>', '<i>▤</i>教材</a><a><i>✎</i>演習</a><a class="on"><i>?</i>Q&amp;Aチャットボット</a><a><i>★</i>ランキング</a>'),
 ('<div class="lab">Tài liệu nguồn</div>', '<div class="lab">参照資料</div>'),
 ('<b>Chính sách mật khẩu và xác thực</b><span>Nhóm Bảo mật · đã duyệt</span>', '<b>パスワード・認証ポリシー</b><span>セキュリティチーム · 承認済み</span>'),
 ('<b>Chính sách phân loại dữ liệu</b><span>Nhóm Bảo mật · đã duyệt</span>', '<b>データ分類ポリシー</b><span>セキュリティチーム · 承認済み</span>'),
 ('<b>Quy trình xử lý sự cố</b><span>Nhóm Bảo mật · đã duyệt</span>', '<b>インシデント対応手順</b><span>セキュリティチーム · 承認済み</span>'),
 ('<b>Học liệu Chặng A–D</b><span>Chuyến bay bảo mật</span>', '<b>ステージA〜Dの教材</b><span>セキュリティフライト</span>'),
 ('Trợ lý trả lời dựa trên các tài liệu do nhóm Bảo mật lựa chọn. Câu hỏi ngoài phạm vi tài liệu, vui lòng liên hệ nhóm Bảo mật.', 'チャットボットは、セキュリティチームが選定した資料に基づいて回答します。資料の範囲外の質問は、セキュリティチームにお問い合わせください。'),
 ('<span class="pill">Ôn tập</span><span class="who">Người học: Chim Sẻ Việt</span>', '<span class="pill">復習</span><span class="who">受講者：スズメ</span>'),
 ('<h1>Trợ lý hỏi đáp an toàn thông tin</h1><p>Hỏi về quy định, khái niệm và tình huống trong học liệu</p></div><span class="tag">Chỉ dùng khi học và ôn tập</span>', '<h1>情報セキュリティQ&amp;Aチャットボット</h1><p>教材に出てくるルール、用語、シナリオについて質問できます</p></div><span class="tag">学習・復習時のみ利用可</span>'),
 ('<span class="day">Hôm nay · 14:05</span>', '<span class="day">今日 · 14:05</span>'),
 ('Dữ liệu Mật và dữ liệu Hạn chế khác nhau thế nào khi cần gửi cho đối tác?', '取引先に送る場合、「機密」データと「制限」データでは何が違いますか？'),
 ('Hai mức này được quy định kênh gửi khác nhau:', 'この2つのレベルは、送信に使える経路が異なります。'),
 ('<b>Dữ liệu Mật</b> có thể gửi qua thư điện tử khi chính sách cho phép. Tệp phải được mã hóa, còn mật khẩu giải mã gửi qua một kênh độc lập, ví dụ gọi điện cho người nhận.', '<b>「機密」データ</b>は、ポリシーで認められている場合にメールで送信できます。ファイルは暗号化し、復号パスワードは受信者への電話など別の経路で伝えます。'),
 ('<b>Dữ liệu Hạn chế</b> chỉ được trao đổi qua kênh doanh nghiệp đã phê duyệt, không gửi qua thư điện tử hoặc kho lưu trữ cá nhân.', '<b>「制限」データ</b>は、承認済みの社内経路でのみやり取りでき、メールや個人のストレージでは送信しません。'),
 ('Nếu chưa chắc tài liệu thuộc mức nào, bạn hãy hỏi nhóm Bảo mật trước khi gửi.', '資料がどのレベルに当たるか分からない場合は、送信前にセキュリティチームに確認してください。'),
 ('<div class="cite"><span>Chính sách phân loại dữ liệu</span><span>Học liệu Chặng C</span></div>', '<div class="cite"><span>データ分類ポリシー</span><span>ステージCの教材</span></div>'),
 ('Vì sao máy có dấu hiệu bị xâm nhập thì phải giữ nguồn, không tắt máy?', '侵入の兆候がある端末は、なぜ電源を切らずにそのままにしておく必要があるのですか？'),
 ('Ngắt kết nối mạng giúp chặn việc điều khiển máy từ xa. Còn giữ nguyên nguồn máy là để bảo toàn dữ liệu tạm thời trong bộ nhớ, như tiến trình và kết nối đang chạy. Các dữ liệu này sẽ mất khi tắt máy, trong khi nhóm Bảo mật cần chúng để điều tra.<br>Sau khi ngắt mạng, bạn báo ngay cho Phòng Kỹ thuật và không tự xử lý thêm trên máy.', 'ネットワークを切断すると、端末の遠隔操作を防げます。一方、電源を入れたままにするのは、実行中のプロセスや接続など、メモリ上の一時データを保全するためです。これらのデータは電源を切ると失われますが、セキュリティチームの調査に必要です。<br>ネットワークを切断したら、すぐに技術部に報告し、それ以上自分で端末を操作しないでください。'),
 ('<div class="cite"><span>Quy trình xử lý sự cố</span><span>Học liệu Chặng B</span></div>', '<div class="cite"><span>インシデント対応手順</span><span>ステージBの教材</span></div>'),
 ('<span>Mật khẩu tài khoản quản trị dài bao nhiêu ký tự?</span><span>Báo cáo thư đáng ngờ qua kênh nào?</span><span>Mất điện thoại có tài khoản công ty thì làm gì trước?</span>', '<span>管理者アカウントのパスワードは何文字必要ですか？</span><span>不審メールはどの窓口に報告しますか？</span><span>会社のアカウントが入ったスマートフォンを紛失したら、まず何をしますか？</span>'),
 ('<span>Nhập câu hỏi về quy định an toàn thông tin…</span><b>Gửi</b>', '<span>情報セキュリティのルールについて質問を入力…</span><b>送信</b>'),
 ('Trợ lý không được sử dụng trong bài kiểm tra chính thức.', 'チャットボットは本番のテストでは使用できません。'),
]
R.append(('</style>', 'body{word-break:auto-phrase;text-wrap:pretty}</style>'))
miss = [a[:60] for a, b in R if a not in t]
for a, b in R: t = t.replace(a, b)
VI = re.compile(r'[ăâđêôơưàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵĂÂĐÊÔƠƯ]')
left = [(i + 1, l.strip()[:120]) for i, l in enumerate(t.split('\n')) if VI.search(l)]
open(os.path.join(HERE, 'tro-ly-hoi-dap-ja.html'), 'w', encoding='utf-8').write(t)
print('không khớp:', miss); print('còn chữ Việt:', left)
