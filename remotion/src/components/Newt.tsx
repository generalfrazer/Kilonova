import React from 'react';
import {Img, spring, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {NEWT_PLACES} from '../brand';
import type {NewtExpr, NewtPlace, ShortData} from '../lib/types';

const EXPRS: NewtExpr[] = ['calm', 'insight', 'curious', 'thinking', 'surprised', 'pointing'];

/**
 * Newt, drawn from the master SVGs in assets/mascot (copied to public/mascot by
 * scripts/sync-assets.mjs). Never redrawn: all six files share one 300 x 300 canvas,
 * so swapping expressions keeps Newt in exactly the same place.
 */
export const Newt: React.FC<{data: ShortData}> = ({data}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const t = frame / fps;

	let idx = -1;
	for (let i = 0; i < data.newt.length; i++) if (data.newt[i].t <= t) idx = i;
	const cur = idx >= 0 ? data.newt[idx] : {t: 0, expr: 'calm' as NewtExpr, place: 'corner' as NewtPlace};

	// Glide between places when the place changes.
	let from: NewtPlace = cur.place;
	let placeT = 0;
	for (let i = 0; i <= idx; i++) {
		const before: NewtPlace = i > 0 ? data.newt[i - 1].place : 'corner';
		if (data.newt[i].place !== before) {
			from = before;
			placeT = data.newt[i].t;
		}
	}
	const k = spring({frame: frame - Math.round(placeT * fps), fps, config: {damping: 16, stiffness: 80}});
	const A = NEWT_PLACES[from];
	const B = NEWT_PLACES[cur.place];
	const cx = A.cx + (B.cx - A.cx) * k;
	const cy = A.cy + (B.cy - A.cy) * k;
	const size = A.size + (B.size - A.size) * k;

	// A small pop when the expression changes, plus a calm float.
	const sinceExpr = frame - Math.round(cur.t * fps);
	const popScale = idx >= 0 ? interpolate(sinceExpr, [0, 4, 10], [1, 1.07, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 1;
	const bob = Math.sin((t * 2 * Math.PI) / 3.2) * 7;
	const rot = Math.sin((t * 2 * Math.PI) / 4.1) * 2.5;

	return (
		<div
			style={{
				position: 'absolute',
				left: cx - size / 2,
				top: cy - size / 2 + bob,
				width: size,
				height: size,
				transform: `rotate(${rot}deg) scale(${popScale})`,
			}}
		>
			{EXPRS.map((e) => (
				<Img
					key={e}
					src={staticFile(`mascot/newt-${e}.svg`)}
					style={{position: 'absolute', left: 0, top: 0, width: '100%', height: '100%', opacity: e === cur.expr ? 1 : 0}}
				/>
			))}
		</div>
	);
};
