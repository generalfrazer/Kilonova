// Renders the Shorts of one episode (or one Short) to MP4.
//
//   npm run render -- E04          all of E04's Shorts
//   npm run render -- E04-S2       just one
//   npm run render -- E04 --draft  allow Shorts without a voice yet (marked DRAFT on screen)
//
// Output: episodes/<folder>/out/<id>.mp4 (ignored by Git, like every video file).
// After each render, FFmpeg brings the sound to YouTube loudness (-14 LUFS); the picture is copied untouched.
import {execSync, spawnSync} from 'node:child_process';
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
	const raw = out.replace(/\.mp4$/, '.raw.mp4');
	console.log(`\nRendering ${s.id} -> ${path.relative(repo, out)}`);
	execSync(`npx remotion render src/index.ts ${s.id} "${raw}"`, {cwd: project, stdio: 'inherit'});
	finishAudio(raw, out);
}

// YouTube plays videos at about -14 LUFS: it turns loud ones down but doesn't turn quiet ones up.
// Newt's voice on its own comes out near -22 LUFS, so each Short is brought to -14 LUFS
// (true peak -1.5 dB) with FFmpeg's two-pass loudnorm. The video stream is copied, not re-encoded.
function finishAudio(raw, out) {
	const filter = 'loudnorm=I=-14:TP=-1.5:LRA=11';
	const probe = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-i', raw, '-af', `${filter}:print_format=json`, '-vn', '-f', 'null', '-'], {encoding: 'utf8'});
	if (probe.error || probe.status !== 0) {
		fs.renameSync(raw, out);
		console.log('WARNING: FFmpeg not found, so the sound was NOT brought to YouTube loudness. Install FFmpeg and render again.');
		return;
	}
	const log = probe.stderr;
	const m = JSON.parse(log.slice(log.lastIndexOf('{'), log.lastIndexOf('}') + 1));
	const measured = `measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`;
	const fix = spawnSync('ffmpeg', ['-hide_banner', '-v', 'error', '-y', '-i', raw, '-af', `${filter}:${measured}`, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', out], {stdio: 'inherit'});
	if (fix.status !== 0) {
		console.log(`ERROR: FFmpeg couldn't fix the loudness. The unfixed render is kept as ${raw}`);
		return;
	}
	fs.unlinkSync(raw);
	console.log(`Loudness: ${m.input_i} LUFS -> -14 LUFS (true peak -1.5 dB)`);
}
