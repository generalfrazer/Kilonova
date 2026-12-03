// Renders the Shorts of one episode (or one Short) to MP4.
//
//   npm run render -- E04          all of E04's Shorts
//   npm run render -- E04-S2       just one
//   npm run render -- E04 --draft  allow Shorts without a voice yet (marked DRAFT on screen)
//
// Output: episodes/<folder>/out/<id>.mp4 (ignored by Git, like every video file).
import {execSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const project = path.resolve(here, '..');
const repo = path.resolve(project, '..');

const args = process.argv.slice(2);
const draft = args.includes('--draft');
const target = args.find((a) => !a.startsWith('--'));
if (!target) {
	console.log('Which Shorts? Example: npm run render -- E04   (or E04-S1 for just one)');
	process.exit(1);
}

const shorts = JSON.parse(fs.readFileSync(path.join(project, 'src', 'shorts.json'), 'utf8'));
const picked = shorts.filter((s) => s.id === target || s.id.startsWith(`${target}-`));
if (picked.length === 0) {
	console.log(`No Short matches "${target}". Known: ${shorts.map((s) => s.id).join(', ')}`);
	process.exit(1);
}

for (const s of picked) {
	const manifest = JSON.parse(fs.readFileSync(path.join(project, 'public', 'episodes', ...s.folder.split('/'), 'manifest.json'), 'utf8'));
	const ready = manifest.hasVoice && manifest.hasTiming && !manifest.timingIsStale;
	if (!ready && !draft) {
		console.log(`SKIP ${s.id}: no voice or word timings yet. Make the voice first (see remotion/README.md), or add --draft.`);
		continue;
	}
	const outDir = path.join(repo, 'episodes', ...s.folder.split('/'), 'out');
	fs.mkdirSync(outDir, {recursive: true});
	const out = path.join(outDir, `${s.id}${ready ? '' : '-DRAFT'}.mp4`);
	console.log(`\nRendering ${s.id} -> ${path.relative(repo, out)}`);
	execSync(`npx remotion render src/index.ts ${s.id} "${out}"`, {cwd: project, stdio: 'inherit'});
}
