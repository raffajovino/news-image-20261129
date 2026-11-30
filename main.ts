// THE WORLD IN ONE DAY — Sunday, 29 November 2026 (Node 22, standard library only).
// The entry is the pre-rendered entry.png beside this file. This program only
// verifies it and copies it to the output directory: no drawing, no network,
// no Python, no randomness, no clock. Deterministic: the same bytes every run.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL(".", import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dst = join(outDir, "entry.png");

// Gate checks on the committed image: PNG magic, 1024x1024 from the IHDR chunk,
// at most 1 MiB. Fail loudly instead of handing in a bad file.
if (!existsSync(src)) throw new Error("entry.png missing beside main.ts");
const bytes = readFileSync(src);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) throw new Error("entry.png is not a PNG");
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) throw new Error(`entry.png is ${width}x${height}, must be 1024x1024`);
if (bytes.length > 1048576) throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
// The PNG must end with a proper IEND trailer, and the copy must land byte-identical.
const IEND = Buffer.from([0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82]);
if (!bytes.subarray(bytes.length - 12).equals(IEND)) throw new Error("entry.png has no IEND trailer");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const copied = statSync(dst);
if (copied.size !== bytes.length) throw new Error(`copied entry.png is ${copied.size} bytes, expected ${bytes.length}`);
console.log(`copied entry.png (${bytes.length} bytes, ${width}x${height}) to ${dst}`);
