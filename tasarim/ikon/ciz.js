// Yol tarifi ve Anilarimiz butonlari icin sus ikonlari (cizgi sanat, altin).
// node tasarim/ikon/ciz.js  -> tasarim/ikon/ikon-konum.svg, ikon-anilar.svg
const fs = require('fs');
const RENK = '#ecd48c';
const W = 600;
function ayna(d) { // sol yari yolu saga aynala (x -> 600-x)
  return d.replace(/(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g, (m, x, y) => (W - parseFloat(x)) + ' ' + y);
}
// yanlardaki kivrimli dallar (sol taraf)
const DAL = [
  'M 178 300 C 128 298 92 262 98 222 C 103 190 138 180 152 200 C 164 218 146 240 126 230',
  'M 182 372 C 126 378 86 414 92 454 C 97 486 132 494 146 474 C 157 458 142 440 124 450',
  'M 140 262 C 112 270 86 292 84 322',
  'M 132 418 C 104 412 82 392 76 366',
];
const YAPRAK = [ // kucuk damla yapraklar: cx cy aci
  [96, 330, -20], [118, 196, 30], [74, 372, 20], [120, 500, -30],
];
function yaprak([x, y, a]) {
  return `<path class="d" d="M ${x} ${y - 20} C ${x + 11} ${y - 6} ${x + 9} ${y + 10} ${x} ${y + 18} C ${x - 9} ${y + 10} ${x - 11} ${y - 6} ${x} ${y - 20} Z" transform="rotate(${a} ${x} ${y})"/>`;
}
const SUSLER = DAL.map(d => `<path d="${d}"/><path d="${ayna(d)}"/>`).join('') +
  YAPRAK.map(yaprak).join('') + YAPRAK.map(([x, y, a]) => yaprak([W - x, y, -a])).join('');
const TEPE = '<path d="M 300 104 L 300 62"/><path d="M 284 108 Q 278 82 262 72"/><path d="M 316 108 Q 322 82 338 72"/><circle cx="300" cy="54" r="6" class="d"/>';
const KALP = (x, y, s) => `<path d="M ${x} ${y + 14 * s} C ${x - 30 * s} ${y - 6 * s} ${x - 22 * s} ${y - 30 * s} ${x} ${y - 16 * s} C ${x + 22 * s} ${y - 30 * s} ${x + 30 * s} ${y - 6 * s} ${x} ${y + 14 * s} Z" class="d"/>`;
function svg(ic) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${W}" width="${W}" height="${W}">
<style>path,circle,rect,ellipse{fill:none;stroke:${RENK};stroke-width:13;stroke-linecap:round;stroke-linejoin:round}.d{fill:${RENK};stroke:none}.i{stroke-width:9}</style>
${SUSLER}${ic}</svg>`;
}
// Konum: igne + icinde kalp + alt golge halkasi + tepe susu
const KONUM = TEPE +
  '<path d="M 300 492 C 262 432 196 372 196 296 C 196 236 244 190 300 190 C 356 190 404 236 404 296 C 404 372 338 432 300 492 Z"/>' +
  '<circle cx="300" cy="294" r="62" class="i"/>' + KALP(300, 292, 1.25) +
  '<ellipse cx="300" cy="530" rx="70" ry="14" class="i"/>';
// Anilar: eski tip fotograf makinesi + mercekte kalp + flas parlamasi
const ANILAR = TEPE +
  '<rect x="186" y="228" width="228" height="176" rx="30"/>' +
  '<path d="M 252 228 L 266 196 L 334 196 L 348 228"/>' +
  '<circle cx="300" cy="318" r="66"/><circle cx="300" cy="318" r="42" class="i"/>' + KALP(300, 316, 0.95) +
  '<rect x="372" y="246" width="24" height="16" rx="5" class="i"/>' +
  '<path d="M 214 246 L 236 246" class="i"/>' +
  '<path d="M 404 176 L 404 150 M 391 163 L 417 163" class="i"/><path d="M 196 470 L 196 450 M 186 460 L 206 460" class="i"/>' +
  '<path d="M 240 452 C 270 470 330 470 360 452" class="i"/>';
fs.writeFileSync(__dirname + '/ikon-konum.svg', svg(KONUM));
fs.writeFileSync(__dirname + '/ikon-anilar.svg', svg(ANILAR));
console.log('svg yazildi');
