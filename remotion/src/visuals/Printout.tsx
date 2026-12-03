import React from 'react';
import {random} from 'remotion';
import {C, FONT, STAGE} from '../brand';
import {appear, bool, pop, str} from '../lib/anim';
import {Stamp} from '../components/Overlays';
import type {VisualProps} from './types';

// A redrawn computer printout (never the real photo, safety rule 11): columns of 1s and 2s
// with 6EQUJ5 running down one column, as Big Ear printed it.
const COLS = 9;
const X0 = 128;
const DX = 70;
const TARGET = 4; // column holding 6EQUJ5
const Y0 = 80;
const DY = 52;
const CODE = '6EQUJ5';

const DIGITS = Array.from({length: CODE.length}, (_, r) =>
	Array.from({length: COLS}, (_, c) => {
		const x = random(`pr${r}-${c}`);
		return x < 0.07 ? '' : x < 0.72 ? '1' : '2';
	}),
);

export const Printout: React.FC<VisualProps> = ({v, t, frame, fps}) => {
	const p = v.params;
	const ringT = v.times.ring ?? (bool(p, 'ring') ? v.start - 5 : undefined);
	const wowT = v.times.wow ?? (bool(p, 'wow') ? v.start - 5 : undefined);
	const ring = appear(t, ringT, 0.7);
	const wow = pop(frame, fps, wowT, 190, 12);
	const pulse = bool(p, 'glow') ? 0.28 + 0.12 * Math.sin(t * 4) : 0;
	const note = str(p, 'note');
	const noteA = note ? appear(t, v.times.note ?? v.start, 0.3) : 0;
	const tx = X0 + TARGET * DX;
	const holes = Array.from({length: 9}, (_, i) => 36 + i * 42);

	return (
		<>
			<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
				<rect x={40} y={14} width={736} height={372} rx={8} fill={C.printout} stroke={C.ink} strokeWidth={5} />
				{[0, 2, 4].map((r) => (
					<rect key={r} x={84} y={Y0 + r * DY - 34} width={648} height={DY} fill="#EEF1E6" />
				))}
				{holes.map((y) => (
					<React.Fragment key={y}>
						<circle cx={62} cy={y} r={7} fill={C.space} />
						<circle cx={754} cy={y} r={7} fill={C.space} />
					</React.Fragment>
				))}
				{pulse > 0 ? <rect x={tx - 30} y={Y0 - 44} width={60} height={DY * 6 + 8} rx={10} fill={C.beam} opacity={pulse} /> : null}
				{DIGITS.map((row, r) =>
					row.map((d, c) =>
						c === TARGET ? (
							<text key={`${r}-${c}`} x={tx} y={Y0 + r * DY} textAnchor="middle" fontFamily={FONT.display} fontWeight={800} fontSize={46} fill={C.ink}>
								{CODE[r]}
							</text>
						) : (
							<text key={`${r}-${c}`} x={X0 + c * DX} y={Y0 + r * DY} textAnchor="middle" fontFamily={FONT.body} fontWeight={700} fontSize={34} fill={C.dim}>
								{d}
							</text>
						),
					),
				)}
				{ring > 0 ? (
					<ellipse
						cx={tx}
						cy={Y0 + DY * 2.5 - 16}
						rx={48}
						ry={176}
						fill="none"
						stroke={C.red}
						strokeWidth={7}
						strokeLinecap="round"
						pathLength={1}
						strokeDasharray={1}
						strokeDashoffset={1 - ring}
						transform={`rotate(-4 ${tx} ${Y0 + DY * 2.5 - 16})`}
					/>
				) : null}
				{wow > 0 ? (
					<g transform={`translate(${tx + 190} ${150}) rotate(-10) scale(${wow})`}>
						<text x={0} y={0} textAnchor="middle" fontFamily={FONT.display} fontWeight={800} fontStyle="italic" fontSize={104} fill={C.red}>
							Wow!
						</text>
					</g>
				) : null}
			</svg>
			{note ? (
				<div
					style={{
						position: 'absolute',
						left: 0,
						width: STAGE.w,
						top: STAGE.h - 4,
						display: 'flex',
						justifyContent: 'flex-end',
						opacity: noteA,
						transform: `translateY(${(1 - noteA) * 10}px)`,
					}}
				>
					<div style={{background: C.ink, color: C.beam, fontFamily: FONT.body, fontWeight: 700, fontSize: 30, padding: '8px 18px', borderRadius: 10}}>{note}</div>
				</div>
			) : null}
			{str(p, 'stamp') ? <Stamp text={str(p, 'stamp') as string} at={v.times.stamp} x={560} y={260} rotate={-9} size={56} /> : null}
		</>
	);
};
