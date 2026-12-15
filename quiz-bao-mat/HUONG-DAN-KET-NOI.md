# Nối bảng xếp hạng toàn công ty (Google Sheet + Apps Script)

File `bai-kiem-tra-bao-mat.html` đang ở chế độ thử: xếp hạng chỉ lưu trên từng máy.
Làm 5 bước dưới đây để mọi người dùng chung một bảng.

1. Tạo một Google Sheet mới (đặt tên tùy ý, ví dụ "Kết quả bài kiểm tra bảo mật").
2. Vào Tiện ích mở rộng > Apps Script. Xóa mã mẫu, dán toàn bộ nội dung `apps-script-bang-xep-hang.gs`, bấm Lưu.
3. Bấm Triển khai > Triển khai mới > loại "Ứng dụng web".
   - Thực thi dưới tên: Tôi.
   - Ai có quyền truy cập: Bất kỳ ai. (Cần để nhân viên không đăng nhập Google vẫn gửi và xem được.)
   - Cấp quyền khi Google hỏi, rồi sao chép "URL ứng dụng web" (dạng https://script.google.com/macros/s/.../exec).
4. Gửi URL đó cho người dựng file, hoặc chạy: `ENDPOINT="URL" python build_data.py` để dựng lại file có kết nối.
5. Gửi `bai-kiem-tra-bao-mat.html` cho nhân viên. Kết quả xuất hiện trong sheet "KetQua".

Lưu ý
- Điểm được chấm lại trong Apps Script bằng khóa đáp án, không tin điểm trình duyệt gửi.
- Ai có URL đều xem được tên, phòng ban, điểm trong bảng xếp hạng. Không đưa URL ra ngoài công ty.
- Sửa đề hoặc đáp án thì dựng lại cả file HTML lẫn file .gs rồi triển khai phiên bản mới.
- Muốn xóa dữ liệu thử: mở sheet "KetQua" và xóa các dòng (giữ dòng tiêu đề).
