/**
 * Bảng xếp hạng toàn công ty cho bài kiểm tra Bảo mật Thông tin (Torilab).
 * Dán file này vào Google Sheet: Tiện ích mở rộng > Apps Script, rồi Triển khai > Ứng dụng web.
 * Điểm được chấm lại tại đây bằng khóa đáp án bên dưới, không tin điểm do trình duyệt gửi.
 */
const SHEET_NAME = 'KetQua';
const KEY = ["C", "ABCD", "C", "ABD", "B", "B", "ACE", "B", "C", "B", "BCE", "C", "B", "BC", "ACDF", "ABD", "B", "B", "C", "C", "C", "C", "B", "C", "B"];            // đáp án đúng từng câu 1..25 (chữ cái đã sắp xếp)
const DEPTS = ["Phát triển phần mềm", "Đảm bảo chất lượng", "Bảo mật", "Kỹ thuật trí tuệ nhân tạo", "Phòng Sản phẩm/Dự án", "Phòng Hành chính Nhân sự"];
const MAX_ROWS = 5000;

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let s = ss.getSheetByName(SHEET_NAME);
  if (!s) {
    s = ss.insertSheet(SHEET_NAME);
    s.appendRow(['id', 'thoi_gian_nop', 'ten', 'phong_ban', 'cau_dung', 'giay_lam_bai', 'dap_an_da_chon']);
  }
  return s;
}

function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function doGet(e) {
  if (!e || !e.parameter || e.parameter.action !== 'list') return out_({ ok: true });
  const v = sheet_().getDataRange().getValues().slice(1).slice(-MAX_ROWS);
  return out_({
    ok: true,
    rows: v.map(function (r) {
      return { id: String(r[0]), ts: String(r[1]), name: r[2], dept: r[3], s: Number(r[4]), t: Number(r[5]) };
    })
  });
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const d = JSON.parse(e.postData.contents);
    const id = String(d.id || '');
    if (!/^\d{10,15}$/.test(id)) throw new Error('id');
    let name = String(d.name || '').replace(/\s+/g, ' ').trim().slice(0, 24);
    if (!name) throw new Error('name');
    if (DEPTS.indexOf(d.dept) < 0) throw new Error('dept');
    const t = Math.max(0, Math.min(3600, Math.round(Number(d.t) || 0)));
    if (!Array.isArray(d.ans) || d.ans.length !== KEY.length) throw new Error('ans');
    const ans = d.ans.map(function (a) { return String(a || '').toUpperCase().split('').sort().join(''); });
    let score = 0;
    for (let i = 0; i < KEY.length; i++) if (ans[i] === KEY[i]) score++;
    const s = sheet_();
    const ids = s.getRange(2, 1, Math.max(s.getLastRow() - 1, 1), 1).getValues().map(function (r) { return String(r[0]); });
    if (ids.indexOf(id) >= 0) return out_({ ok: true, s: score, dup: true });
    if (/^[=+\-@]/.test(name)) name = "'" + name;   // chặn công thức trong Sheet
    s.appendRow([id, new Date(), name, d.dept, score, t, ans.join('|')]);
    return out_({ ok: true, s: score });
  } catch (err) {
    return out_({ ok: false, error: String(err && err.message || err) });
  } finally {
    lock.releaseLock();
  }
}
