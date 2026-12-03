// Kilonova brand + the vertical (9:16) layout. Colours: docs/channel-brief.md section 5.
export const C = {
	ink: '#141413',
	space: '#0F1222',
	paper: '#EDE7DA',
	printout: '#FBFAF5',
	neutron: '#CFE3FF',
	glow: '#9CC8FF',
	forged: '#E8B84A',
	beam: '#F6D77A',
	red: '#C8232C',
	white: '#FFFFFF',
	dim: '#8E8A80',
};

export const FONT = {
	display: '"Inter Display", "Inter", sans-serif',
	body: '"Inter", sans-serif',
};

export const W = 1080;
export const H = 1920;
export const FPS = 30;

// YouTube Shorts covers parts of the frame with its own buttons and text. Conservative
// margins (2026): top 288 px (search, menu), bottom 672 px (channel, title, Subscribe),
// right 192 px (like, comment, share, remix), left 48 px. Every caption, label and source
// tag stays inside SAFE; only the background may go outside it.
export const SAFE = {left: 48, top: 288, right: W - 192, bottom: H - 672};

/** Where the story visuals (printout, chart, telescope...) are drawn. */
export const STAGE = {x: 60, y: 330, w: 816, h: 400};
/** Newt's two spots: a presenter in the corner, or centre stage for the end card. */
export const NEWT_PLACES = {
	corner: {cx: 178, cy: 852, size: 236},
	hero: {cx: 468, cy: 590, size: 340},
};
/** The small "SOURCE" tag, beside Newt, under the visual. */
export const SOURCE_BOX = {x: 318, y: 888, w: 558};
/** Burned-in captions. */
export const CAPTION_BOX = {x: 60, y: 985, w: 816, h: 250};
