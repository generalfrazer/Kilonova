import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {C, FONT, H, SAFE, SOURCE_BOX, W} from '../brand';
import {clamp01, pop} from '../lib/anim';
import type {ShortData} from '../lib/types';

/** Small on-screen source tag on the key claim (brief 3.2). */
export const SourceTags: React.FC<{sources: ShortData['sources']}> = ({sources}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const t = frame / fps;
	const s = sources.find((x) => t >= x.start && t < x.end);
	if (!s) return null;
	const fade = Math.min(0.2, (s.end - s.start) / 3);
	const a = clamp01(Math.min((t - s.start) / fade, (s.end - t) / fade));
	return (
		<div
			style={{
				position: 'absolute',
				left: SOURCE_BOX.x,
				top: SOURCE_BOX.y,
				maxWidth: SOURCE_BOX.w,
				opacity: a,
				transform: `translateY(${(1 - a) * 8}px)`,
				display: 'flex',
				alignItems: 'center',
				gap: 12,
				padding: '9px 16px',
				borderRadius: 12,
				background: 'rgba(15, 18, 34, 0.82)',
				border: `2px solid rgba(156, 200, 255, 0.55)`,
				fontFamily: FONT.body,
				color: C.neutron,
			}}
		>
			<span style={{fontWeight: 700, fontSize: 21, letterSpacing: 2.5, color: C.glow}}>SOURCE</span>
			<span style={{fontWeight: 600, fontSize: 28, lineHeight: 1.2}}>{s.text}</span>
		</div>
	);
};

/** A red rubber-stamp word that slams onto the visual ("NOT A MESSAGE"). Position is in stage pixels. */
export const Stamp: React.FC<{text: string; at: number | undefined; x?: number; y?: number; rotate?: number; size?: number}> = ({
	text,
	at,
	x = 408,
	y = 200,
	rotate = -8,
	size = 64,
}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	if (at === undefined || frame < Math.round(at * fps)) return null;
	const k = pop(frame, fps, at, 200, 14);
	const scale = 1.7 - 0.7 * k;
	const o = clamp01((frame - Math.round(at * fps)) / 3);
	return (
		<div
			style={{
				position: 'absolute',
				left: x,
				top: y,
				transform: `translate(-50%, -50%) rotate(${rotate}deg) scale(${scale})`,
				opacity: o,
				border: `7px solid ${C.red}`,
				borderRadius: 14,
				padding: '8px 26px',
				background: 'rgba(15, 18, 34, 0.6)',
				color: C.red,
				fontFamily: FONT.display,
				fontWeight: 800,
				fontSize: size,
				letterSpacing: 2,
				textTransform: 'uppercase',
				whiteSpace: 'nowrap',
			}}
		>
			{text}
		</div>
	);
};

/** Shown while the voice doesn't exist yet, so a draft is never mistaken for the real thing. */
export const DraftBadge: React.FC = () => (
	<div
		style={{
			position: 'absolute',
			left: SAFE.left + 12,
			top: 240,
			padding: '6px 14px',
			borderRadius: 8,
			background: C.red,
			color: C.white,
			fontFamily: FONT.body,
			fontWeight: 700,
			fontSize: 24,
			letterSpacing: 1.5,
		}}
	>
		DRAFT · NO VOICE YET · TIMINGS ESTIMATED
	</div>
);

/** Studio helper (prop showSafeZone): tints the areas YouTube Shorts covers with its own UI. */
export const SafeZone: React.FC = () => {
	const zone: React.CSSProperties = {position: 'absolute', background: 'rgba(200, 35, 44, 0.28)'};
	const label: React.CSSProperties = {fontFamily: FONT.body, fontWeight: 700, fontSize: 26, color: C.white, padding: 12};
	return (
		<>
			<div style={{...zone, left: 0, top: 0, width: W, height: SAFE.top}}>
				<div style={label}>YouTube: search + menu</div>
			</div>
			<div style={{...zone, left: 0, top: SAFE.bottom, width: W, height: H - SAFE.bottom}}>
				<div style={label}>YouTube: channel, title, Subscribe</div>
			</div>
			<div style={{...zone, left: SAFE.right, top: SAFE.top, width: W - SAFE.right, height: SAFE.bottom - SAFE.top}}>
				<div style={label}>Buttons</div>
			</div>
			<div style={{...zone, left: 0, top: SAFE.top, width: SAFE.left, height: SAFE.bottom - SAFE.top}} />
		</>
	);
};
