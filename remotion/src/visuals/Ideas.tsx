import React from 'react';
import {C, FONT} from '../brand';
import {appear, pop, str} from '../lib/anim';
import {Stamp} from '../components/Overlays';
import type {VisualProps} from './types';

// Both sides, no verdict (safety rule 3): a question, the honest answer, the leading ideas,
// and a "not confirmed" stamp. Params: title, answer (+answerAt), items[{text, at}], stamp (+stampAt).
export const Ideas: React.FC<VisualProps> = ({v, t, frame, fps}) => {
	const p = v.params;
	const items = (Array.isArray(p.items) ? p.items : []) as {text: string; t: number}[];
	const titleA = v.start === 0 ? 1 : appear(t, v.start, 0.3);
	const answerA = appear(t, v.times.answer, 0.3);
	return (
		<>
			<div style={{position: 'absolute', left: 0, top: 0, width: '100%'}}>
				<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 84, lineHeight: 1, color: C.white, opacity: titleA}}>{str(p, 'title')}</div>
				<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 52, color: C.beam, marginTop: 10, height: 64, opacity: answerA}}>{str(p, 'answer')}</div>
				<div style={{display: 'flex', flexDirection: 'column', gap: 16, marginTop: 18}}>
					{items.map((it, i) => {
						const k = pop(frame, fps, it.t, 180, 16);
						return (
							<div
								key={i}
								style={{
									display: 'flex',
									alignItems: 'center',
									gap: 18,
									padding: '14px 20px',
									borderRadius: 16,
									background: 'rgba(207, 227, 255, 0.12)',
									border: `3px solid rgba(156, 200, 255, 0.6)`,
									opacity: Math.min(1, k),
									transform: `translateX(${(1 - Math.min(1, k)) * -40}px)`,
								}}
							>
								<div style={{width: 48, height: 48, borderRadius: 24, background: C.forged, border: `4px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: FONT.display, fontWeight: 800, fontSize: 30, color: C.ink, flexShrink: 0}}>
									?
								</div>
								<div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 34, lineHeight: 1.15, color: C.white}}>{it.text}</div>
							</div>
						);
					})}
				</div>
			</div>
			{str(p, 'stamp') ? <Stamp text={str(p, 'stamp') as string} at={v.times.stamp} x={600} y={432} rotate={-6} size={52} /> : null}
		</>
	);
};
