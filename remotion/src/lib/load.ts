import {staticFile, type CalculateMetadataFunction} from 'remotion';
import {FPS} from '../brand';
import type {ShortProps} from '../Short';
import {estimateWords, resolveShort, wordsFromTiming} from './timing';
import type {ShortSpec, Word} from './types';

type Manifest = {hasVoice: boolean; hasTiming: boolean; timingIsStale?: boolean};

/**
 * Runs before the Short is drawn: reads the files that scripts/sync-assets.mjs copied into
 * public/episodes/<folder>/, works out every cue time, and sets the video's length.
 * With no voice yet, it estimates timings from script.txt so the Short can still be previewed.
 */
export const calculateShortMetadata: CalculateMetadataFunction<ShortProps> = async ({props, abortSignal}) => {
	const base = `episodes/${props.folder}`;
	const get = async (file: string) => {
		const res = await fetch(staticFile(`${base}/${file}`), {signal: abortSignal});
		if (!res.ok) {
			throw new Error(`Missing public/${base}/${file}. Stop the Studio (Ctrl+C) and start it again with "npm run dev": that copies the episode files in.`);
		}
		return res;
	};

	const manifest = (await (await get('manifest.json')).json()) as Manifest;
	const spec = (await (await get('short.json')).json()) as ShortSpec;

	let words: Word[];
	let speech: number;
	let estimated: boolean;
	if (manifest.hasVoice && manifest.hasTiming && !manifest.timingIsStale) {
		({words, duration: speech} = wordsFromTiming(await (await get('timing.json')).json()));
		estimated = false;
	} else {
		({words, duration: speech} = estimateWords(await (await get('script.txt')).text()));
		estimated = true;
	}

	const data = resolveShort(spec, words, speech, estimated, estimated ? null : `${base}/voice.wav`);
	return {
		durationInFrames: Math.max(1, Math.ceil(data.total * FPS)),
		props: {...props, data},
	};
};
