import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, easeOut, num, str} from '../lib/anim';
import {Stamp} from '../components/Overlays';
import type {VisualProps} from './types';

// A big statement or number. Params: kicker, text | countTo + suffix, sub (+ subAt), stamp (+ stampAt, stampX, stampY).
export const BigText: React.FC<VisualProps> = ({v, t}) => {
	const p = v.params;
	const kicker = str(p, 'kicker');
	const text = str(p, 'text');
	const countTo = num(p, 'countTo');
	const suffix = str(p, 'suffix') ?? '';
	const sub = str(p, 'sub');
	const a = v.start === 0 ? 1 : appear(t, v.start, 0.35);
	const subA = sub ? appear(t, v.times.sub ?? v.start + 0.3, 0.35) : 0;
	const count = countTo === undefined ? 0 : Math.round(countTo * easeOut((t - v.start) / 1.1));

	return (
		<>
			<div
				style={{
					position: 'absolute',
					left: 0,
					top: 0,
					width: STAGE.w,
					height: STAGE.h,
					display: 'flex',
					flexDirection: 'column',
					justifyContent: 'center',
					alignItems: 'center',
					textAlign: 'center',
					gap: 14,
				}}
			>
				{kicker ? <div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 30, letterSpacing: 4, color: C.glow, opacity: a}}>{kicker}</div> : null}
				{countTo !== undefined ? (
					<div style={{fontFamily: FONT.display, fontWeight: 800, color: C.white, lineHeight: 1, opacity: a}}>
						<span style={{fontSize: 210, color: C.beam}}>{count}</span>
						<span style={{fontSize: 76}}>{suffix}</span>
					</div>
				) : null}
				{text ? (
					<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 112, lineHeight: 1.02, color: C.white, opacity: a, transform: `scale(${0.9 + 0.1 * a})`, maxWidth: STAGE.w}}>{text}</div>
				) : null}
				{sub ? (
					<div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 38, lineHeight: 1.25, color: C.neutron, maxWidth: 760, opacity: subA, transform: `translateY(${(1 - subA) * 12}px)`}}>{sub}</div>
				) : null}
			</div>
			{str(p, 'stamp') ? <Stamp text={str(p, 'stamp') as string} at={v.times.stamp} x={num(p, 'stampX') ?? 430} y={num(p, 'stampY') ?? 175} rotate={-8} size={76} /> : null}
		</>
	);
};
