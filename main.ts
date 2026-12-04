// news-image-20261203 entry program (v5, completed-day refresh).
// The judged picture is entry.png next to this file: 1024x1024, under the
// 1 MiB cap, drawn deterministically by tools/make_image.py. This program
// copies those exact bytes to the output folder (/output in the grader,
// MAKEFUN_OUTPUT_DIR when run locally). No network, same bytes every run.

import { copyFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const picture = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

copyFileSync(picture, join(outDir, 'entry.png'));

const bytes = statSync(picture).size;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes, over the 1048576-byte cap`);
}
