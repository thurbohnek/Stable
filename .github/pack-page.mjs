// Packs (minifies) the scripts inside a finished game page, the same way Stable's own build does (stable-src build.mjs:
// esbuild minify, es2020, top-level names kept). Only text inside <script> changes: the meta tags the apps check, the
// HTML, the CSS and the copyright line stay. If anything fails the page is left exactly as it was.
//   node .github/pack-page.mjs site/molten/beta/index.html ...
// esbuild is found through ESBUILD_DIR (a folder with node_modules/esbuild) or the normal lookup.
import fs from 'node:fs';
import { createRequire } from 'node:module';
const dir = process.env.ESBUILD_DIR;
const esbuild = createRequire(dir ? dir.replace(/\/?$/, '/x.js') : import.meta.url)('esbuild');
const MARK = '<!-- studio-packed -->';
const opts = { loader: 'js', minify: true, target: 'es2020', legalComments: 'none', charset: 'utf8' };
for (const file of process.argv.slice(2)) {
  try {
    const page = fs.readFileSync(file, 'utf8');
    if (page.includes(MARK)) { console.log(`${file}: already packed`); continue; }
    let n = 0;
    const out = page.replace(/(<script(?![^>]*\bsrc=)(?![^>]*\btype=)[^>]*>)([\s\S]*?)(<\/script>)/g, (all, open, code, close) => {
      if (code.length < 2000) return all;
      n++;
      return open + esbuild.transformSync(code, opts).code.trimEnd().replace(/<\/script/gi, '<\\/script') + close;
    });
    if (!n || out.length < page.length * 0.4) throw new Error(`unexpected result (${n} scripts, ${page.length} -> ${out.length})`);
    fs.writeFileSync(file, out.trimEnd() + '\n' + MARK + '\n');
    console.log(`${file}: packed ${n} scripts, ${page.length} -> ${out.length}`);
  } catch (e) { console.log(`::warning::${file} not packed, published as it is (${String(e.message || e).slice(0, 200)})`); }
}
