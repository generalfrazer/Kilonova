// Copies what the Shorts need into remotion/public/ (Remotion only serves files from there).
// Runs automatically before "npm run dev" and "npm run render". Safe to run any time.
//
//   assets/mascot/*.svg                  -> public/mascot/       (Newt's master drawings, reused as-is)
//   assets/brand/fonts/*.woff            -> public/fonts/
//   episodes/<folder>/{short.json, script.txt, timing.json, voice.wav}
//                                        -> public/episodes/<folder>/  (+ manifest.json)
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const project = path.resolve(here, '..');
const repo = path.resolve(project, '..');
const pub = path.join(project, 'public');

const copyIfChanged = (src, dst) => {
	const s = fs.statSync(src);
	if (fs.existsSync(dst)) {
		const d = fs.statSync(dst);
		if (d.size === s.size && d.mtimeMs >= s.mtimeMs) return false;
	}
	fs.mkdirSync(path.dirname(dst), {recursive: true});
	fs.copyFileSync(src, dst);
	return true;
};

const copyDir = (srcDir, dstDir, keep) => {
	let n = 0;
	for (const f of fs.readdirSync(srcDir)) {
		if (keep(f) && copyIfChanged(path.join(srcDir, f), path.join(dstDir, f))) n++;
	}
	return n;
};

const mascot = copyDir(path.join(repo, 'assets', 'mascot'), path.join(pub, 'mascot'), (f) => f.endsWith('.svg'));
const fonts = copyDir(path.join(repo, 'assets', 'brand', 'fonts'), path.join(pub, 'fonts'), (f) => /\.(woff2?|otf|ttf)$/.test(f));
console.log(`Newt drawings: ${mascot} updated · fonts: ${fonts} updated`);

const shorts = JSON.parse(fs.readFileSync(path.join(project, 'src', 'shorts.json'), 'utf8'));
let problems = 0;
for (const s of shorts) {
	const src = path.join(repo, 'episodes', ...s.folder.split('/'));
	const dst = path.join(pub, 'episodes', ...s.folder.split('/'));
	fs.mkdirSync(dst, {recursive: true});
	const status = {};
	for (const f of ['short.json', 'script.txt', 'timing.json', 'voice.wav']) {
		const from = path.join(src, f);
		const to = path.join(dst, f);
		if (fs.existsSync(from)) {
			copyIfChanged(from, to);
			status[f] = fs.statSync(from).mtimeMs;
		} else if (fs.existsSync(to)) {
			fs.unlinkSync(to); // a file deleted in the episode folder must not linger here
		}
	}
	if (!status['short.json'] || !status['script.txt']) {
		console.log(`  ${s.id}: MISSING short.json or script.txt in episodes/${s.folder}`);
		problems++;
		continue;
	}
	const hasVoice = Boolean(status['voice.wav']);
	const hasTiming = Boolean(status['timing.json']);
	const timingIsStale = hasVoice && hasTiming && status['timing.json'] + 1000 < status['voice.wav'];
	fs.writeFileSync(path.join(dst, 'manifest.json'), JSON.stringify({hasVoice, hasTiming, timingIsStale}, null, 2));
	let note = 'ready (voice + word timings)';
	if (!hasVoice) note = 'DRAFT: no voice.wav yet, timings are estimated';
	else if (!hasTiming) note = 'DRAFT: voice.wav but no timing.json (run make_voiceover.py again)';
	else if (timingIsStale) note = 'DRAFT: timing.json is older than voice.wav (run make_voiceover.py again)';
	console.log(`  ${s.id}: ${note}`);
}
if (problems) process.exitCode = 1;
