// Chụp lại 3 hình cho bản dịch JA của KLTN (図2.2, 2.3, 2.5) từ HTML tiếng Nhật
// Chạy: node shot_ja.js <thư mục ra>
const path = require('path');
const { chromium } = require('C:/node-portable/node-v24.18.0-win-x64/node_modules/playwright');
const OUT = process.argv[2] || path.join(__dirname, 'anh-giao-dien-ja');
const fs = require('fs'); fs.mkdirSync(OUT, { recursive: true });
const url = f => 'file:///' + path.join(__dirname, f).replace(/\\/g, '/');

(async () => {
  const br = await chromium.launch({ channel: 'chrome' });
  const ctx = await br.newContext({ viewport: { width: 1300, height: 900 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
  const pg = await ctx.newPage();

  // ---- Chatbot (図2.3)
  await pg.goto(url('tro-ly-hoi-dap-ja.html')); await pg.waitForTimeout(600);
  await pg.screenshot({ path: path.join(OUT, '13-tro-ly-hoi-dap-ja.png'), fullPage: true });

  // ---- Quiz
  await pg.goto(url('bai-kiem-tra-bao-mat-ja.html'));
  await pg.evaluate(() => { localStorage.clear(); localStorage.setItem('torilab-quiz-prog', JSON.stringify({ xp: 930, badges: { A: true, B: true, C: true, D: true } })); });
  await pg.reload(); await pg.waitForTimeout(400);

  // Bắt đầu lượt làm, cố định thứ tự đáp án theo ảnh gốc
  await pg.evaluate(() => {
    $('.shell').style.gridTemplateColumns = ''; newAttempt('スズメ', 'ソフトウェア開発');
    const ord = (i, keys) => { const q = S.qs[i]; q.opts = keys.map(k => q.opts.find(o => o[0] === k)); };
    ord(0, ['D', 'A', 'B', 'C']);   // Q1 như ảnh (b)
    ord(8, ['D', 'A', 'B', 'C']);   // Q9 như ảnh (a)
    // trả lời: đúng hết trừ 1 câu mỗi chặng (A:Q2, B:Q8, C:Q14, D:Q21) -> 21/25
    const wrong = { 1: 1, 7: 1, 13: 1, 20: 1 };
    S.qs.forEach((q, i) => { S.sel[i] = wrong[i] ? [q.opts.map(o => o[0]).find(k => !q.a.includes(k))] : [...q.a]; });
  });

  // (a) HUD chuyến bay ở chướng ngại 7 (Chặng B)
  await pg.evaluate(() => { S.i = 6; S.max = 8; renderQ(); });
  await pg.waitForTimeout(1200);
  await pg.locator('#track').screenshot({ path: path.join(OUT, '05a-hud-chuyen-bay-ja.png') });

  // (a) câu 9 đang làm
  await pg.evaluate(() => { S.i = 8; renderQ(); scrollTo(0, 0); });
  await pg.waitForTimeout(1200);
  await pg.locator('#view > .card').first().screenshot({ path: path.join(OUT, '03-dang-lam-chon-mot-ja.png') });

  // Nộp bài, bảng xếp hạng chế độ toàn công ty (dữ liệu giống ảnh gốc)
  await pg.evaluate(() => {
    BTAB = 'phong-ban';
    boardFetch = async () => ({ mode: 'cloud', rows: [
      { id: 1, name: 'ツバメ', dept: 'ソフトウェア開発', s: 25, t: 900 },
      { id: 2, name: 'メジロ', dept: '総務人事部', s: 22, t: 1000 },
      { id: S.id, name: 'スズメ', dept: 'ソフトウェア開発', s: 21, t: 1100 },
      { id: 4, name: 'ヒバリ', dept: '品質保証', s: 19, t: 1200 } ] });
    S.played = true; S.left = DURATION - 1100; finish(false);
  });
  await pg.waitForTimeout(1500);
  const shotBetween = async (fromSel, toSel, file, pad = 0) => {
    const a = await pg.locator(fromSel).first().boundingBox(), b = await pg.locator(toSel).first().boundingBox();
    const card = await pg.locator('#view .card').nth(1).boundingBox();
    await pg.screenshot({ path: path.join(OUT, file), fullPage: true,
      clip: { x: card.x, y: a.y - 16, width: card.width, height: b.y + b.height - a.y + 16 + pad } });
  };
  // (b) huy hiệu + XP: từ tiêu đề バッジ tới hết hộp xp
  await pg.evaluate(() => { [...document.querySelectorAll('h2')].find(h => h.textContent === 'バッジ').id = 'h-bd'; });
  await shotBetween('#h-bd', '.xpbox', '07-huy-hieu-va-xp-ja.png', 16);
  // (c) xếp hạng phòng ban
  await shotBetween('.lbhead', '#board', '08b-xep-hang-phong-ban-ja.png', 16);

  // (b) đáp án và giải thích
  await pg.evaluate(() => { S.i = 0; renderReview(); scrollTo(0, 0); });
  await pg.waitForTimeout(500);
  const card = await pg.locator('#view .card').first().boundingBox();
  const r0 = await pg.locator('#r0').boundingBox();
  await pg.screenshot({ path: path.join(OUT, '09-xem-dap-an-ja.png'), fullPage: true,
    clip: { x: card.x, y: card.y, width: card.width, height: r0.y + r0.height - card.y + 16 } });
  await br.close();
  console.log('ok', OUT);
})();
