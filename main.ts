// News-image entry for make.fun bounty news-image-20261205 (Node 22, stdlib only).
// Copies the entry.png beside this file to the output directory and reports
// whether the picture is inside the gate limits (<=1 MiB, <=1024x1024, PNG/JPEG).
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const buf = readFileSync(src);
const size = statSync(src).size;
const dest = join(outDir, 'entry.png');
copyFileSync(src, dest);
// The copy must be the same file the checks below measure: re-read it back.
if (statSync(dest).size !== size) {
  console.error('gate: copied entry.png does not match the source');
  process.exitCode = 1;
}

const dims = pngDims(buf) ?? jpegDims(buf);
const problems: string[] = [];
if (size > 1048576) problems.push(`entry.png is ${size} bytes (max 1048576)`);
if (!dims) problems.push('entry.png is neither a PNG nor a JPEG');
else if (dims.w > 1024 || dims.h > 1024) problems.push(`entry.png is ${dims.w}x${dims.h} (max 1024x1024)`);
if (problems.length) {
  for (const p of problems) console.error('gate: ' + p);
  process.exitCode = 1;
} else {
  console.log(`entry.png OK: ${size} bytes, ${dims!.w}x${dims!.h}`);
}

function pngDims(b: Buffer): { w: number; h: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

function jpegDims(b: Buffer): { w: number; h: number } | null {
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const m = b[at + 1]!;
    if (m === 0xff) at += 1;
    else if (m === 0x01 || (m >= 0xd0 && m <= 0xd8)) at += 2;
    else if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) {
      return { w: (b[at + 7]! << 8) | b[at + 8]!, h: (b[at + 5]! << 8) | b[at + 6]! };
    } else if (m === 0xd9 || m === 0xda) return null;
    else at += 2 + ((b[at + 2]! << 8) | b[at + 3]!);
  }
  return null;
}
