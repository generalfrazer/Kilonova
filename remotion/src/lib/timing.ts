// Pure timing logic (no React, no Remotion): word timings -> cues, captions, tracks.
import type {CaptionPage, CaptionToken, Cue, NewtPlace, ResolvedVisual, ShortData, ShortSpec, Word} from './types';

/** "Seventy-two," -> "seventytwo". Used to match cue phrases against spoken words. */
export const norm = (s: string): string => s.toLowerCase().replace(/[^a-z0-9]/g, '');

type TimingJson = {
	duration?: number;
	sentences?: {start?: number; end?: number; words?: {w: string; t: number; e?: number}[]}[];
};

/** Reads timing.json (from make_voiceover.py or the ReachMora aligner). */
export function wordsFromTiming(json: TimingJson): {words: Word[]; duration: number} {
	const flat: {w: string; t: number; e?: number; sEnd?: number}[] = [];
	for (const s of json.sentences ?? []) {
		for (const w of s.words ?? []) {
			flat.push({w: w.w, t: w.t, e: w.e, sEnd: s.end});
		}
	}
	const words: Word[] = flat.map((w, i) => {
		const next = flat[i + 1];
		let e = w.e ?? Math.min(next ? next.t : (w.sEnd ?? w.t + 0.4), w.t + 0.8);
		if (e <= w.t) e = w.t + 0.05;
		return {w: w.w, t: w.t, e};
	});
	const last = words[words.length - 1];
	return {words, duration: json.duration ?? (last ? last.e + 0.2 : 0)};
}

/** Before the voice exists: guess timings from script.txt at roughly Newt's pace (145 words/min). */
export function estimateWords(script: string): {words: Word[]; duration: number} {
	const paras = script
		.split(/\r?\n/)
		.map((l) => l.trim())
		.filter((l) => l && !l.startsWith('#'));
	const words: Word[] = [];
	let t = 0.1;
	paras.forEach((p, pi) => {
		if (pi > 0) t += 0.3;
		for (const w of p.split(/\s+/)) {
			const letters = w.replace(/[^A-Za-z0-9]/g, '').length;
			const d = Math.max(0.2, 0.1 + letters * 0.052);
			words.push({w, t, e: t + d * 0.9});
			t += d;
			if (/[.?!]$/.test(w)) t += 0.3;
			else if (/[,;:]$/.test(w)) t += 0.12;
		}
	});
	return {words, duration: t + 0.1};
}

/** Finds a cue phrase in the spoken words, starting at word index `from`. */
export function findCue(words: Word[], cue: Cue, from: number, speech: number): {index: number; t: number} {
	if (cue === '@start') return {index: Math.max(0, from), t: 0};
	if (cue === '@end') return {index: words.length, t: speech};
	const toks = cue.split(/\s+/).map(norm).filter(Boolean);
	if (toks.length === 0) throw new Error(`Empty cue "${cue}" in short.json.`);
	for (let i = Math.max(0, from); i + toks.length <= words.length; i++) {
		let ok = true;
		for (let k = 0; k < toks.length; k++) {
			if (norm(words[i + k].w) !== toks[k]) {
				ok = false;
				break;
			}
		}
		if (ok) return {index: i, t: words[i].t};
	}
	const near = words[from]?.w ?? '(end of script)';
	throw new Error(`Cue "${cue}" not found in the script after word ${from} ("${near}"). Check the spelling in short.json against script.txt.`);
}

/** Swaps spoken forms for readable ones in captions: "nineteen seventy-seven," -> "1977,". */
export function applyDisplay(words: Word[], display: [string, string][]): CaptionToken[] {
	const rules = display.map(([from, to]) => ({toks: from.split(/\s+/).map(norm).filter(Boolean), to}));
	const out: CaptionToken[] = [];
	let i = 0;
	while (i < words.length) {
		let hit: {n: number; to: string} | null = null;
		for (const r of rules) {
			if (r.toks.length === 0 || i + r.toks.length > words.length) continue;
			if (r.toks.every((tk, k) => norm(words[i + k].w) === tk) && (!hit || r.toks.length > hit.n)) {
				hit = {n: r.toks.length, to: r.to};
			}
		}
		if (hit) {
			const first = words[i];
			const last = words[i + hit.n - 1];
			const lead = (first.w.match(/^[^A-Za-z0-9]+/) ?? [''])[0];
			const trail = (last.w.match(/[^A-Za-z0-9]+$/) ?? [''])[0];
			const text = lead + hit.to + (/[.,!?;:]$/.test(hit.to) ? '' : trail);
			out.push({text, t: first.t, e: last.e});
			i += hit.n;
		} else {
			out.push({text: words[i].w, t: words[i].t, e: words[i].e});
			i++;
		}
	}
	return out;
}

/** Groups caption tokens into short pages (up to 2 lines on screen). */
export function buildPages(tokens: CaptionToken[], maxChars = 24, maxWords = 5): CaptionPage[] {
	const pages: CaptionPage[] = [];
	let cur: CaptionToken[] = [];
	const flush = () => {
		if (cur.length) pages.push({start: cur[0].t, end: cur[cur.length - 1].e, tokens: cur});
		cur = [];
	};
	for (const tk of tokens) {
		const prev = cur[cur.length - 1];
		const len = cur.reduce((n, x) => n + x.text.length + 1, 0) + tk.text.length;
		const sentenceEnd = prev && /[.?!]["”']?$/.test(prev.text);
		const pause = prev && tk.t - prev.e > 0.55;
		const comma = prev && /[,;:]$/.test(prev.text) && cur.length >= 2;
		// Don't strand a short last word of a sentence ("printed.") on a page of its own.
		const orphanSaver = /[.?!,]["”']?$/.test(tk.text) && tk.text.length <= 9 && len <= maxChars + 9;
		const tooLong = (len > maxChars && !orphanSaver) || cur.length >= maxWords + (orphanSaver ? 1 : 0);
		if (prev && (tooLong || sentenceEnd || pause || comma)) flush();
		cur.push(tk);
	}
	flush();
	for (let i = 0; i < pages.length; i++) {
		const next = pages[i + 1];
		const lastWordEnd = pages[i].end;
		pages[i].start = i === 0 ? 0 : Math.max(0, pages[i].start - 0.05); // first caption is on frame 0 (the hook)
		pages[i].end = next ? (next.start - lastWordEnd < 0.8 ? next.start - 0.05 : lastWordEnd + 0.4) : lastWordEnd + 0.6;
	}
	return pages;
}

const VISUAL_LEAD = 0.15; // visuals land a moment before their word (empty frames look broken)
const SUB_LEAD = 0.1;

/** Turns short.json + word timings into the timeline the composition draws. */
export function resolveShort(
	spec: ShortSpec,
	words: Word[],
	speech: number,
	estimated: boolean,
	voiceSrc: string | null,
): ShortData {
	const total = speech + (spec.tail ?? 2);

	let pos = 0;
	const newt = spec.newt.map((n) => {
		const c = findCue(words, n.at, pos, speech);
		pos = c.index;
		return {t: Math.max(0, c.t - 0.1), expr: n.expr, place: (n.place ?? 'corner') as NewtPlace};
	});

	pos = 0;
	const visuals: ResolvedVisual[] = spec.visuals.map((v) => {
		const c = findCue(words, v.at, pos, speech);
		pos = c.index;
		const start = Math.max(0, c.t - (v.lead ?? VISUAL_LEAD));
		const subTime = (cue: string) => Math.max(start, findCue(words, cue, c.index, speech).t - SUB_LEAD);
		const times: Record<string, number> = {};
		const params: Record<string, unknown> = {};
		for (const [k, val] of Object.entries(v)) {
			if (k === 'at' || k === 'type' || k === 'lead') continue;
			if (k.endsWith('At') && typeof val === 'string') {
				times[k.slice(0, -2)] = subTime(val);
			} else if (Array.isArray(val)) {
				params[k] = val.map((it) => {
					if (it && typeof it === 'object' && typeof (it as {at?: unknown}).at === 'string') {
						return {...(it as object), t: subTime((it as {at: string}).at)};
					}
					return it;
				});
			} else {
				params[k] = val;
			}
		}
		return {type: v.type, start, end: total, times, params};
	});
	for (let i = 0; i < visuals.length - 1; i++) visuals[i].end = visuals[i + 1].start;

	pos = 0;
	const sources = spec.sources.map((s) => {
		const c = findCue(words, s.at, pos, speech);
		pos = c.index;
		const start = Math.max(0, c.t - 0.1);
		return {start, end: Math.min(total, start + (s.seconds ?? 4)), text: s.text};
	});
	for (let i = 0; i < sources.length - 1; i++) sources[i].end = Math.min(sources[i].end, sources[i + 1].start);

	const pages = buildPages(applyDisplay(words, spec.captionDisplay ?? []));

	return {
		title: spec.title,
		fullVideo: spec.fullVideo,
		speech,
		total,
		estimated,
		voiceSrc,
		newt,
		visuals,
		sources,
		pages,
	};
}
