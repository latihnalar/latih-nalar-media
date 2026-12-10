// A1 · Kursi yang Ditarik (nalar_, Lakon Sketsa v2, tema AI): Raka, Laras, Pak Hendra, Nalo
const RAKA = { cols: ['#6fa8dc', '#6fa8dc'], hat: 'hair', hairCol: '#23232b', lanyard: '#d94f4f', belt: false };
const LARAS = { cols: ['#7c8594', '#7c8594'], hat: 'hair', hairStyle: 'bob', hairCol: '#3b2a24', shirt: '#ffffff', belt: false };
const HENDRA = { cols: ['#7a8a3a', '#7a8a3a'], hat: 'hair', hairStyle: 'bald', hairCol: '#8d8d8d', mustache: '#3a3030', collar: '#8fa046' };
const C = (base, extra) => Object.assign({}, base, extra);
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const pop = (lt, at, d = .35) => backOut(clamp((lt - at) / d));
const walk = (t, amp = .35, sp = 9) => ({ L: [Math.sin(t * sp) * amp + .05, -.1 - Math.max(0, Math.sin(t * sp)) * .3], R: [-Math.sin(t * sp) * amp + .05, -.1 - Math.max(0, -Math.sin(t * sp)) * .3] });
const camOf = (t, lt, z0 = 1, zr = .02, a = 3) => { const hh = handheld(t, a); return { x: 540 + hh[0], y: 960 + hh[1], z: z0 + lt * zr, r: 0 }; };
const nameTag = (ctx, x, y, k, str, fill) => { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); drawSign(ctx, 0, 0, 260, 96, str, fill, 52); ctx.restore(); };
const sheetScreen = (n) => c => { c.fillStyle = '#fff'; c.fillRect(-184, -114, 368, 228); c.fillStyle = AI.sheet; c.fillRect(-184, -114, 368, 30); for (let r = 0; r < 6; r++) { line(c, -170, -66 + r * 30, 170, -66 + r * 30, 2, '#cfd8e0'); if (r < n) { c.fillStyle = '#9fb3c8'; c.fillRect(-160, -60 + r * 30, 90 + (r * 37) % 80, 14); c.fillRect(20, -60 + r * 30, 60, 14); } } };
const SHOTS = [];

// 1 Ini Raka dan Laras
SHOTS.push({ start: 0, end: 2.9, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.02, .02);
  officeBG(ctx, cam, t, { winX: 540, winY: 330 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 220, 1340, .9, '#56708a'); drawChair(ctx, 740, 1340, .9, '#56708a');
  drawStick(ctx, C(LARAS, { x: 220, y: 1420, s: 440, arms: { L: [.3, -.1], R: lt > .9 ? [2.5 + Math.sin(t * 9) * .2, .3] : [.3, -.1] }, face: { eyes: 'happy', mouth: 'smile', look: [.3, 0] } }));
  drawStick(ctx, C(RAKA, { x: 740, y: 1420, s: 440, arms: { L: lt > .24 ? [2.5 + Math.sin(t * 9) * .2, .3] : [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', mouth: 'grin', look: [-.3, 0] } }));
  drawDesk(ctx, 300, 1300, .55, t, { monX: 170, plant: true, screen: sheetScreen(6) });
  drawDesk(ctx, 820, 1300, .55, t, { monX: 170, messy: 4, screen: sheetScreen(1) });
  nameTag(ctx, 220, 760, pop(lt, .9), 'Laras', AI.lime);
  nameTag(ctx, 740, 760, pop(lt, .24), 'Raka', '#8fd3f5');
} });

// 2 Admin penjualan di konveksi Pak Hendra
SHOTS.push({ start: 2.9, end: 5.48, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1, .03);
  officeBG(ctx, cam, t, { win: false, sign: 'KONVEKSI PAK HENDRA', signX: 540 });
  applyCam(ctx, cam, 1);
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3 - i; j++) { const bx = 130 + j * 150 + i * 75, by = 1180 - i * 120; rrect(ctx, bx - 70, by - 120, 140, 120, 8); fillStroke(ctx, '#d9a86a', 6); line(ctx, bx - 70, by - 60, bx + 70, by - 60, 4, 'rgba(80,40,10,.4)'); }
  text(ctx, 'SERAGAM', 280, 1120, 34, INK, '#fff', 6);
  const wx = kf(lt, [[0, 1250], [1.1, 780, easeOut]]);
  drawStick(ctx, C(HENDRA, { x: wx, y: 1500, s: 640, legs: lt < 1.1 ? walk(t) : undefined, arms: lt > 1.2 ? POSE.hips.arms : { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', look: [-.5, 0], mouth: 'flat', browAng: .1 } }));
  const k = pop(lt, .3); if (k > 0) { ctx.save(); ctx.translate(540, 470); ctx.scale(k, k); drawSign(ctx, 0, 0, 520, 100, 'admin penjualan', '#fff', 50); ctx.restore(); }
} });

// 3 Tiap sore, Laras sudah merapikan meja
SHOTS.push({ start: 5.48, end: 8.54, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.02, .02);
  officeBG(ctx, cam, t, { sunset: true, winX: 830, winY: 320 });
  applyCam(ctx, cam, 1);
  drawClock(ctx, 230, 380, 110, 16, kf(lt, [[0, 40], [3, 58]]), { label: '16.45' });
  drawChair(ctx, 330, 1490, 1.3, '#56708a');
  const stretch = lt > 1.6;
  drawStick(ctx, C(LARAS, { x: 330, y: 1620, s: 700, arms: stretch ? POSE.handsUp.arms : { L: [.6, -.9], R: [.6, -.9] }, face: { eyes: 'happy', mouth: stretch ? 'grin' : 'smile', look: [.4, 0] } }));
  drawDesk(ctx, 540, 1420, .95, t, { monX: 260, mug: true, mugX: -260, screen: c => { c.fillStyle = AI.lime; c.fillRect(-184, -114, 368, 228); text(c, 'Selesai', 0, 0, 56, INK, null, 0); } });
  if (stretch) { sparkle(ctx, 620, 760, 50 * clamp((lt - 1.6) * 3)); sparkle(ctx, 120, 900, 34 * clamp((lt - 1.8) * 3)); }
} });

// 4 Raka masih menyalin pesanan dari email ke spreadsheet
SHOTS.push({ start: 8.54, end: 11.3, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.02, .03, 4);
  officeBG(ctx, cam, t, { sunset: true, winX: 220, winY: 320 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 700, 1490, 1.3, '#56708a');
  // envelopes raining in
  for (let i = 0; i < 9; i++) { const R = rng(i + 20); const p = ((lt * .7 + R()) % 1); drawEnvelope(ctx, lerp(1150, 420, p), lerp(200 + R() * 300, 1100, p), .7, p * 3 + i); }
  drawStick(ctx, C(RAKA, { x: 700, y: 1620, s: 700, headTilt: Math.sin(t * 7) * .03, arms: { L: [.9 + Math.sin(t * 22) * .15, -1.4], R: [.9 + Math.cos(t * 22) * .15, -1.4] }, face: { eyes: 'normal', look: [-.6, .4], mouth: 'flat', browAng: -.2 } }));
  drawDesk(ctx, 540, 1420, .95, t, { monX: -280, messy: 6 + lt * 3, screen: sheetScreen(Math.floor(lt)) });
  sweat(ctx, 880, 960, 40, .9);
} });

// 5 Satu per satu (layar)
SHOTS.push({ start: 11.3, end: 13.54, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .05, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#2b2d3a'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  rrect(ctx, 60, 300, 960, 900, 24); fillStroke(ctx, '#f7f9fc', 10);
  text(ctx, 'Kotak Masuk', 290, 370, 40, '#3b4a5a', null, 0); text(ctx, 'Rekap Pesanan', 790, 370, 40, AI.sheet, null, 0);
  line(ctx, 540, 320, 540, 1180, 5, '#cfd8e0');
  for (let i = 0; i < 7; i++) { rrect(ctx, 100, 420 + i * 105, 400, 86, 14); fillStroke(ctx, i === 0 ? '#fff3c4' : '#fff', 5); drawEnvelope(ctx, 150, 463 + i * 105, .35); line(ctx, 200, 450 + i * 105, 450 - (i * 31) % 90, 450 + i * 105, 9, '#9fb3c8'); line(ctx, 200, 480 + i * 105, 380, 480 + i * 105, 7, '#cfd8e0'); }
  const filled = 2 + Math.floor(lt / .75);
  for (let i = 0; i < 7; i++) { line(ctx, 580, 470 + i * 100, 1000, 470 + i * 100, 3, '#cfd8e0'); if (i < filled) { line(ctx, 600, 440 + i * 100, 760, 440 + i * 100, 10, '#9fb3c8'); line(ctx, 820, 440 + i * 100, 900, 440 + i * 100, 10, '#9fb3c8'); } }
  // dragged item (slow)
  const p = (lt % .75) / .75;
  const ax = lerp(300, 790, ease(p)), ay = lerp(463, 440 + filled * 100, ease(p));
  rrect(ctx, ax - 110, ay - 30, 220, 60, 12); fillStroke(ctx, '#fff3c4', 5); line(ctx, ax - 80, ay, ax + 70, ay, 9, '#9fb3c8');
  path(ctx, [[ax + 60, ay + 10], [ax + 60, ay + 80], [ax + 78, ay + 64], [ax + 94, ay + 96], [ax + 106, ay + 90], [ax + 90, ay + 58], [ax + 114, ay + 56]]); fillStroke(ctx, '#fff', 6);
  drawSign(ctx, 540, 1550, 380, 110, `${filled} / 48`, '#ff6b57', 60);
} });

// 6 Laporan telat lagi
SHOTS.push({ start: 13.54, end: 15.16, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.02, .04, 3);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#ffd9d3'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  const mm = kf(lt, [[0, 0], [.8, 150, easeOut]]);
  drawClock(ctx, 540, 520, 200, 17 + Math.floor(mm / 60), mm % 60, { hand: '#e0392f' });
  ctx.save(); ctx.translate(540, 1080); ctx.rotate(-.05);
  rrect(ctx, -230, -150, 460, 300, 16); fillStroke(ctx, '#fffdf6', 8); text(ctx, 'LAPORAN HARIAN', 0, -95, 40, INK, null, 0);
  for (let i = 0; i < 3; i++) line(ctx, -180, -30 + i * 50, 150 - i * 40, -30 + i * 50, 10, '#c9c2b2');
  const k = pop(lt, .75, .25);
  if (k > 0) { ctx.save(); ctx.rotate(-.25); ctx.scale(2 - k, 2 - k); ctx.globalAlpha = clamp(k * 1.5); rrect(ctx, -180, -60, 360, 120, 14); ctx.lineWidth = 14; ctx.strokeStyle = '#e0392f'; ctx.stroke(); text(ctx, 'TELAT', 0, 4, 92, '#e0392f', null, 0); ctx.restore(); }
  ctx.restore();
} });

// 7 Pak Hendra marah lagi
SHOTS.push({ start: 15.16, end: 17.18, tr: 'whip', draw(ctx, lt, t) {
  const shk = lt > .5 && lt < 1.4 ? shake(t * 4, 9) : [0, 0];
  const cam = { x: 540 + shk[0], y: 960 + shk[1], z: 1.04 + lt * .03, r: 0 };
  officeBG(ctx, cam, t, { sunset: true, winX: 870, winY: 300 });
  applyCam(ctx, cam, 1);
  drawStick(ctx, C(HENDRA, { x: 330, y: 1560, s: 780, arms: { L: [.9, -2.2], R: [2.2, -.4 + Math.sin(t * 14) * .2] }, face: { eyes: 'normal', look: [.6, .2], mouth: 'teeth', browAng: .45, browUp: -.5 } }));
  angerMark(ctx, 450, 770, 50);
  drawStick(ctx, C(RAKA, { x: 850, y: 1560, s: 470, squash: .9, flip: -1, arms: { L: [.15, -.3], R: [.15, -.3] }, face: { eyes: 'wide', look: [.4, -.4], mouth: 'frown', browUp: 1 } }));
  sweat(ctx, 760, 1080, 34, 1); sweat(ctx, 950, 1060, 28, 1);
  const k = pop(lt, .25); if (k > 0) { ctx.save(); ctx.translate(560, 420); ctx.scale(k, k); drawBubble(ctx, 0, 0, 600, 160, 'TELAT LAGI?!', -160, 210, { fill: '#fff', col: '#e0392f', size: 76 }); ctx.restore(); }
} });

// 8 Raka lembur lagi
SHOTS.push({ start: 17.18, end: 18.98, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.02, .03, 2);
  officeBG(ctx, cam, t, { night: true, winX: 260, winY: 320 });
  applyCam(ctx, cam, 1);
  drawClock(ctx, 820, 360, 100, 21, 30, { label: '21.30', labelCol: '#fff3b0' });
  drawChair(ctx, 540, 1490, 1.3, '#3f4f66');
  const yawn = lt > .7 && lt < 1.6;
  drawStick(ctx, C(RAKA, { x: 540, y: 1620, s: 700, headTilt: yawn ? -.12 : .05, arms: yawn ? { L: [.6, -.9], R: [2.7, .9] } : { L: [.9, -1.4], R: [.9, -1.4] }, face: { eyes: yawn ? 'squint' : 'half', look: [0, .5], mouth: yawn ? 'o' : 'flat' } }));
  drawDesk(ctx, 540, 1420, .95, t, { monX: 250, messy: 9, mug: true, mugX: -280, steam: 0, screenCol: '#dfe9f2', screen: sheetScreen(3) });
  // desk lamp glow
  const g = ctx.createRadialGradient(540, 1200, 50, 540, 1200, 700); g.addColorStop(0, 'rgba(255,230,150,.25)'); g.addColorStop(1, 'rgba(255,230,150,0)'); ctx.fillStyle = g; ctx.fillRect(-200, 400, 1500, 1400);
  if (yawn) text(ctx, 'hoaahm', 780, 960, 52, '#fff3b0', INK, 8);
} });

// 9 Sampai Laras menarik kursinya ke meja Raka
SHOTS.push({ start: 18.98, end: 22.0, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .02);
  officeBG(ctx, cam, t, { winX: 540, winY: 320 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 760, 1400, .95, '#56708a');
  drawStick(ctx, C(RAKA, { x: 760, y: 1490, s: 470, arms: { L: [.9, -1.4], R: [.9, -1.4] }, face: { eyes: 'half', look: lt > 1.6 ? [-.8, 0] : [0, .5], mouth: 'flat' } }));
  drawDesk(ctx, 820, 1350, .6, t, { monX: 190, messy: 5, screen: sheetScreen(2) });
  const lx = kf(lt, [[0, 40], [2.0, 440, easeOut]]); const moving = lt < 2.0;
  drawChair(ctx, lx - 150, 1300, .95, '#7aa37a', Math.sin(t * 12) * .02 * (moving ? 1 : 0));
  drawStick(ctx, C(LARAS, { x: lx, y: 1400, s: 470, legs: moving ? walk(t) : undefined, arms: { L: [1.25, -.3], R: [.3, -.1] }, face: { eyes: 'normal', look: [.8, 0], mouth: 'smile' } }));
  if (moving) for (let i = 0; i < 3; i++) puff(ctx, lx - 260 - i * 50, 1395, 24 + i * 6, t, '#eef2ec', i + 3, .7 - i * .2);
} });

// 10 Sini, aku tunjukin
SHOTS.push({ start: 22.0, end: 23.64, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.05, .04);
  officeBG(ctx, cam, t, { winX: 860, winY: 300 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 260, 1470, 1.2, '#7aa37a'); drawChair(ctx, 640, 1470, 1.2, '#56708a');
  drawStick(ctx, C(LARAS, { x: 260, y: 1600, s: 620, arms: { L: [.3, -.1], R: [1.6, -.2] }, face: { eyes: 'happy', look: [.6, 0], mouth: 'grin' } }));
  drawStick(ctx, C(RAKA, { x: 640, y: 1600, s: 620, arms: { L: [.3, -.1], R: [.3, -.1] }, headTilt: .08, face: { eyes: 'normal', look: [-.7, 0], mouth: 'o', browOne: 1 } }));
  drawDesk(ctx, 600, 1420, .85, t, { monX: 380, messy: 5, screen: sheetScreen(2) });
  const k = pop(lt, .05); if (k > 0) { ctx.save(); ctx.translate(380, 440); ctx.scale(k, k); drawBubble(ctx, 0, 0, 560, 150, 'Sini, aku tunjukin.', -100, 210, { size: 56 }); ctx.restore(); }
} });

// 11 buka Gemini, geser Chat -> Tasks
SHOTS.push({ start: 23.64, end: 27.9, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .03, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#2b2d3a'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  const open = backOut(clamp(lt / .4));
  ctx.save(); ctx.translate(540, 820); ctx.scale(.6 + .4 * open, .6 + .4 * open); ctx.translate(-540, -820);
  const tg = clamp((lt - 3.5) / .3);
  drawAppScreen(ctx, 540, 820, 960, 1000, { title: 'Gemini', body: (c) => {
    text(c, tg > .5 ? 'Beri Gemini tugas' : 'Halo, ada yang bisa dibantu?', 0, -180, 46, '#3b4a5a', null, 0);
    rrect(c, -400, 40, 800, 150, 34); fillStroke(c, '#fff', 6); text(c, tg > .5 ? 'Tulis tugas…' : 'Tanya apa saja…', -360, 115, 40, '#9aa5b1', null, 0, 'Poppins', 700, 'left');
    drawToggle(c, 0, 330, ease(tg));
  } });
  ctx.restore();
  // cursor travelling to toggle
  const cx = kf(lt, [[.6, 980], [3.2, 655]]), cy = kf(lt, [[.6, 1500], [3.2, 1170]]);
  const press = lt > 3.4 && lt < 3.7 ? .85 : 1;
  ctx.save(); ctx.translate(cx, cy); ctx.scale(press * 1.4, press * 1.4); path(ctx, [[0, 0], [0, 70], [18, 54], [34, 86], [46, 80], [30, 48], [54, 46]]); fillStroke(ctx, '#fff', 6); ctx.restore();
  if (tg > .9) sparkle(ctx, 780, 1100, 40);
} });

// 12 Gmail dan Google Sheets sudah tersambung
SHOTS.push({ start: 27.9, end: 31.1, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .03, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#2b2d3a'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  drawAppScreen(ctx, 540, 820, 960, 1000, { title: 'Gemini · Tasks', body: (c) => {
    text(c, 'Aplikasi terhubung', 0, -260, 46, '#3b4a5a', null, 0);
    const a = pop(lt, .35), b = pop(lt, 1.0);
    if (a > 0) { c.save(); c.translate(0, -80); c.scale(a, a); drawChip(c, 0, 0, 'Gmail', 'mail', clamp((lt - 2.15) / .3)); c.restore(); }
    if (b > 0) { c.save(); c.translate(0, 90); c.scale(b, b); drawChip(c, 0, 0, 'Google Sheets', 'sheet', clamp((lt - 2.35) / .3)); c.restore(); }
  } });
  drawNalo(ctx, 900, 1450, .55, t, { alpha: clamp((lt - 2.3) * 3), eyes: 'happy' });
} });

// 13 Lalu ia mengetik satu tugas: setiap jam tiga sore, ambil pesanan baru dari email
const PROMPT = 'Setiap jam 15.00, ambil pesanan baru dari email, masukkan ke sheet Rekap Pesanan, dan buatkan ringkasan untuk Pak Hendra.';
SHOTS.push({ start: 31.1, end: 37.02, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .015, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#2b2d3a'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  const n = Math.floor(kf(lt, [[1.6, 0], [5.9, 50, x => x]]));
  drawAppScreen(ctx, 540, 820, 960, 1000, { title: 'Gemini · Tasks', body: (c) => {
    drawToggle(c, 0, -280, 1);
    const k = pop(lt, .3); c.save(); c.translate(0, -100); c.scale(k, k); drawSign(c, 0, 0, 360, 90, 'Tugas baru', AI.lime, 44); c.restore();
    rrect(c, -420, 0, 840, 380, 30); fillStroke(c, '#fff', 6);
    const str = PROMPT.slice(0, n) + ((t * 2) % 1 < .5 ? '|' : '');
    wrapText(c, str, -380, 60, 760, 48, 66, INK);
  } });
  // clock icon reminder
  const k2 = pop(lt, 2.4); if (k2 > 0) { ctx.save(); ctx.translate(880, 1450); ctx.scale(k2, k2); drawClock(ctx, 0, 0, 90, 15, 0, { face: '#fff3c4' }); ctx.restore(); }
  // small heads watching
  drawStick(ctx, C(LARAS, { x: 170, y: 1850, s: 500, shadow: false, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', look: [.4, -.8], mouth: 'smile' } }));
} });

// 14 masukkan ke sheet Rekap Pesanan, dan buatkan ringkasan -> Nalo muncul
SHOTS.push({ start: 37.02, end: 41.64, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.03, .03);
  officeBG(ctx, cam, t, { winX: 880, winY: 300 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 220, 1460, 1.2, '#7aa37a'); drawChair(ctx, 560, 1460, 1.2, '#56708a');
  const enter = lt > 3.3;
  drawStick(ctx, C(LARAS, { x: 220, y: 1590, s: 600, arms: { L: [.3, -.1], R: enter ? [1.3, -.9] : [1.1, -1.1] }, face: { eyes: 'happy', look: [.7, -.2], mouth: 'smile' } }));
  drawStick(ctx, C(RAKA, { x: 560, y: 1590, s: 600, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', look: [.6, -.3], mouth: 'flat' } }));
  const n = Math.floor(kf(lt, [[0, 50], [3.0, PROMPT.length, x => x]]));
  drawDesk(ctx, 560, 1420, .85, t, { monX: 400, messy: 4, screen: c => { c.fillStyle = '#f7f9fc'; c.fillRect(-184, -114, 368, 228); c.save(); c.scale(.42, .42); wrapText(c, PROMPT.slice(0, n), -400, -200, 800, 48, 64, INK); c.restore(); } });
  const k = pop(lt, 3.6, .5);
  if (k > 0) { burst(ctx, 900, 820, 170 * k, 12, AI.lime, 4, .7); drawNalo(ctx, 900, lerp(1050, 820, k), .75 * k, t, { wave: true, eyes: 'happy' }); }
} });

// 15 Beberapa saat kemudian, baris pesanan terisi sendiri
SHOTS.push({ start: 41.64, end: 45.46, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .03, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = AI.bg; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  text(ctx, 'Rekap Pesanan', 540, 300, 64, AI.mint, null, 0);
  const n = kf(lt, [[1.4, 0], [3.4, 6, x => x]]);
  drawSheet(ctx, 540, 380, 920, 6, n, t);
  const row = Math.min(5, Math.floor(n));
  drawNalo(ctx, lerp(880, 900, Math.sin(t)), 520 + 84 + row * 74 + 30, .42, t, { point: true, rot: -.1 });
  drawStick(ctx, C(RAKA, { x: 300, y: 1900, s: 560, shadow: false, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: lt > 2.2 ? 'wide' : 'normal', look: [.4, -.9], mouth: lt > 2.2 ? 'o' : 'flat', browUp: lt > 2.2 ? 1 : 0 } }));
} });

// 16 Ringkasannya juga siap, tinggal dicek sebelum dikirim
SHOTS.push({ start: 45.46, end: 48.7, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .03, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#e6f7c9'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  const k = pop(lt, .1, .4);
  ctx.save(); ctx.translate(540, 700); ctx.scale(k, k);
  rrect(ctx, -400, -360, 800, 620, 30); fillStroke(ctx, '#fff', 9);
  text(ctx, 'Ringkasan untuk Pak Hendra', 0, -290, 42, INK, null, 0); line(ctx, -340, -240, 340, -240, 4, '#cfd8e0');
  ['6 pesanan baru', 'Total 513 pcs', '2 perlu dikonfirmasi'].forEach((s, i) => { const a = clamp((lt - .5 - i * .3) * 4); ctx.globalAlpha = a; circle(ctx, -320, -160 + i * 100, 14); ctx.fillStyle = AI.sheet; ctx.fill(); text(ctx, s, -290, -158 + i * 100, 44, INK, null, 0, 'Poppins', 700, 'left'); ctx.globalAlpha = 1; });
  rrect(ctx, 80, 150, 280, 84, 24); fillStroke(ctx, lt > 2.6 ? AI.lime : '#dfe6ee', 6); text(ctx, 'Kirim', 220, 194, 44, lt > 2.6 ? INK : '#7d8796', null, 0);
  ctx.restore();
  drawCheckRow(ctx, 150, 1130, 780, 'Cek dulu sebelum kirim', clamp((lt - 1.6) / .5));
  drawStick(ctx, C(LARAS, { x: 230, y: 1960, s: 560, shadow: false, arms: { L: [.3, -.1], R: lt > 1.4 ? [2.3, -.3] : [.3, -.1] }, face: { eyes: 'normal', look: [.5, -.9], mouth: 'smile' } }));
} });

// 17 Raka melongo (KAGET)
SHOTS.push({ start: 48.7, end: 50.1, tr: 'whip', draw(ctx, lt, t) {
  const hit = clamp(lt / .12); const shk = shake(t * 5, 14 * clamp(1 - (lt - .2) * 1.2));
  const cam = { x: 540 + shk[0], y: 960 + shk[1], z: 1.25 - .15 * easeOut(clamp(lt / .3)), r: 0 };
  applyCam(ctx, cam, .2); ctx.fillStyle = '#ffd23a'; ctx.fillRect(-800, -800, 2700, 3600);
  for (let i = 0; i < 18; i++) { ctx.save(); ctx.translate(540, 820); ctx.rotate(i * TAU / 18 + t * .3); ctx.beginPath(); ctx.moveTo(0, -120); ctx.lineTo(-40, -1600); ctx.lineTo(40, -1600); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill(); ctx.restore(); }
  applyCam(ctx, cam, 1);
  burst(ctx, 540, 800, 420 * backOut(hit), 14, '#fff', 6, .72);
  const back = easeOut(clamp(lt / .5));
  drawChair(ctx, 540 + back * 120, 1340, 1.5, '#56708a', back * .1);
  drawStick(ctx, C(RAKA, { x: 540 + back * 120, y: 1500, s: 900, lean: -.12 * back, hairUp: 1, arms: { L: [2.4, .6], R: [2.4, .6] }, face: { eyes: 'wide', eyeR: .06, look: [0, 0], mouth: 'o', browUp: 2 } }));
  // big jaw-drop mouth on top
  const ln = -.12 * back, hx = 540 + back * 120 + Math.sin(ln) * 688, hy = 1500 - Math.cos(ln) * 688;
  ellipse(ctx, hx + 0, hy + 108, 48, 72 * back + 20); fillStroke(ctx, '#5a1e24', 9);
  ellipse(ctx, hx, hy + 140 * back + 20, 26, 14); ctx.fillStyle = '#e8707a'; ctx.fill();
  text(ctx, '!!', 860, 420, 170, '#e0392f', INK, 14);
  drawMug(ctx, 220, 1480, 1.6, t, 1, -.6 * back);
} });

// 18 Kerjaan tiga jamnya beres sebelum kopinya dingin
SHOTS.push({ start: 50.1, end: 53.44, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .02, 2);
  applyCam(ctx, cam, .2);
  ctx.fillStyle = '#ffd9d3'; ctx.fillRect(-800, -800, 1340, 3600); ctx.fillStyle = '#e6f7c9'; ctx.fillRect(540, -800, 1400, 3600);
  applyCam(ctx, cam, 1);
  line(ctx, 540, 0, 540, 1920, 8);
  drawClock(ctx, 280, 640, 150, 3, 0, {}); text(ctx, '3 jam', 280, 900, 80, INK, '#fff', 10);
  const x1 = clamp((lt - .7) / .3); if (x1 > 0) { line(ctx, 130, 500, 130 + 300 * x1, 500 + 500 * x1, 22, '#e0392f'); line(ctx, 430, 500, 430 - 300 * x1, 500 + 500 * x1, 22, '#e0392f'); }
  const k = pop(lt, 1.4); if (k > 0) { ctx.save(); ctx.translate(800, 700); ctx.scale(k * 2.3, k * 2.3); drawMug(ctx, 0, 80, 1, t, 1); ctx.restore(); text(ctx, 'masih hangat', 800, 900, 56, INK, '#fff', 9); }
  drawStick(ctx, C(RAKA, { x: 540, y: 1720, s: 480, hairUp: .5, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'wide', look: [lt > 1.4 ? .8 : -.8, -.5], mouth: 'o', browUp: 1 } }));
} });

// 19 AI tidak menggantikan Raka
SHOTS.push({ start: 53.44, end: 55.9, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.03, .03);
  officeBG(ctx, cam, t, { winX: 860, winY: 300 });
  applyCam(ctx, cam, 1);
  drawChair(ctx, 400, 1490, 1.3, '#56708a');
  const ok = lt > 1.4;
  drawStick(ctx, C(RAKA, { x: 400, y: 1620, s: 700, arms: { L: [.3, -.1], R: ok ? [2.1, -1.2] : [.9, -1.4] }, face: { eyes: ok ? 'happy' : 'normal', look: [.7, -.2], mouth: ok ? 'grin' : 'smile' } }));
  drawDesk(ctx, 560, 1420, .9, t, { monX: 300, screen: sheetScreen(6) });
  drawNalo(ctx, 850, 900, .45, t, { eyes: 'happy', point: true });
  const k = pop(lt, .3); if (k > 0) { ctx.save(); ctx.translate(400, 420); ctx.scale(k, k); drawSign(ctx, 0, 0, 600, 110, 'Raka yang memutuskan', AI.lime, 44); ctx.restore(); }
} });

// 20 Ia cuma butuh satu rekan yang mau mengajari (pulang bareng)
SHOTS.push({ start: 55.9, end: 58.84, tr: 'whip', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .02);
  officeBG(ctx, cam, t, { sunset: true, winX: 300, winY: 320 });
  applyCam(ctx, cam, 1);
  drawClock(ctx, 820, 360, 100, 17, 0, { label: '17.00' });
  const hi = lt > 1.6 && lt < 2.3;
  const dx = kf(lt, [[0, -60], [1.5, 0, easeOut]]);
  drawStick(ctx, C(LARAS, { x: 360 + dx, y: 1500, s: 620, legs: lt < 1.5 ? walk(t) : undefined, arms: { L: [.3, -.1], R: hi ? [2.6, 0] : [.3, -.1] }, face: { eyes: 'happy', mouth: 'grin', look: [.6, 0] } }));
  drawStick(ctx, C(RAKA, { x: 720 - dx, y: 1500, s: 620, legs: lt < 1.5 ? walk(t + .3) : undefined, arms: { L: hi ? [2.6, 0] : [.3, -.1], R: [.3, -.1] }, face: { eyes: 'happy', mouth: 'grin', look: [-.6, 0] } }));
  if (hi) { burst(ctx, 540, 640, 90, 10, AI.lime, 3); }
} });

// 21 Kerjaan apa di kantormu yang mau kamu serahkan ke AI?
SHOTS.push({ start: 58.84, end: 62.35, tr: 'cut', draw(ctx, lt, t) {
  const cam = camOf(t, lt, 1.0, .02, 2);
  applyCam(ctx, cam, .2); ctx.fillStyle = '#e6f7c9'; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  drawStick(ctx, C(LARAS, { x: 270, y: 1240, s: 520, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', mouth: 'smile', look: [0, 0] } }));
  drawStick(ctx, C(RAKA, { x: 810, y: 1240, s: 520, arms: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', mouth: 'smile', look: [0, 0] } }));
  drawNalo(ctx, 540, 980, .5, t, { eyes: 'happy' });
  const q = pop(lt, .4); if (q > 0) { ctx.save(); ctx.translate(540, 470); ctx.scale(q, q); circle(ctx, 0, 0, 110); fillStroke(ctx, '#ffd23a', 10); text(ctx, '?', 0, 10, 150, INK, null, 0); ctx.restore(); }
  const k = pop(lt, 1.6); if (k > 0) { ctx.save(); ctx.translate(540, 1560); ctx.scale(k, k); drawSign(ctx, 0, 0, 520, 110, 'Tulis di komentar', AI.lime, 50); ctx.restore(); }
} });

// 22 logo
SHOTS.push({ start: 62.35, end: 65.5, tr: 'cut', draw(ctx, lt, t) { endCard(ctx, lt); } });
