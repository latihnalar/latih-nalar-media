// ---------- props for nalar_ AI sketches (office, Nalo, app screens) ----------
const AI = { bg: '#0f2a22', bg2: '#143a2f', mint: '#eaf7e4', muted: '#8fb3a3', lime: '#b6f23e', coral: '#ff6b57', blue: '#4a7bd8', sheet: '#2f9e5b', mail: '#e0574a' };

// office wall + floor (day or night), optional wall sign
function officeBG(ctx, cam, t, o = {}) {
  applyCam(ctx, cam, .2);
  const g = ctx.createLinearGradient(0, -400, 0, 1500);
  g.addColorStop(0, o.night ? '#5b6f8f' : '#dff1ea'); g.addColorStop(1, o.night ? '#3f4f6e' : '#bfe3d4');
  ctx.fillStyle = g; ctx.fillRect(-800, -800, 2700, 2600);
  const wx = o.winX ?? 820, wy = o.winY ?? 330;
  if (o.win !== false) {
    rrect(ctx, wx - 170, wy - 160, 340, 320, 16); fillStroke(ctx, o.night ? '#16204a' : '#9fdcf7', 10);
    ctx.save(); rrect(ctx, wx - 170, wy - 160, 340, 320, 16); ctx.clip();
    if (o.night) { circle(ctx, wx + 70, wy - 70, 46); ctx.fillStyle = '#fff3b0'; ctx.fill(); circle(ctx, wx + 88, wy - 82, 40); ctx.fillStyle = '#16204a'; ctx.fill();
      for (let i = 0; i < 14; i++) { const R = rng(i + 9); circle(ctx, wx - 160 + R() * 320, wy - 150 + R() * 170, 3 + R() * 3); ctx.fillStyle = '#fff6c4'; ctx.fill(); } }
    else if (o.sunset) { const sg = ctx.createLinearGradient(0, wy - 160, 0, wy + 160); sg.addColorStop(0, '#ffb36b'); sg.addColorStop(1, '#ff7a6b'); ctx.fillStyle = sg; ctx.fillRect(wx - 170, wy - 160, 340, 320); circle(ctx, wx, wy + 60, 60); ctx.fillStyle = '#ffe27a'; ctx.fill(); }
    else drawCloud(ctx, wx - 40 + t * 6, wy - 30, 55, 2);
    for (let i = 0; i < 5; i++) { const bh = 80 + (i * 53) % 110; ctx.fillStyle = o.night ? '#0e1636' : (o.sunset ? '#a4506a' : '#7aa7c9'); ctx.fillRect(wx - 170 + i * 72, wy + 160 - bh, 62, bh); }
    ctx.restore();
    line(ctx, wx, wy - 160, wx, wy + 160, 9); line(ctx, wx - 170, wy, wx + 170, wy, 9);
  }
  if (o.sign) { rrect(ctx, (o.signX ?? 300) - 310, 200, 620, 120, 16); fillStroke(ctx, AI.bg, 8); text(ctx, o.sign, o.signX ?? 300, 262, 44, AI.mint, null, 0); }
  applyCam(ctx, cam, .6);
  const fy = o.floorY ?? 1180;
  ctx.fillStyle = o.night ? '#55607a' : '#9fb7ad'; ctx.fillRect(-800, fy, 2700, 1400);
  for (let i = 0; i < 9; i++) line(ctx, -800, fy + 60 + i * 90, 1900, fy + 60 + i * 90, 4, 'rgba(20,40,30,.18)');
  line(ctx, -800, fy, 1900, fy, 8);
  if (o.night) darkness(ctx, .12, '#0a1030');
}

// office chair (back + seat + base), drawn behind a person
function drawChair(ctx, x, y, s, col = '#3b4a5a', rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  rrect(ctx, -70, -260, 140, 190, 40); fillStroke(ctx, col, 7);
  line(ctx, 0, -70, 0, 40, 14); rrect(ctx, -90, -80, 180, 34, 16); fillStroke(ctx, col, 7);
  line(ctx, -80, 70, 80, 70, 12); for (const wx of [-80, 0, 80]) { circle(ctx, wx, 84, 14); fillStroke(ctx, '#222', 5); }
  line(ctx, 0, 40, 0, 70, 12);
  ctx.restore();
}

// desk with monitor; o.messy, o.mug, o.lamp, o.screen(cb in monitor space 360x220 centred)
function drawDesk(ctx, x, y, s, t, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // monitor
  if (o.monitor !== false) {
    ctx.save(); ctx.translate(o.monX || 0, 0);
    line(ctx, 0, -40, 0, -10, 18); rrect(ctx, -60, -16, 120, 18, 8); fillStroke(ctx, '#3a3f4a', 5);
    rrect(ctx, -200, -300, 400, 260, 18); fillStroke(ctx, '#2b2d3a', 8);
    rrect(ctx, -184, -284, 368, 228, 10); ctx.fillStyle = o.screenCol || '#eef3f7'; ctx.fill();
    ctx.save(); rrect(ctx, -184, -284, 368, 228, 10); ctx.clip(); ctx.translate(0, -170); if (o.screen) o.screen(ctx); ctx.restore();
    ctx.restore();
  }
  // papers
  if (o.messy) {
    const n = Math.floor(o.messy);
    for (let i = 0; i < n; i++) { const R = rng(i * 7 + 3); const px = -330 + R() * 120, py = -10 - i * 16; ctx.save(); ctx.translate(px, py); ctx.rotate((R() - .5) * .25); rrect(ctx, -70, -10, 140, 20, 3); fillStroke(ctx, i % 3 ? '#fffdf6' : '#f6eedc', 4); ctx.restore(); }
    for (let i = 0; i < Math.min(5, n / 2); i++) { const R = rng(i + 40); drawEnvelope(ctx, 230 + R() * 90, -20 - i * 30, .55, (R() - .5) * .5); }
  }
  if (o.plant) { rrect(ctx, 250, -90, 70, 80, 10); fillStroke(ctx, '#c9744a', 5); for (let i = 0; i < 5; i++) { ctx.save(); ctx.translate(285, -90); ctx.rotate(-.8 + i * .4); ellipse(ctx, 0, -50, 16, 46); fillStroke(ctx, '#3fa35b', 4); ctx.restore(); } }
  if (o.mug) drawMug(ctx, o.mugX ?? 270, -10, 1, t, o.steam ?? 1, o.mugTilt || 0);
  // desk top + front
  rrect(ctx, -420, -10, 840, 40, 10); fillStroke(ctx, '#c98d5a', 7);
  rrect(ctx, -380, 30, 760, 300, 8); fillStroke(ctx, '#b07848', 7);
  line(ctx, -380, 120, 380, 120, 4, 'rgba(60,30,10,.3)');
  ctx.restore();
}
function drawMug(ctx, x, y, s, t, steam = 1, tilt = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s);
  ctx.beginPath(); ctx.arc(34, -42, 20, -1.3, 1.3); ctx.lineWidth = 9; ctx.strokeStyle = INK; ctx.stroke();
  rrect(ctx, -32, -80, 64, 80, 10); fillStroke(ctx, '#fffdf6', 6); rrect(ctx, -32, -80, 64, 16, 6); ctx.fillStyle = '#7a4a2a'; ctx.fill();
  if (steam > 0) { ctx.globalAlpha = steam * .8; for (let i = 0; i < 3; i++) { ctx.beginPath(); const sx = -16 + i * 16; ctx.moveTo(sx, -92); for (let k = 1; k < 8; k++) ctx.lineTo(sx + Math.sin(t * 4 + k * .9 + i) * 7, -92 - k * 10); ctx.lineWidth = 5; ctx.strokeStyle = '#ffffff'; ctx.stroke(); } }
  ctx.restore();
}
function drawEnvelope(ctx, x, y, s, rot = 0, col = '#fffdf6') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  rrect(ctx, -70, -46, 140, 92, 8); fillStroke(ctx, col, 7);
  path(ctx, [[-66, -42], [0, 10], [66, -42]], false); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
  ctx.restore();
}
function drawClock(ctx, x, y, r, hh, mm, o = {}) {
  circle(ctx, x, y, r); fillStroke(ctx, o.face || '#fffdf6', r * .08);
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(ctx, x + Math.sin(a) * r * .78, y - Math.cos(a) * r * .78, x + Math.sin(a) * r * .88, y - Math.cos(a) * r * .88, r * .05); }
  const am = mm / 60 * TAU, ah = ((hh % 12) + mm / 60) / 12 * TAU;
  line(ctx, x, y, x + Math.sin(ah) * r * .5, y - Math.cos(ah) * r * .5, r * .09, o.hand || INK);
  line(ctx, x, y, x + Math.sin(am) * r * .75, y - Math.cos(am) * r * .75, r * .06, o.hand || INK);
  circle(ctx, x, y, r * .07); ctx.fillStyle = INK; ctx.fill();
  if (o.label) text(ctx, o.label, x, y + r + 50, 46, o.labelCol || INK, '#fff', 8);
}
// speech bubble with tail toward (tx,ty)
function drawBubble(ctx, x, y, w, h, str, tx, ty, o = {}) {
  ctx.save();
  ctx.beginPath(); ctx.moveTo(x - 30, y + h / 2 - 4); ctx.lineTo(tx, ty); ctx.lineTo(x + 30, y + h / 2 - 4); ctx.closePath(); fillStroke(ctx, o.fill || '#fff', 7);
  rrect(ctx, x - w / 2, y - h / 2, w, h, h / 2.4); fillStroke(ctx, o.fill || '#fff', 7);
  ctx.beginPath(); ctx.moveTo(x - 26, y + h / 2 - 8); ctx.lineTo(x + 26, y + h / 2 - 8); ctx.lineWidth = 10; ctx.strokeStyle = o.fill || '#fff'; ctx.stroke();
  text(ctx, str, x, y + 3, o.size || 52, o.col || INK, null, 0);
  ctx.restore();
}
// steam puffs from angry head
function angerMark(ctx, x, y, r) {
  ctx.save(); ctx.translate(x, y); ctx.lineWidth = r * .22; ctx.strokeStyle = '#e0392f'; ctx.lineCap = 'round';
  for (let i = 0; i < 4; i++) { ctx.rotate(Math.PI / 2); ctx.beginPath(); ctx.moveTo(r * .25, r * .25); ctx.quadraticCurveTo(r * .3, r * .9, r * .9, r * .9 - 0); ctx.stroke(); }
  ctx.restore();
}

// Nalo: maskot asisten AI (robot kepala layar, antena lime)
function drawNalo(ctx, x, y, s, t, o = {}) {
  ctx.save(); ctx.translate(x, y + Math.sin(t * 3) * 10 * s); ctx.rotate(o.rot || 0); ctx.scale(s, s);
  if (o.alpha != null) ctx.globalAlpha = o.alpha;
  // glow
  const g = ctx.createRadialGradient(0, 0, 20, 0, 0, 230); g.addColorStop(0, 'rgba(182,242,62,.35)'); g.addColorStop(1, 'rgba(182,242,62,0)'); ctx.fillStyle = g; ctx.fillRect(-240, -240, 480, 480);
  // body + arms
  const wave = o.wave ? Math.sin(t * 10) * .5 : 0;
  line(ctx, -78, 70, -140, 40 - (o.wave ? 60 : 0) + wave * 40, 14); circle(ctx, -140, 40 - (o.wave ? 60 : 0) + wave * 40, 16); ctx.fillStyle = AI.lime; ctx.fill(); ctx.lineWidth = 6; ctx.stroke();
  line(ctx, 78, 70, 140, 50 + (o.point ? -40 : 0), 14); circle(ctx, 140, 50 + (o.point ? -40 : 0), 16); ctx.fillStyle = AI.lime; ctx.fill(); ctx.lineWidth = 6; ctx.stroke();
  rrect(ctx, -75, 50, 150, 110, 40); fillStroke(ctx, '#e8eef0', 8);
  circle(ctx, 0, 105, 18); fillStroke(ctx, AI.lime, 6);
  // antenna
  line(ctx, 0, -110, 0, -160, 9); circle(ctx, 0, -172, 18); fillStroke(ctx, (Math.sin(t * 6) > 0) ? AI.lime : '#d9ff8a', 7);
  // head
  rrect(ctx, -120, -120, 240, 180, 46); fillStroke(ctx, '#e8eef0', 9);
  rrect(ctx, -96, -98, 192, 136, 30); ctx.fillStyle = AI.bg; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
  const ex = o.eyes || 'normal';
  const blink = (t % 3.1) < .12 ? .15 : 1;
  ctx.fillStyle = AI.lime;
  if (ex === 'happy') { for (const sx of [-40, 40]) { ctx.beginPath(); ctx.arc(sx, -26, 18, Math.PI * 1.05, Math.PI * 1.95); ctx.lineWidth = 10; ctx.strokeStyle = AI.lime; ctx.stroke(); } }
  else for (const sx of [-40, 40]) { rrect(ctx, sx - 14, -48 + 24 * (1 - blink), 28, 48 * blink, 12); ctx.fill(); }
  ctx.beginPath(); ctx.arc(0, -6, 26, .3, Math.PI - .3); ctx.lineWidth = 9; ctx.strokeStyle = AI.lime; ctx.lineCap = 'round'; ctx.stroke();
  ctx.restore();
}

// generic AI app screen (dibuat ulang, tanpa logo merek): title, toggle Chat/Tasks, chips, prompt box
function drawAppScreen(ctx, x, y, w, h, o = {}) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, -w / 2, -h / 2, w, h, 30); fillStroke(ctx, '#f7f9fc', 10);
  rrect(ctx, -w / 2, -h / 2, w, 96, [30, 30, 0, 0]); ctx.fillStyle = '#e6ecf3'; ctx.fill();
  for (let i = 0; i < 3; i++) { circle(ctx, -w / 2 + 44 + i * 36, -h / 2 + 48, 11); ctx.fillStyle = ['#ff6b57', '#f2b52a', '#3fa35b'][i]; ctx.fill(); }
  text(ctx, o.title || 'Gemini', 0, -h / 2 + 50, 44, '#3b4a5a', null, 0);
  ctx.save(); rrect(ctx, -w / 2, -h / 2 + 96, w, h - 96, [0, 0, 30, 30]); ctx.clip();
  if (o.body) o.body(ctx, w, h);
  ctx.restore();
  ctx.restore();
}
// toggle Chat | Tasks, p 0..1 = knob moving to Tasks
function drawToggle(ctx, x, y, p) {
  rrect(ctx, x - 230, y - 56, 460, 112, 56); fillStroke(ctx, '#dfe6ee', 7);
  const kx = lerp(x - 115, x + 115, p);
  rrect(ctx, kx - 110, y - 46, 220, 92, 46); fillStroke(ctx, p > .5 ? AI.lime : '#ffffff', 6);
  text(ctx, 'Chat', x - 115, y + 3, 46, p > .5 ? '#7d8796' : INK, null, 0);
  text(ctx, 'Tasks', x + 115, y + 3, 46, p > .5 ? INK : '#7d8796', null, 0);
}
// connected app chip (ikon generik, bukan logo merek)
function drawChip(ctx, x, y, label, kind, on) {
  rrect(ctx, x - 290, y - 58, 580, 116, 28); fillStroke(ctx, on ? '#eaffcf' : '#fff', 7);
  x -= 50;
  if (kind === 'mail') { drawEnvelope(ctx, x - 160, y, .5, 0, '#fff'); }
  else { rrect(ctx, x - 195, y - 36, 70, 72, 10); fillStroke(ctx, AI.sheet, 6); for (let i = 1; i < 3; i++) { line(ctx, x - 195, y - 36 + i * 24, x - 125, y - 36 + i * 24, 4, '#fff'); line(ctx, x - 195 + i * 23, y - 36, x - 195 + i * 23, y + 36, 4, '#fff'); } }
  text(ctx, label, x - 100, y + 2, 40, INK, null, 0, 'Poppins', 700, 'left');
  if (on > 0) { ctx.save(); ctx.translate(x + 270, y); ctx.scale(on, on); circle(ctx, 0, 0, 30); fillStroke(ctx, AI.lime, 6); path(ctx, [[-13, 0], [-3, 11], [15, -11]], false); ctx.lineWidth = 8; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore(); }
}
// wrap text into lines of maxW, draw left aligned
function wrapText(ctx, str, x, y, maxW, size, lh, col = INK) {
  ctx.font = `700 ${size}px Poppins`; const words = str.split(' '); let lineS = '', yy = y; const lines = [];
  for (const w of words) { const test = lineS ? lineS + ' ' + w : w; if (ctx.measureText(test).width > maxW && lineS) { lines.push(lineS); lineS = w; } else lineS = test; }
  if (lineS) lines.push(lineS);
  lines.forEach((l, i) => text(ctx, l, x, y + i * lh, size, col, null, 0, 'Poppins', 700, 'left'));
  return lines.length;
}
// spreadsheet with rows filled up to n (float)
function drawSheet(ctx, x, y, w, rows, n, t) {
  ctx.save(); ctx.translate(x, y);
  const cols = [0.12, .38, .26, .24], rh = 74, hh = 84;
  rrect(ctx, -w / 2, 0, w, hh + rows * rh, 18); fillStroke(ctx, '#fff', 8);
  rrect(ctx, -w / 2, 0, w, hh, [18, 18, 0, 0]); ctx.fillStyle = AI.sheet; ctx.fill();
  const heads = ['No', 'Pemesan', 'Item', 'Jumlah']; let cx = -w / 2;
  cols.forEach((c, i) => { text(ctx, heads[i], cx + c * w / 2, hh / 2 + 2, 34, '#fff', null, 0); cx += c * w; });
  const data = [['SMK Bina', 'Seragam', '120'], ['Klinik Sehat', 'Scrub', '40'], ['CV Maju', 'Polo', '75'], ['RT 05', 'Kaos', '200'], ['Kafe Kopi', 'Apron', '18'], ['TK Ceria', 'Batik', '60']];
  for (let r = 0; r < rows; r++) {
    const ry = hh + r * rh; line(ctx, -w / 2, ry, w / 2, ry, 3, '#cfd8e0');
    const k = clamp(n - r); if (k <= 0) continue;
    ctx.globalAlpha = k; cx = -w / 2;
    const vals = [String(r + 1), ...data[r % data.length]];
    cols.forEach((c, i) => { text(ctx, vals[i], cx + c * w / 2, ry + rh / 2 + 2, 32, INK, null, 0); cx += c * w; });
    if (k < 1) { ctx.globalAlpha = (1 - k) * .6; ctx.fillStyle = AI.lime; ctx.fillRect(-w / 2, ry, w, rh); }
    ctx.globalAlpha = 1;
  }
  cx = -w / 2; cols.slice(0, 3).forEach(c => { cx += c * w; line(ctx, cx, 0, cx, hh + rows * rh, 3, '#cfd8e0'); });
  ctx.restore();
}
// nalar_ wordmark end card
function endCard(ctx, lt) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = AI.bg; ctx.fillRect(0, 0, W, H);
  const k = backOut(clamp(lt / .5)), bar = easeOut(clamp((lt - .35) / .4));
  ctx.save(); ctx.translate(540, 900); ctx.scale(.7 + .3 * k, .7 + .3 * k); ctx.globalAlpha = clamp(lt / .3);
  ctx.font = '800 200px Poppins'; const tw = ctx.measureText('nalar').width;
  text(ctx, 'nalar', -70, 0, 200, AI.mint, null, 0);
  ctx.fillStyle = AI.lime; ctx.fillRect(-70 + tw / 2 + 18, 50, 150 * bar, 34);
  ctx.restore();
  const a = clamp((lt - .7) / .4);
  ctx.globalAlpha = a; text(ctx, 'Latih Nalar', 540, 1100, 64, AI.mint, null, 0); text(ctx, '@latih_nalar', 540, 1190, 48, AI.muted, null, 0); ctx.globalAlpha = 1;
}
