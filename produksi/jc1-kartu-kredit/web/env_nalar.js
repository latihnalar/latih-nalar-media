// ---------- props & sets for nalar_ economics reels (drawn in code) ----------
const NAL = { lime: '#b6f23e', green: '#0f3d2e', coral: '#ff6b57', cream: '#f6eedc', paper: '#fffdf6', money: '#58b368' };

// warm room: wall, window, floor, small poster
function roomBG(ctx, cam, t, o = {}) {
  applyCam(ctx, cam, .2);
  const g = ctx.createLinearGradient(0, -400, 0, 1500); g.addColorStop(0, o.wallTop || '#ffd9a0'); g.addColorStop(1, o.wallBot || '#f4b97a');
  ctx.fillStyle = g; ctx.fillRect(-800, -800, 2700, 2600);
  // window
  const wx = o.winX ?? 720, wy = o.winY ?? 300;
  rrect(ctx, wx - 190, wy - 170, 380, 340, 18); fillStroke(ctx, o.night ? '#1d2a5a' : '#8fd3f5', 10);
  ctx.save(); rrect(ctx, wx - 190, wy - 170, 380, 340, 18); ctx.clip();
  if (o.night) { for (let i = 0; i < 18; i++) { const R = rng(i + 4); circle(ctx, wx - 180 + R() * 360, wy - 160 + R() * 180, 3 + R() * 3); ctx.fillStyle = '#fff6c4'; ctx.fill(); } }
  else { drawCloud(ctx, wx - 60 + t * 6, wy - 40, 60, 2); }
  for (let i = 0; i < 5; i++) { const bh = 90 + (i * 53) % 120; ctx.fillStyle = o.night ? '#121a3e' : '#7aa7c9'; ctx.fillRect(wx - 190 + i * 80, wy + 170 - bh, 70, bh); }
  ctx.restore();
  line(ctx, wx, wy - 170, wx, wy + 170, 10); line(ctx, wx - 190, wy, wx + 190, wy, 10);
  applyCam(ctx, cam, .6);
  // floor
  const fy = o.floorY ?? 1150;
  ctx.fillStyle = '#c98d5a'; ctx.fillRect(-800, fy, 2700, 1400);
  for (let i = 0; i < 9; i++) line(ctx, -800, fy + 60 + i * 90, 1900, fy + 60 + i * 90, 4, 'rgba(90,40,20,.25)');
  line(ctx, -800, fy, 1900, fy, 10);
  ctx.fillStyle = '#e9a86a'; ctx.fillRect(-800, fy - 40, 2700, 40); line(ctx, -800, fy - 40, 1900, fy - 40, 6);
}

// bright city street with sky
function cityBG(ctx, cam, t, o = {}) {
  applyCam(ctx, cam, .08); drawSky(ctx, '#4aaeea', '#d9f1fb', -300, 1100);
  applyCam(ctx, cam, .12); drawCloud(ctx, 200 + t * 8, 300, 100, 3); drawCloud(ctx, 880 + t * 5, 180, 80, 7);
  applyCam(ctx, cam, .3);
  const R = rng(9);
  for (let i = 0; i < 9; i++) { const x = -300 + i * 210, h = 300 + R() * 380; rrect(ctx, x, 1060 - h, 180, h + 40, 6); fillStroke(ctx, ['#9ec5e6', '#b7d4ea', '#8bb6db'][i % 3], 5);
    for (let r = 0; r < Math.floor(h / 70); r++) for (let c = 0; c < 3; c++) { rrect(ctx, x + 22 + c * 52, 1060 - h + 26 + r * 70, 32, 40, 4); ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fill(); } }
  applyCam(ctx, cam, 1);
  ctx.fillStyle = '#7cc46a'; ctx.fillRect(-800, 1080, 2700, 1200); line(ctx, -800, 1080, 1900, 1080, 8);
  ctx.fillStyle = '#9aa0a8'; ctx.fillRect(-800, 1500, 2700, 900);
}

// receipt strip unrolling downward
function drawReceipt(ctx, x, y, w, len, lines, total) {
  ctx.save();
  path(ctx, [[x - w / 2, y], [x + w / 2, y], [x + w / 2, y + len], ...Array.from({ length: 9 }, (_, i) => [x + w / 2 - (i + 1) * w / 9, y + len + (i % 2 ? 0 : 18)])]);
  fillStroke(ctx, NAL.paper, 6);
  ctx.save(); rrect(ctx, x - w / 2, y, w, len, 0); ctx.clip();
  for (let i = 0; i < lines; i++) { const ly = y + 40 + i * 46; if (ly > y + len - 120) break; line(ctx, x - w / 2 + 26, ly, x + w / 2 - 70 - (i * 37) % 60, ly, 8, '#c9c2b2'); line(ctx, x + w / 2 - 54, ly, x + w / 2 - 24, ly, 8, '#c9c2b2'); }
  if (total && len > 220) { line(ctx, x - w / 2 + 20, y + len - 110, x + w / 2 - 20, y + len - 110, 4, INK); text(ctx, total, x, y + len - 60, 50, '#d63b2f', null, 0); }
  ctx.restore(); ctx.restore();
}

// smartphone with a screen callback
function drawPhone(ctx, x, y, s, rot, screen) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot || 0); ctx.scale(s, s);
  rrect(ctx, -170, -320, 340, 640, 48); fillStroke(ctx, '#2b2d3a', 10);
  rrect(ctx, -148, -290, 296, 580, 28); ctx.fillStyle = '#f7f9fc'; ctx.fill();
  ctx.save(); rrect(ctx, -148, -290, 296, 580, 28); ctx.clip(); if (screen) screen(ctx); ctx.restore();
  rrect(ctx, -40, -308, 80, 12, 6); ctx.fillStyle = '#111'; ctx.fill();
  ctx.restore();
}

// generic credit card (no brand)
function drawCard(ctx, x, y, s, rot = 0, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  rrect(ctx, -170, -108, 340, 216, 22);
  const g = ctx.createLinearGradient(-170, -108, 170, 108); g.addColorStop(0, o.c1 || '#7a4bc4'); g.addColorStop(1, o.c2 || '#3a2a8f');
  ctx.fillStyle = g; ctx.fill(); fillStroke(ctx, null, 8);
  rrect(ctx, -130, -50, 62, 46, 8); fillStroke(ctx, '#e8c04a', 4);
  for (let i = 0; i < 4; i++) { rrect(ctx, -130 + i * 72, 34, 58, 16, 6); ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.fill(); }
  text(ctx, o.label || 'KARTU KREDIT', 30, -66, 26, 'rgba(255,255,255,.9)', null, 0);
  if (o.crack) { ctx.save(); ctx.globalAlpha = o.crack; path(ctx, [[-20, -108], [10, -40], [-30, 0], [20, 60], [0, 108]], false); ctx.lineWidth = 9; ctx.strokeStyle = INK; ctx.stroke(); ctx.restore(); }
  ctx.restore();
}

// desk calendar page
function drawCalendar(ctx, x, y, s, month, day, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -170, -190, 340, 380, 26); fillStroke(ctx, NAL.paper, 9);
  ctx.save(); rrect(ctx, -170, -190, 340, 380, 26); ctx.clip(); ctx.fillStyle = o.head || '#e0392f'; ctx.fillRect(-170, -190, 340, 110); ctx.restore();
  line(ctx, -170, -80, 170, -80, 8);
  for (const rx of [-90, 90]) { rrect(ctx, rx - 14, -222, 28, 60, 12); fillStroke(ctx, '#9aa0a8', 6); }
  text(ctx, month, 0, -134, 64, '#fff', null, 0);
  text(ctx, day, 0, 54, day.length > 2 ? 110 : 170, INK, null, 0);
  if (o.ring) { ctx.save(); ctx.beginPath(); ctx.ellipse(0, 50, 150, 112, -.08, -1.2, -1.2 + TAU * o.ring); ctx.lineWidth = 14; ctx.strokeStyle = '#e0392f'; ctx.lineCap = 'round'; ctx.stroke(); ctx.restore(); }
  ctx.restore();
}

// classical bank building
function drawBank(ctx, x, y, s, label) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  path(ctx, [[-330, -420], [0, -600], [330, -420]]); fillStroke(ctx, '#f1ead8', 10);
  rrect(ctx, -330, -430, 660, 50, 6); fillStroke(ctx, '#e3d8bf', 8);
  for (let i = 0; i < 5; i++) { rrect(ctx, -280 + i * 130, -380, 60, 330, 8); fillStroke(ctx, '#fbf6e9', 8); line(ctx, -268 + i * 130, -370, -268 + i * 130, -60, 4, 'rgba(0,0,0,.12)'); }
  rrect(ctx, -360, -50, 720, 50, 6); fillStroke(ctx, '#e3d8bf', 8);
  if (label) text(ctx, label, 0, -480, 38, INK, null, 0);
  ctx.restore();
}

// percent badge that drops in
function drawBadge(ctx, x, y, r, txt, fill, sub) {
  burst(ctx, x, y, r, 14, fill || NAL.lime, 7, .82);
  text(ctx, txt, x, y + (sub ? -14 : 4), r * .62, INK, null, 0);
  if (sub) text(ctx, sub, x, y + r * .42, r * .16, INK, null, 0);
}

// balance scale
function drawScale(ctx, x, y, s, tilt, L, Rr) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -22, -360, 44, 360, 10); fillStroke(ctx, '#c98d5a', 8);
  rrect(ctx, -140, -10, 280, 40, 12); fillStroke(ctx, '#a76a3a', 8);
  ctx.save(); ctx.translate(0, -360); ctx.rotate(tilt);
  rrect(ctx, -360, -14, 720, 28, 12); fillStroke(ctx, '#e8c04a', 8);
  for (const [sx, lab] of [[-330, L], [330, Rr]]) {
    ctx.save(); ctx.translate(sx, 0); ctx.rotate(-tilt);
    line(ctx, 0, 0, -90, 210, 5); line(ctx, 0, 0, 90, 210, 5);
    ctx.beginPath(); ctx.moveTo(-130, 210); ctx.quadraticCurveTo(0, 290, 130, 210); ctx.closePath(); fillStroke(ctx, '#e8c04a', 8);
    if (lab) lab(ctx);
    ctx.restore();
  }
  ctx.restore();
  circle(ctx, 0, -360, 26); fillStroke(ctx, '#e8c04a', 8);
  ctx.restore();
}

// meeting table front
function drawTable(ctx, x, y, w) {
  rrect(ctx, x - w / 2, y, w, 70, 14); fillStroke(ctx, '#8a5a2c', 8);
  rrect(ctx, x - w / 2 + 40, y + 70, w - 80, 260, 6); fillStroke(ctx, '#a76a3a', 8);
}
function drawGavel(ctx, x, y, s, ang) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -70, 10, 140, 26, 8); fillStroke(ctx, '#6b3e26', 6);
  ctx.rotate(ang); rrect(ctx, -8, -170, 16, 150, 6); fillStroke(ctx, '#c98d5a', 6);
  rrect(ctx, -60, -200, 120, 52, 14); fillStroke(ctx, '#8a4f24', 6);
  ctx.restore();
}

// rolling snowball with label
function drawSnowball(ctx, x, y, r, rot, label, labelSize) {
  ctx.save(); ctx.translate(x, y);
  circle(ctx, 0, 0, r); fillStroke(ctx, '#ffffff', Math.max(6, r * .05));
  ctx.save(); circle(ctx, 0, 0, r); ctx.clip(); ctx.rotate(rot);
  for (let i = 0; i < 7; i++) { const R = rng(i + 2); circle(ctx, (R() - .5) * r * 1.5, (R() - .5) * r * 1.5, r * (.12 + R() * .15)); ctx.fillStyle = '#d6e8f7'; ctx.fill(); }
  ctx.restore();
  ctx.beginPath(); ctx.arc(0, 0, r, .3, 1.6); ctx.lineWidth = r * .16; ctx.strokeStyle = 'rgba(120,160,200,.35)'; ctx.stroke();
  if (label) text(ctx, label, 0, 0, labelSize || r * .32, '#d63b2f', '#fff', r * .06);
  ctx.restore();
}

// checklist row
function drawCheckRow(ctx, x, y, w, label, p) {
  rrect(ctx, x, y - 52, w, 104, 26); fillStroke(ctx, NAL.paper, 7);
  rrect(ctx, x + 22, y - 32, 64, 64, 14); fillStroke(ctx, p > 0 ? NAL.lime : '#fff', 7);
  if (p > 0) { ctx.save(); ctx.beginPath(); const k = clamp(p); ctx.moveTo(x + 36, y); ctx.lineTo(x + 36 + 14 * Math.min(1, k * 2), y + 16 * Math.min(1, k * 2)); if (k > .5) ctx.lineTo(x + 50 + 26 * (k - .5) * 2, y + 16 - 40 * (k - .5) * 2); ctx.lineWidth = 12; ctx.strokeStyle = INK; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore(); }
  text(ctx, label, x + 108, y + 2, 46, INK, null, 0, 'Poppins', 700, 'left');
}

// rounded sign held up
function drawSign(ctx, x, y, w, h, label, fill, size) {
  rrect(ctx, x - w / 2, y - h / 2, w, h, 22); fillStroke(ctx, fill || NAL.paper, 8);
  text(ctx, label, x, y + 4, size || h * .42, INK, null, 0);
}
