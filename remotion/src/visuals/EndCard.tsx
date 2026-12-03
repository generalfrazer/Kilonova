import React from 'react';
import {C, FONT, NEWT_PLACES, STAGE} from '../brand';
import {appear} from '../lib/anim';
import type {VisualProps} from './types';

// Closing card: points to the full video (brief 3.2). Newt moves to centre stage
// (the newt track in short.json sets place "hero" on the same cue).
export const EndCard: React.FC<VisualProps> = ({v, t, data}) => {
	const a = appear(t, v.start, 0.4);
	const b = appear(t, v.start + 0.35, 0.4);
	const below = NEWT_PLACES.hero.cy + NEWT_PLACES.hero.size / 2 - STAGE.y + 26;
	return (
		<>
			<div style={{position: 'absolute', left: 0, top: -6, width: STAGE.w, textAlign: 'center', opacity: a, transform: `translateY(${(1 - a) * -14}px)`}}>
				<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 50, color: C.beam, letterSpacing: 1}}>FULL STORY ON THE CHANNEL</div>
			</div>
			<div style={{position: 'absolute', left: 0, top: below, width: STAGE.w, textAlign: 'center', opacity: b, transform: `translateY(${(1 - b) * 14}px)`}}>
				<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 46, lineHeight: 1.12, color: C.white}}>{data.fullVideo}</div>
				<div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 26, letterSpacing: 6, color: C.glow, marginTop: 12}}>KILONOVA</div>
			</div>
		</>
	);
};
