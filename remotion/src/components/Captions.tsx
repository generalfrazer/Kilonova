import React from 'react';
import {spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, CAPTION_BOX, FONT} from '../brand';
import type {CaptionPage} from '../lib/types';

// Ink outline around white letters so captions read on any background.
const OUTLINE = (() => {
	const r = 6;
	const parts: string[] = [];
	for (let a = 0; a < 16; a++) {
		const ang = (a / 16) * Math.PI * 2;
		parts.push(`${(Math.cos(ang) * r).toFixed(1)}px ${(Math.sin(ang) * r).toFixed(1)}px 0 ${C.ink}`);
	}
	parts.push(`0 10px 0 ${C.ink}`);
	return parts.join(', ');
})();

/** Burned-in captions (brief 3.2): a few words at a time, the spoken word in beam gold. */
export const Captions: React.FC<{pages: CaptionPage[]}> = ({pages}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const t = frame / fps;
	const page = pages.find((p) => t >= p.start && t < p.end);
	if (!page) return null;
	const k = spring({frame: frame - Math.round(page.start * fps), fps, config: {damping: 18, stiffness: 240}});
	const scale = 0.88 + 0.12 * k;
	return (
		<div
			style={{
				position: 'absolute',
				left: CAPTION_BOX.x,
				top: CAPTION_BOX.y,
				width: CAPTION_BOX.w,
				height: CAPTION_BOX.h,
				display: 'flex',
				alignItems: 'center',
				justifyContent: 'center',
			}}
		>
			<div
				style={{
					fontFamily: FONT.display,
					fontWeight: 800,
					fontSize: 74,
					lineHeight: 1.14,
					letterSpacing: -0.5,
					textAlign: 'center',
					textWrap: 'balance',
					color: C.white,
					textShadow: OUTLINE,
					transform: `scale(${scale})`,
				}}
			>
				{page.tokens.map((tk, i) => {
					const active = t >= tk.t - 0.03 && t < tk.e + 0.06;
					return (
						<span key={i} style={{color: active ? C.beam : C.white}}>
							{tk.text}
							{i < page.tokens.length - 1 ? ' ' : ''}
						</span>
					);
				})}
			</div>
		</div>
	);
};
