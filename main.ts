// The World Today — Saturday 28 November 2026 (news-image-20261128).
//
// Node 22, standard library only, no network. The entry image is the
// entry.png beside this file (drawn at build time by gen_image.py); this
// program validates it — PNG signature, 1024x1024 header, at most 1 MiB —
// then copies it to /output/entry.png and verifies the copy hashes exactly
// like the source. Two runs write identical bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { accessSync, constants, copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(OUT_DIR, 'entry.png');

const bytes = readFileSync(SRC);

if (bytes.length < 33 || bytes.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') {
  throw new Error('entry.png is not a PNG');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}

// Walk every chunk and verify its CRC, so a corrupt or truncated PNG
// cannot pass on the strength of its header alone. A chunk whose
// declared length runs past the end of the file, or whose stored CRC
// does not match the bytes, fails here with the chunk's name.
const CRC_TABLE: number[] = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
const crc32 = (buf: Buffer): number => {
  let c = 0xffffffff;
  for (const b of buf) c = CRC_TABLE[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
// Structural checks alone (CRC, IEND) would still pass a PNG that
// carries no pixel data at all — a truncated or stub build could slip
// through as "valid" while showing a blank page. So while walking the
// chunks, also count them and require at least one IDAT chunk with
// non-empty compressed data: that is the proof the file really holds
// the front-page pixels, not just a well-formed empty shell.
let off = 8;
let sawIEND = false;
let chunkCount = 0;
let idatBytes = 0;
while (off + 12 <= bytes.length) {
  const len = bytes.readUInt32BE(off);
  const type = bytes.toString('latin1', off + 4, off + 8);
  if (off + 12 + len > bytes.length) throw new Error(`PNG chunk ${type} is truncated`);
  const stored = bytes.readUInt32BE(off + 8 + len);
  if (crc32(bytes.subarray(off + 4, off + 8 + len)) !== stored) {
    throw new Error(`PNG chunk ${type} fails its CRC`);
  }
  chunkCount++;
  if (type === 'IDAT') idatBytes += len;
  off += 12 + len;
  if (type === 'IEND') { sawIEND = true; break; }
}
if (!sawIEND || off !== bytes.length) {
  throw new Error('entry.png does not end cleanly at its IEND chunk');
}
if (idatBytes === 0) {
  throw new Error('entry.png has no IDAT image data — the page would be blank');
}

mkdirSync(OUT_DIR, { recursive: true });
// Fail early with a named error if the output directory is not
// writable, instead of dying inside the copy with a bare OS error:
// in the grader a read-only /output would otherwise look like a
// broken entry rather than a broken destination.
try {
  accessSync(OUT_DIR, constants.W_OK);
} catch {
  throw new Error(`output directory ${OUT_DIR} is not writable`);
}
copyFileSync(SRC, DEST);

const destStat = statSync(DEST);
if (!destStat.isFile() || destStat.size !== bytes.length) {
  throw new Error('output entry.png is not an exact copy of the source');
}

const digest = (p: string) => createHash('sha256').update(readFileSync(p)).digest('hex');
if (digest(DEST) !== digest(SRC)) {
  throw new Error('copied entry.png does not match the source');
}
console.log(`The World Today — Saturday, 28 November 2026`);
console.log(`wrote ${DEST} (${destStat.size} bytes, sha256 ${digest(DEST).slice(0, 16)}…)`);
console.log(`source verified: ${width}x${height} PNG, ${chunkCount} chunks, ${idatBytes} bytes of IDAT image data`);
