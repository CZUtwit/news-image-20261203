// Entry program for the make.fun news-image-20261203 bounty.
// The judged artifact is entry.png beside this file (1024x1024, <=1 MiB,
// drawn deterministically by tools/make_image.py). The program copies it to
// the output directory: /output in the grader, or MAKEFUN_OUTPUT_DIR locally.
// It runs with no network and produces identical bytes on every run.

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

copyFileSync(here, join(outDir, 'entry.png'));

const size = statSync(here).size;
if (size > 1048576) {
  console.error(`picture cap: entry.png is ${size} bytes, over the 1048576-byte limit`);
}
