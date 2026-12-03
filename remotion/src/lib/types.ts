// Shared types for Kilonova Shorts. Everything here is plain JSON, because Remotion
// passes it between calculateMetadata() and the component as props.

export type NewtExpr = 'calm' | 'insight' | 'curious' | 'thinking' | 'surprised' | 'pointing';
export type NewtPlace = 'corner' | 'hero';

/** One spoken word with its start (t) and end (e) in seconds. */
export type Word = {w: string; t: number; e: number};

/**
 * A cue says WHEN something happens: a phrase from the script ("circled it"),
 * "@start" (0 s) or "@end" (when Newt stops talking).
 */
export type Cue = string;

/** short.json, written per Short next to its script.txt. */
export type ShortSpec = {
	id: string;
	title: string;
	/** Title of the full video the Short points to (shown on the end card). */
	fullVideo: string;
	/** Seconds of end card after the last word. Default 2. */
	tail?: number;
	/** Spoken words -> what the captions show, e.g. ["nineteen seventy-seven", "1977"]. */
	captionDisplay?: [string, string][];
	newt: {at: Cue; expr: NewtExpr; place?: NewtPlace}[];
	/** Each visual stays until the next one starts. Keys ending in "At" are cues too. */
	visuals: ({at: Cue; type: string; lead?: number} & Record<string, unknown>)[];
	/** Small on-screen source tags on the key claims (brief 3.2). */
	sources: {at: Cue; text: string; seconds?: number}[];
};

export type ResolvedVisual = {
	type: string;
	start: number;
	end: number;
	/** Every "...At" cue of the visual, resolved to seconds (e.g. ringAt -> ring). */
	times: Record<string, number>;
	/** Everything else from short.json (labels, values...), plus items[].t. */
	params: Record<string, unknown>;
};

export type CaptionToken = {text: string; t: number; e: number};
export type CaptionPage = {start: number; end: number; tokens: CaptionToken[]};

export type ShortData = {
	title: string;
	fullVideo: string;
	/** Seconds of speech (or estimated speech). */
	speech: number;
	/** Total length in seconds, including the end card. */
	total: number;
	/** True when timings are a guess because voice.wav / timing.json don't exist yet. */
	estimated: boolean;
	voiceSrc: string | null;
	newt: {t: number; expr: NewtExpr; place: NewtPlace}[];
	visuals: ResolvedVisual[];
	sources: {start: number; end: number; text: string}[];
	pages: CaptionPage[];
};
