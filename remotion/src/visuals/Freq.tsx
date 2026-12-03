import React from 'react';
import {random} from 'remotion';
import {C, FONT, STAGE} from '../brand';
import {appear, bool, pop, str} from '../lib/anim';
import {Stamp} from '../components/Overlays';
import type {VisualProps} from './types';

// A radio "spectrum": background hiss along a frequency axis, the hydrogen line at 1420 MHz,
// the protected band around it, and the Wow! signal as one narrow spike right by the line.
// Params: band, bandLabel, spike, spikeLabel, notes[{text, at}]. Times: spike, hydrogen, noTransmit.
const AXIS_Y = 312;
const CX = 408;
const BAND = 104; // half-width of the protected band

export const Freq: React.FC<VisualProps> = ({v, t, frame, fps}) => {
	const p = v.params;
	const enterA = v.start === 0 ? 1 : appear(t, v.start, 0.35); // frame 0 is the hook: no fade-in
	const bandOn = bool(p, 'band');
	const spikeT = v.times.spike ?? (bool(p, 'spike') ? v.start - 5 : undefined);
	const spike = appear(t, spikeT, 0.25);
	const hyd = appear(t, v.times.hydrogen, 0.4);
	const notes = (Array.isArray(p.notes) ? p.notes : []) as {text: string; t: number}[];
	const tick = Math.floor(frame / 3);

	const noise: string[] = [];
	for (let x = 20; x <= STAGE.w - 20; x += 7) {
		const quiet = Math.abs(x - CX) < BAND ? 0.45 : 1; // the protected band is quieter
		const y = AXIS_Y - 3 - random(`n${x}-${tick}`) * 24 * quiet;
		noise.push(`${x},${y.toFixed(1)}`);
	}
	const sx = CX + 26; // the spike sits right by the hydrogen line
	const sh = 236 * spike;

	return (
		<>
			<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: enterA}}>
				{bandOn ? (
					<g>
						<rect x={CX - BAND} y={58} width={BAND * 2} height={AXIS_Y - 58} rx={10} fill={C.glow} opacity={0.2} />
						<rect x={CX - BAND} y={58} width={BAND * 2} height={AXIS_Y - 58} rx={10} fill="none" stroke={C.glow} strokeWidth={3} strokeDasharray="10 8" />
						<text x={CX} y={38} textAnchor="middle" fontFamily={FONT.display} fontWeight={800} fontSize={38} fill={C.neutron}>
							{str(p, 'bandLabel') ?? 'Kept quiet for radio astronomy'}
						</text>
					</g>
				) : null}
				<polyline points={noise.join(' ')} fill="none" stroke={C.glow} strokeWidth={3} opacity={0.85} strokeLinejoin="round" />
				<line x1={14} y1={AXIS_Y} x2={STAGE.w - 14} y2={AXIS_Y} stroke={C.neutron} strokeWidth={4} />
				{Array.from({length: 15}, (_, i) => 30 + i * 54).map((x) => (
					<line key={x} x1={x} y1={AXIS_Y} x2={x} y2={AXIS_Y + 12} stroke={C.neutron} strokeWidth={3} />
				))}
				<line x1={CX} y1={AXIS_Y} x2={CX} y2={AXIS_Y + 24} stroke={C.beam} strokeWidth={5} />
				<text x={CX} y={AXIS_Y + 74} textAnchor="middle" fontFamily={FONT.display} fontWeight={800} fontSize={52} fill={C.white}>
					1,420 MHz
				</text>
				{hyd > 0 ? (
					<g opacity={hyd}>
						<line x1={CX} y1={AXIS_Y} x2={CX} y2={AXIS_Y - 230 * hyd} stroke={C.beam} strokeWidth={5} strokeDasharray="12 9" />
						<text x={CX - 18} y={112} textAnchor="end" fontFamily={FONT.body} fontWeight={700} fontSize={32} fill={C.beam}>
							Hydrogen
						</text>
					</g>
				) : null}
				{spike > 0 ? (
					<g>
						<path d={`M ${sx - 26} ${AXIS_Y} L ${sx} ${AXIS_Y - sh} L ${sx + 26} ${AXIS_Y} Z`} fill={C.beam} opacity={0.3} />
						<path d={`M ${sx - 11} ${AXIS_Y} L ${sx} ${AXIS_Y - sh} L ${sx + 11} ${AXIS_Y} Z`} fill={C.beam} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
						{str(p, 'spikeLabel') ? (
							<text x={sx + 30} y={AXIS_Y - 200} fontFamily={FONT.display} fontWeight={800} fontSize={44} fill={C.beam} opacity={spike}>
								{str(p, 'spikeLabel')}
							</text>
						) : null}
					</g>
				) : null}
			</svg>
			{notes.map((n, i) => {
				const k = pop(frame, fps, n.t);
				return (
					<div
						key={i}
						style={{
							position: 'absolute',
							left: 0,
							top: 74 + i * 64,
							transform: `scale(${k})`,
							transformOrigin: 'left center',
							background: C.neutron,
							color: C.ink,
							fontFamily: FONT.body,
							fontWeight: 700,
							fontSize: 32,
							padding: '6px 14px',
							borderRadius: 10,
							border: `3px solid ${C.ink}`,
							whiteSpace: 'nowrap',
						}}
					>
						{n.text}
					</div>
				);
			})}
			<Stamp text="No transmitting" at={v.times.noTransmit} x={660} y={236} rotate={-7} size={40} />
		</>
	);
};
