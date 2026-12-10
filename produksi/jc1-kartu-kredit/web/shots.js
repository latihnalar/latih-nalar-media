// JC1 · Minimum bayar kartu kredit 5% -> 10%? (nalar_, Lakon Sketsa v2)
const RAKA = { cols: ['#6fa8dc', '#6fa8dc'], hat: 'hair', hairCol: '#23232b', lanyard: '#d94f4f', belt: false };
const SUIT = { cols: ['#2a3f8f', '#2a3f8f'], hat: 'hair', hairCol: '#3a3a3a', hairStyle: 'flat', tie: '#d94f4f', belt: false };
const C = (base, extra) => Object.assign({}, base, extra);
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const pop = (lt, at, d = .35) => backOut(clamp((lt - at) / d));
const SHOTS = [];

// 1 hook: tagihan Rp10 juta, struk menjuntai
SHOTS.push({ start: 0, end: 2.62, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.02 + lt * .04, r: 0 };
  roomBG(ctx, cam, t, { night: true, winX: 790, winY: 360 });
  applyCam(ctx, cam, 1);
  const len = kf(lt, [[0, 120], [1.3, 900, easeOut]]);
  const shock = lt > 1.35;
  drawStick(ctx, C(RAKA, { x: 360, y: 2020, s: 1250, bob: Math.sin(t * 3) * .004,
    arms: { L: [1.5, -.9], R: [1.3, -.5] }, headTilt: shock ? -.05 : 0,
    face: { eyes: shock ? 'wide' : 'normal', look: [.6, .5], mouth: shock ? 'o' : 'flat', browUp: shock ? 1 : 0 } }));
  drawReceipt(ctx, 770, 760, 330, len, 14, 'Rp10.000.000');
  if (shock) { sweat(ctx, 520, 620, 46, clamp((lt - 1.4) * 4)); burst(ctx, 900, 560, 70 * pop(lt, 1.35), 10, '#ffd23a', 3); }
} });

// 2 minimum bayar sekarang Rp500 ribu (layar ponsel)
SHOTS.push({ start: 2.62, end: 5.55, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .03, r: 0 };
  applyCam(ctx, cam, .2); const g = ctx.createLinearGradient(0, -300, 0, 2200); g.addColorStop(0, '#bfe6f8'); g.addColorStop(1, '#8fd3f5'); ctx.fillStyle = g; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  drawPhone(ctx, 540, 820, 1.35, Math.sin(t) * .02, c => {
    c.fillStyle = '#eef3f9'; c.fillRect(-150, -290, 300, 580);
    text(c, 'Tagihan', 0, -200, 34, '#6b7280', null, 0); text(c, 'Rp10.000.000', 0, -150, 38, INK, null, 0);
    line(c, -110, -100, 110, -100, 3, '#cbd5e1');
    text(c, 'Minimum bayar', 0, -40, 34, '#6b7280', null, 0);
    const k = pop(lt, 1.55);
    if (k > 0) { c.save(); c.translate(0, 30); c.scale(k, k); rrect(c, -135, -46, 270, 92, 20); fillStroke(c, NAL.lime, 6); text(c, 'Rp500.000', 0, 2, 40, INK, null, 0); c.restore(); }
  });
  const relief = lt > 1.8;
  drawStick(ctx, C(RAKA, { x: 190, y: 1600, s: 560, arms: { L: [.3, -.1], R: relief ? [2.6, .2] : [.3, -.1] },
    face: { eyes: relief ? 'happy' : 'normal', look: [.7, -.3], mouth: relief ? 'grin' : 'flat' } }));
  if (relief) puff(ctx, 300, 1120, 40, t, '#ffffff', 5, clamp(1 - (lt - 1.8) * 1.2));
} });

// 3 Januari nanti bisa jadi Rp1 juta
SHOTS.push({ start: 5.55, end: 8.6, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.04 - lt * .01, r: 0 };
  roomBG(ctx, cam, t, { winX: 860, winY: 300 });
  applyCam(ctx, cam, 1);
  const flip = clamp((lt - .1) / .5);
  drawCalendar(ctx, 300, 560, 1.15, flip < .5 ? 'DES' : 'JAN', flip < .5 ? '2026' : '2027', { head: flip < .5 ? '#e0392f' : '#2f63c9' });
  const k1 = pop(lt, .9), k2 = pop(lt, 1.95, .3);
  if (k1 > 0 && k2 < .5) { ctx.save(); ctx.translate(760, 560); ctx.scale(k1, k1); drawSign(ctx, 0, 0, 380, 140, 'Rp500 rb', NAL.lime, 64); ctx.restore(); }
  if (k2 > 0) { ctx.save(); ctx.translate(760, 560); ctx.scale(k2 * 1.15, k2 * 1.15); burst(ctx, 0, 0, 220, 14, '#ff6b57', 4, .78); text(ctx, 'Rp1 juta', 0, 6, 66, '#fff', INK, 10); ctx.restore(); }
  const scared = lt > 2.0;
  drawStick(ctx, C(RAKA, { x: 700, y: 1560, s: 560, arms: scared ? { L: [2.8, .4], R: [2.8, .4] } : { L: [.3, -.1], R: [.3, -.1] },
    face: { eyes: scared ? 'wide' : 'normal', look: [-.4, -.6], mouth: scared ? 'o' : 'flat', browUp: scared ? 1 : 0 } }));
  if (scared) sweat(ctx, 800, 1010, 34, 1);
} });

// 4 Bank Indonesia memberi keringanan: 5%
SHOTS.push({ start: 8.6, end: 13.25, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0] + lt * 6, y: 960 + hh[1], z: 1 + lt * .02, r: 0 };
  cityBG(ctx, cam, t);
  applyCam(ctx, cam, 1);
  drawBank(ctx, 540, 1090, 1.05, 'BANK INDONESIA');
  const drop = kf(lt, [[2.2, -900], [2.6, 0, backOut]]);
  if (lt > 2.2) { drawBadge(ctx, 540, 380 + drop, 190, '5%', NAL.lime, 'minimum bayar'); }
  const happy = lt > 2.6;
  drawStick(ctx, C(RAKA, { x: 220, y: 1500, s: 560, arms: happy ? { L: [.3, -.1], R: [2.3, -.6] } : { L: [.3, -.1], R: [.3, -.1] },
    face: { eyes: happy ? 'happy' : 'normal', look: [.6, -.6], mouth: happy ? 'grin' : 'smile' } }));
  if (lt > 2.6) sparkle(ctx, 760, 300, 50 * clamp((lt - 2.6) * 3), 1);
} });

// 5 padahal normalnya 10% (timbangan)
SHOTS.push({ start: 13.25, end: 16.45, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.02 + lt * .02, r: 0 };
  applyCam(ctx, cam, .2); ctx.fillStyle = '#ffe7b0'; ctx.fillRect(-800, -800, 2700, 3600);
  for (let i = 0; i < 12; i++) { ctx.save(); ctx.translate(540, 700); ctx.rotate(i * TAU / 12 + t * .05); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-90, -1600); ctx.lineTo(90, -1600); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fill(); ctx.restore(); }
  applyCam(ctx, cam, 1);
  const tilt = kf(lt, [[0, 0], [1.6, -.18, backOut]]);
  drawScale(ctx, 540, 1180, 1.2, tilt,
    c => { text(c, '5%', 0, 150, 96, '#3fa35b', INK, 8); text(c, 'keringanan', 0, 236, 38, INK, null, 0); },
    c => { const k = pop(lt, 1.6); if (k > 0) { c.save(); c.translate(0, 140); c.scale(k, k); text(c, '10%', 0, 0, 120, '#e0392f', INK, 9); c.restore(); text(c, 'normal', 0, 236, 38, INK, null, 0); } });
} });

// 6 berakhir 31 Desember
SHOTS.push({ start: 16.45, end: 19.55, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .05, r: 0 };
  roomBG(ctx, cam, t, { winX: 860, winY: 280, night: true });
  applyCam(ctx, cam, 1);
  drawCalendar(ctx, 540, 640, 1.6, 'DES', '31', { ring: clamp((lt - 1.4) / .6) });
  // hourglass
  ctx.save(); ctx.translate(900, 1050); const sand = clamp(lt / 3);
  path(ctx, [[-60, -120], [60, -120], [8, 0], [60, 120], [-60, 120], [-8, 0]]); fillStroke(ctx, 'rgba(255,255,255,.6)', 7);
  path(ctx, [[-50 * (1 - sand), -110 + 100 * sand], [50 * (1 - sand), -110 + 100 * sand], [0, -6]]); ctx.fillStyle = '#e8c04a'; ctx.fill();
  path(ctx, [[-50 * sand, 112 - 90 * sand], [50 * sand, 112 - 90 * sand], [52, 112], [-52, 112]]); ctx.fillStyle = '#e8c04a'; ctx.fill();
  ctx.restore();
} });

// 7 nasibnya ditentukan di rapat BI pekan ini
SHOTS.push({ start: 19.55, end: 22.95, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.03 + lt * .02, r: 0 };
  applyCam(ctx, cam, .2); ctx.fillStyle = '#e9e2d0'; ctx.fillRect(-800, -800, 2700, 3600);
  rrect(ctx, 240, 220, 600, 150, 20); fillStroke(ctx, NAL.green, 8); text(ctx, 'RAPAT BI · 15–16 DES', 540, 298, 44, '#fff', null, 0);
  applyCam(ctx, cam, 1);
  const xs = [260, 540, 820];
  xs.forEach((x, i) => drawStick(ctx, C(SUIT, { x, y: 1180, s: 520, hairCol: ['#3a3a3a', '#5b5450', '#2b2b2b'][i], shadow: false,
    arms: { L: [.5, -.6], R: [.5, -.6] }, face: { eyes: 'normal', look: [0, .3], mouth: i === 1 && lt > 1.8 ? 'smirk' : 'flat', browAng: .15 } })));
  drawTable(ctx, 540, 1000, 900);
  const slam = kf(lt, [[1.35, -.9], [1.62, .05, easeIn], [1.9, 0]]);
  drawGavel(ctx, 940, 1000, 1, slam);
  if (lt > 1.62 && lt < 2.3) burst(ctx, 880, 990, 90 * clamp((lt - 1.62) * 6), 10, '#ffd23a', 2);
} });

// 8 selama ini selalu diperpanjang: JUN -> DES -> ?
SHOTS.push({ start: 22.95, end: 26.35, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0] + lt * 14, y: 960 + hh[1], z: 1, r: 0 };
  applyCam(ctx, cam, .2); const g = ctx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#2f63c9'); g.addColorStop(1, '#6fa8dc'); ctx.fillStyle = g; ctx.fillRect(-800, -800, 2700, 3600);
  applyCam(ctx, cam, 1);
  const items = [['JUN 2025', .0], ['DES 2025', .45], ['JUN 2026', .9], ['DES 2026', 1.35], ['?', 2.2]];
  items.forEach(([lab, at], i) => {
    const k = pop(lt, at, .3); if (k <= 0) return;
    const y = 360 + i * 190, x = 300 + (i % 2) * 360;
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k);
    drawSign(ctx, 0, 0, i === 4 ? 160 : 330, 120, lab, i === 4 ? '#ffd23a' : NAL.paper, i === 4 ? 80 : 50); ctx.restore();
    if (i > 0) { const px = 300 + ((i - 1) % 2) * 360, py = 360 + (i - 1) * 190; line(ctx, px + (x > px ? 170 : -170) * 0, py + 62, x, y - 62, 8, '#fff'); }
  });
} });

// 9 bayar minimum bukan berarti aman
SHOTS.push({ start: 26.35, end: 31.85, tr: 'whip', draw(ctx, lt, t) {
  const alarm = lt > 2.6;
  const hh = handheld(t, alarm ? 6 : 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .03, r: 0 };
  roomBG(ctx, cam, t, { winX: 830, winY: 330 });
  applyCam(ctx, cam, 1);
  drawCard(ctx, 560, 600, 1.4, -.12, { crack: clamp((lt - 4.2) * 3) });
  drawStick(ctx, C(RAKA, { x: 300, y: 1600, s: 700, lean: alarm ? 0 : -.08,
    arms: alarm ? { L: [2.7, .4], R: [2.7, .4] } : { L: [2.4, 2.2], R: [.3, -.1] },
    face: { eyes: alarm ? 'wide' : 'happy', look: [.6, -.6], mouth: alarm ? 'o' : 'smile', browUp: alarm ? 1 : 0 } }));
  if (alarm) {
    const fl = (Math.floor(lt * 6) % 2) ? .18 : 0; darkness(ctx, fl, '#ff2a2a');
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const k = pop(lt, 2.6); ctx.translate(850, 1000); ctx.scale(k, k);
    path(ctx, [[0, -150], [140, 100], [-140, 100]]); fillStroke(ctx, '#ffd23a', 12); text(ctx, '!', 0, 30, 150, INK, null, 0); ctx.restore();
  }
} });

// 10 sisa tagihan tetap kena bunga, bulan demi bulan (bola salju)
SHOTS.push({ start: 31.85, end: 36.7, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1, r: 0 };
  applyCam(ctx, cam, .08); drawSky(ctx, '#7cc4f0', '#e6f5fb', -300, 1100);
  applyCam(ctx, cam, .15); drawCloud(ctx, 220 + t * 5, 260, 90, 4);
  applyCam(ctx, cam, 1);
  path(ctx, [[-300, 520], [1400, 1250], [1400, 2400], [-300, 2400]]); fillStroke(ctx, '#f4f8fc', 10);
  const p = clamp(lt / 4.7); const bx = lerp(80, 760, p), by = lerp(560, 1010, p) - 0; const r = lerp(70, 250, easeIn(p) * .6 + p * .4);
  drawSnowball(ctx, bx, by - r * .9, r, lt * 4, 'bunga', r * .34);
  // month tags
  [['JAN', 3.25], ['FEB', 3.95], ['MAR', 4.4]].forEach(([m, at], i) => { const k = pop(lt, at, .25); if (k > 0) { ctx.save(); ctx.translate(210 + i * 260, 330); ctx.scale(k, k); drawSign(ctx, 0, 0, 200, 100, m, NAL.lime, 52); ctx.restore(); } });
  drawStick(ctx, C(RAKA, { x: 900 + lt * 8, y: 1120, s: 440, legs: { L: [Math.sin(t * 12) * .7, -.6], R: [-Math.sin(t * 12) * .7, -.6] },
    arms: { L: [2.5, .5], R: [2.5, .5] }, face: { eyes: 'wide', look: [-.8, 0], mouth: 'o', browUp: 1 } }));
} });

// 11 jadi sebelum tahun berganti: 3 langkah
SHOTS.push({ start: 36.7, end: 44.65, tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1.02 - lt * .004, r: 0 };
  roomBG(ctx, cam, t, { winX: 860, winY: 250 });
  applyCam(ctx, cam, 1);
  rrect(ctx, 90, 330, 900, 760, 36); fillStroke(ctx, '#fff7e3', 10);
  rrect(ctx, 440, 300, 200, 70, 18); fillStroke(ctx, '#9aa0a8', 8);
  text(ctx, 'Sebelum 2027', 540, 430, 54, INK, null, 0);
  const rows = [['Hitung ulang tagihan', 2.44], ['Cicil pokoknya', 3.94], ['Stop belanja baru', 5.4]];
  rows.forEach(([lab, at], i) => { const k = clamp((lt - at + .4) / .3); if (k <= 0) return; ctx.save(); ctx.globalAlpha = k; drawCheckRow(ctx, 140, 580 + i * 160, 800, lab, clamp((lt - at) / .35)); ctx.restore(); });
  if (lt > 5.4) { drawCard(ctx, 830, 1000, .5, .2); const k = pop(lt, 5.6); line(ctx, 830 - 90 * k, 1000 - 60 * k, 830 + 90 * k, 1000 + 60 * k, 16, '#e0392f'); line(ctx, 830 + 90 * k, 1000 - 60 * k, 830 - 90 * k, 1000 + 60 * k, 16, '#e0392f'); }
  drawStick(ctx, C(RAKA, { x: 200, y: 1560, s: 520, headTilt: Math.sin(t * 4) * .05,
    arms: { L: [.3, -.1], R: [2.0, -1.2] }, face: { eyes: 'normal', look: [.6, -.7], mouth: 'smile', browAng: -.1 } }));
} });

// 12 kamu tim minimum atau tim lunas?
SHOTS.push({ start: 44.65, end: 48.6, tr: 'cut', draw(ctx, lt, t) {
  const hh = handheld(t, 2); const cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .02, r: 0 };
  applyCam(ctx, cam, .2);
  ctx.fillStyle = '#ffd9d3'; ctx.fillRect(-800, -800, 1340, 3600); ctx.fillStyle = '#e6f7c9'; ctx.fillRect(540, -800, 1400, 3600);
  applyCam(ctx, cam, 1);
  line(ctx, 540, 0, 540, 1920, 8);
  const kL = pop(lt, .7), kR = pop(lt, 2.5);
  drawStick(ctx, C(RAKA, { x: 290, y: 1200, s: 520, arms: { L: [.3, -.1], R: [2.6, .1] }, face: { eyes: 'half', look: [.3, 0], mouth: 'flat' } }));
  drawStick(ctx, C(RAKA, { x: 790, y: 1200, s: 520, flip: -1, arms: { L: [.3, -.1], R: [2.6, .1] }, face: { eyes: 'happy', look: [-.3, 0], mouth: 'grin' } }));
  if (kL > 0) { ctx.save(); ctx.translate(290, 330); ctx.scale(kL, kL); drawSign(ctx, 0, 0, 400, 130, 'MINIMUM', '#ff6b57', 58); ctx.restore(); }
  if (kR > 0) { ctx.save(); ctx.translate(790, 330); ctx.scale(kR, kR); drawSign(ctx, 0, 0, 340, 130, 'LUNAS', NAL.lime, 64); ctx.restore(); }
  const q = pop(lt, 2.9); if (q > 0) { ctx.save(); ctx.translate(540, 600); ctx.scale(q, q); circle(ctx, 0, 0, 90); fillStroke(ctx, '#ffd23a', 10); text(ctx, '?', 0, 8, 120, INK, null, 0); ctx.restore(); }
} });
