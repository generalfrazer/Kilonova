import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, pop, str} from '../lib/anim';
import {Stamp} from '../components/Overlays';
import type {VisualProps} from './types';

// Big Ear, drawn simply from its known layout (a Kraus-type radio telescope): a tilting flat
// reflector, a long flat ground plane and a fixed curved reflector, with feed horns between.
// Times: gone (structures fade), flag (golf flag), houses (new homes), note, stamp.
export const Telescope: React.FC<VisualProps> = ({v, t, frame, fps}) => {
	const p = v.params;
	const gone = appear(t, v.times.gone, 0.9);
	const flag = pop(frame, fps, v.times.flag);
	const houses = [0, 1, 2].map((i) => pop(frame, fps, v.times.houses === undefined ? undefined : v.times.houses + i * 0.12));
	const label = str(p, 'label');
	const note = str(p, 'note');
	const noteA = note ? appear(t, v.times.note ?? v.start, 0.3) : 0;
	const structOpacity = 1 - 0.82 * gone;
	const dash = gone > 0.01 ? '10 9' : undefined;
	const ground = gone > 0 ? mix('#1A2440', '#3E7A4C', gone) : '#1A2440';

	return (
		<>
			{label ? (
				<div style={{position: 'absolute', left: 0, top: 0, fontFamily: FONT.body, fontWeight: 600, fontSize: 28, letterSpacing: 3, color: C.glow}}>{label}</div>
			) : null}
			<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
				<rect x={0} y={330} width={STAGE.w} height={58} rx={12} fill={ground} />
				<line x1={0} y1={330} x2={STAGE.w} y2={330} stroke={gone > 0.5 ? '#5FA36E' : C.glow} strokeWidth={3} opacity={0.7} />
				<g opacity={structOpacity} strokeDasharray={dash}>
					{/* ground plane: a long flat metal surface between the two reflectors */}
					<polygon points="130,330 652,330 616,268 166,268" fill={C.glow} stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
					{[0.25, 0.5, 0.75].map((k) => (
						<line key={k} x1={130 + (166 - 130) * k} y1={330 - 62 * k} x2={652 - (652 - 616) * k} y2={330 - 62 * k} stroke={C.ink} strokeWidth={2} opacity={0.5} />
					))}
					{[0.2, 0.4, 0.6, 0.8].map((k) => (
						<line key={`v${k}`} x1={130 + 522 * k} y1={330} x2={166 + 450 * k} y2={268} stroke={C.ink} strokeWidth={2} opacity={0.5} />
					))}
					{/* flat reflector (it tilted to choose how high in the sky to listen) */}
					<polygon points="84,332 132,332 232,76 184,76" fill={C.neutron} stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
					{[0.2, 0.4, 0.6, 0.8].map((k) => (
						<line key={k} x1={84 + 100 * k} y1={332 - 256 * k} x2={132 + 100 * k} y2={332 - 256 * k} stroke={C.ink} strokeWidth={3} />
					))}
					{/* curved (paraboloid) reflector */}
					<path d="M 646 332 Q 712 236 694 70 L 750 70 Q 772 236 706 332 Z" fill={C.neutron} stroke={C.ink} strokeWidth={5} strokeLinejoin="round" />
					{/* feed horns */}
					<polygon points="508,270 540,270 532,232 516,232" fill={C.forged} stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
					<polygon points="554,270 586,270 578,232 562,232" fill={C.forged} stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
				</g>
				{flag > 0 ? (
					<g transform={`translate(400 330) scale(${flag})`}>
						<ellipse cx={0} cy={4} rx={26} ry={7} fill={C.ink} opacity={0.6} />
						<line x1={0} y1={0} x2={0} y2={-150} stroke={C.white} strokeWidth={6} strokeLinecap="round" />
						<polygon points="3,-150 78,-128 3,-106" fill={C.forged} stroke={C.ink} strokeWidth={4} />
					</g>
				) : null}
				{houses.map((h, i) =>
					h > 0 ? (
						<g key={i} transform={`translate(${560 + i * 82} 330) scale(${h})`}>
							<rect x={-30} y={-52} width={60} height={52} fill={C.paper} stroke={C.ink} strokeWidth={4} />
							<polygon points="-38,-52 0,-86 38,-52" fill={C.red} stroke={C.ink} strokeWidth={4} />
							<rect x={-9} y={-28} width={18} height={28} fill={C.ink} />
						</g>
					) : null,
				)}
			</svg>
			{note ? (
				<div style={{position: 'absolute', left: 0, width: STAGE.w, top: 42, display: 'flex', justifyContent: 'flex-start', opacity: noteA}}>
					<div style={{background: C.beam, color: C.ink, fontFamily: FONT.display, fontWeight: 800, fontSize: 38, padding: '8px 18px', borderRadius: 10, transform: `translateY(${(1 - noteA) * 10}px)`}}>{note}</div>
				</div>
			) : null}
			{str(p, 'stamp') ? <Stamp text={str(p, 'stamp') as string} at={v.times.stamp} x={408} y={190} rotate={-7} size={70} /> : null}
		</>
	);
};

function mix(a: string, b: string, k: number): string {
	const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
	const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
	return `rgb(${pa.map((x, i) => Math.round(x + (pb[i] - x) * k)).join(',')})`;
}
