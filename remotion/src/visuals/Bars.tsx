import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, num, str} from '../lib/anim';
import type {VisualProps} from './types';

// Bar chart of real values only (e.g. 6EQUJ5 = 6, 14, 26, 30, 19, 5; F10).
// Times: highlight (one bar turns beam gold), baseline (dashed "background" line), note.
export const Bars: React.FC<VisualProps> = ({v, t}) => {
	const p = v.params;
	const values = (Array.isArray(p.values) ? p.values : []) as number[];
	const labels = (Array.isArray(p.labels) ? p.labels : values.map(String)) as string[];
	const hiIdx = num(p, 'highlight');
	const hi = appear(t, v.times.highlight, 0.3);
	const base = appear(t, v.times.baseline, 0.4);
	const note = str(p, 'note');
	const noteA = note ? appear(t, v.times.note ?? v.start, 0.3) : 0;

	const max = Math.max(1, ...values);
	const baseY = 318;
	const maxH = 214;
	const bw = 92;
	const gap = 28;
	const x0 = (STAGE.w - (values.length * bw + (values.length - 1) * gap)) / 2;
	const yOf = (val: number) => baseY - (val / max) * maxH;

	return (
		<>
			<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
				<line x1={x0 - 30} y1={baseY} x2={STAGE.w - x0 + 30} y2={baseY} stroke={C.glow} strokeWidth={3} />
				{values.map((val, i) => {
					const g = appear(t, v.start + 0.15 + i * 0.12, 0.45);
					const h = (val / max) * maxH * g;
					const x = x0 + i * (bw + gap);
					const isHi = hiIdx === i && hi > 0;
					return (
						<g key={i}>
							{isHi ? <rect x={x - 12} y={baseY - h - 12} width={bw + 24} height={h + 12} rx={16} fill={C.beam} opacity={0.35 * hi} /> : null}
							<rect x={x} y={baseY - h} width={bw} height={h} rx={10} fill={isHi ? C.beam : C.forged} stroke={C.ink} strokeWidth={4} />
							<text x={x + bw / 2} y={baseY - h - 12} textAnchor="middle" fontFamily={FONT.body} fontWeight={700} fontSize={30} fill={C.white} opacity={g > 0.95 ? 1 : 0}>
								{val}
							</text>
							<text x={x + bw / 2} y={baseY + 52} textAnchor="middle" fontFamily={FONT.display} fontWeight={800} fontSize={46} fill={isHi ? C.beam : C.white}>
								{labels[i]}
							</text>
						</g>
					);
				})}
				{base > 0 ? (
					<g opacity={base}>
						<rect x={x0 - 30} y={yOf(2)} width={(STAGE.w - 2 * x0 + 60) * base} height={baseY - yOf(2)} fill={C.neutron} opacity={0.35} />
						<line x1={x0 - 30} y1={yOf(2)} x2={x0 - 30 + (STAGE.w - 2 * x0 + 60) * base} y2={yOf(2)} stroke={C.neutron} strokeWidth={4} strokeDasharray="12 9" />
						<line x1={0} y1={66} x2={44} y2={66} stroke={C.neutron} strokeWidth={4} strokeDasharray="12 9" />
						<text x={56} y={75} fontFamily={FONT.body} fontWeight={600} fontSize={26} fill={C.neutron}>
							usual hiss: 1s and 2s
						</text>
					</g>
				) : null}
			</svg>
			{note ? (
				<div style={{position: 'absolute', left: 0, top: 0, width: STAGE.w, display: 'flex', justifyContent: 'center', opacity: noteA}}>
					<div style={{fontFamily: FONT.body, fontWeight: 700, fontSize: 30, color: C.ink, background: C.neutron, padding: '6px 16px', borderRadius: 10}}>{note}</div>
				</div>
			) : null}
		</>
	);
};
