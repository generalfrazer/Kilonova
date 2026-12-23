import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, clamp01, str} from '../lib/anim';
import type {VisualProps} from './types';

// Bronze gears and dials, drawn from scratch from published tooth counts and geometry
// (not a copy of a photo or of any team's reconstruction).
//   gearwheel  the damaged 223-tooth gear. Cue: countAt (outline completes, number counts up). Params: label
//   eclipsedial a four-turn spiral of 223 months. Cues: marksAt (eclipse months), goAt (pointer moves). Param: note, noteAt
//   cycle      eclipse, 223 moons, eclipse. Cues: againAt, yearsAt
//   pinslot    a pin in a slot between two gears with different centers. Cues: pinAt, slotAt, centersAt, meterAt
//   moonpace   the Moon's uneven pace around Earth. Cue: slowAt. The effect is exaggerated and says so.

const BRONZE = '#C48A3A';
const BRIGHT = '#E3B25C';
const DEEP = '#4E3216';
const VERD = '#5E9C8B';
const RED = '#E4505A';
const TAU = Math.PI * 2;

const gearPath = (r: number, n: number, depth: number, from = 0, to = 1): string => {
	const pts: string[] = [];
	for (let k = Math.round(from * n); k < Math.round(to * n); k++) {
		for (const [f, q] of [[0, r - depth], [0.5, r]] as const) {
			const a = ((k + f) * TAU) / n;
			pts.push(`${(q * Math.cos(a)).toFixed(2)} ${(q * Math.sin(a)).toFixed(2)}`);
		}
	}
	return pts.length ? `M ${pts.join(' L ')}` : '';
};

const Svg: React.FC<{children: React.ReactNode}> = ({children}) => (
	<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
		{children}
	</svg>
);

const T: React.FC<{x: number; y: number; size: number; color?: string; a?: number; anchor?: 'start' | 'middle' | 'end'; children: React.ReactNode}> = ({x, y, size, color = C.white, a = 1, anchor = 'middle', children}) => (
	<text x={x} y={y} fontSize={size} fontFamily={FONT.display} fontWeight={800} fill={color} opacity={a} textAnchor={anchor}>
		{children}
	</text>
);

const DarkSun: React.FC<{x: number; y: number; r: number}> = ({x, y, r}) => (
	<g>
		<circle cx={x} cy={y} r={r * 1.5} fill="#FFF3CF" opacity={0.14} />
		<circle cx={x} cy={y} r={r * 1.24} fill="#FFF3CF" opacity={0.3} />
		<circle cx={x} cy={y} r={r} fill="#1A1C28" stroke="#FFF3CF" strokeWidth={5} />
	</g>
);

export const GearWheel: React.FC<VisualProps> = ({v, t}) => {
	const k = v.times.count === undefined ? 1 : appear(t, v.times.count, 1.6);
	const gone = 0.8;
	const [r, n, d] = [192, 223, 9];
	const seg = gearPath(r, n, d, 0, gone);
	const a = gone * TAU;
	const inner = 140;
	return (
		<>
			<Svg>
				<g transform={`translate(230 200) rotate(${-70 + t * 5})`}>
					<path d={`${seg} L ${inner * Math.cos(a)} ${inner * Math.sin(a)} A ${inner} ${inner} 0 1 0 ${inner} 0 Z`} fill={VERD} stroke={C.ink} strokeWidth={3} />
					{Array.from({length: 26}, (_, i) => {
						const q = 0.12 + ((i * 0.618) % 1) * (a - 0.24);
						const m = 158 + ((i * 7) % 17);
						return <circle key={i} cx={m * Math.cos(q)} cy={m * Math.sin(q)} r={4 + ((i * 5) % 8)} fill={i % 2 ? BRONZE : '#2F6459'} opacity={0.6} />;
					})}
					{k > 0 ? <path d={gearPath(r, n, d, gone, gone + (1 - gone) * k)} fill="none" stroke={C.beam} strokeWidth={4} /> : null}
				</g>
				<T x={640} y={225} size={170} color={C.beam} a={v.times.count === undefined ? 1 : clamp01(k * 4)}>
					{Math.round(223 * k)}
				</T>
				<T x={640} y={286} size={46} a={v.times.count === undefined ? 1 : clamp01(k * 4)}>
					{str(v.params, 'label') ?? 'teeth'}
				</T>
			</Svg>
		</>
	);
};

export const EclipseDial: React.FC<VisualProps> = ({v, t}) => {
	const [cx, cy, r0, r1, turns, n] = [230, 200, 66, 182, 4, 223];
	const at = (f: number) => {
		const a = Math.PI / 2 + f * turns * TAU;
		const r = r0 + (r1 - r0) * f;
		return {x: cx + r * Math.cos(a), y: cy + r * Math.sin(a), a};
	};
	const gap = (r1 - r0) / turns;
	const marks = appear(t, v.times.marks, 0.5);
	const go = v.times.go ?? v.start;
	const f = 0.04 + 0.9 * clamp01((t - go) / Math.max(4, v.end - go));
	const p = at(f);
	const line = Array.from({length: 289}, (_, i) => at(i / 288)).map((q) => `${q.x.toFixed(1)} ${q.y.toFixed(1)}`);
	const note = str(v.params, 'note');
	return (
		<Svg>
			<circle cx={cx} cy={cy} r={196} fill={BRIGHT} stroke={C.ink} strokeWidth={6} />
			<path d={`M ${line.join(' L ')}`} fill="none" stroke={DEEP} strokeWidth={3.5} />
			{Array.from({length: n}, (_, i) => {
				const q = at(i / n);
				return <line key={i} x1={q.x} y1={q.y} x2={q.x - gap * 0.4 * Math.cos(q.a)} y2={q.y - gap * 0.4 * Math.sin(q.a)} stroke={DEEP} strokeWidth={1.6} />;
			})}
			{Array.from({length: Math.floor(n / 6)}, (_, i) => {
				const q = at((i * 6 + 2.5) / n);
				return <circle key={i} cx={q.x - gap * 0.45 * Math.cos(q.a)} cy={q.y - gap * 0.45 * Math.sin(q.a)} r={7 * marks} fill={i % 2 ? '#1A1C28' : '#A33A22'} />;
			})}
			<line x1={cx} y1={cy} x2={p.x} y2={p.y} stroke={C.ink} strokeWidth={12} strokeLinecap="round" />
			<line x1={cx} y1={cy} x2={p.x} y2={p.y} stroke={RED} strokeWidth={6} strokeLinecap="round" />
			<circle cx={p.x} cy={p.y} r={11} fill={RED} stroke={C.ink} strokeWidth={4} />
			<circle cx={cx} cy={cy} r={13} fill={BRONZE} stroke={C.ink} strokeWidth={4} />
			<T x={630} y={150} size={92} color={C.beam}>223</T>
			<T x={630} y={206} size={44}>months, 1 spiral</T>
			{note ? <T x={630} y={300} size={38} color={C.glow} a={appear(t, v.times.note ?? v.times.marks, 0.35)}>{note}</T> : null}
		</Svg>
	);
};

export const Cycle: React.FC<VisualProps> = ({v, t}) => {
	const a = appear(t, v.times.again, 1.5);
	const b = appear(t, v.times.again === undefined ? undefined : v.times.again + 1.3, 0.4);
	const y = appear(t, v.times.years, 0.35);
	return (
		<Svg>
			<DarkSun x={100} y={190} r={62} />
			{Array.from({length: Math.floor(30 * a)}, (_, i) => (
				<circle key={i} cx={216 + i * 13.3} cy={190} r={i % 2 ? 5.5 : 4} fill={i % 2 ? '#E9EDF2' : '#7C86A8'} />
			))}
			{b > 0 ? <DarkSun x={716} y={190} r={62 * b} /> : null}
			<T x={408} y={118} size={40} a={a}>223 cycles of the Moon</T>
			<T x={408} y={330} size={50} color={C.beam} a={y}>A little over 18 years</T>
		</Svg>
	);
};

export const PinSlot: React.FC<VisualProps> = ({v, t}) => {
	const [x, y, e, d] = [220, 200, 42, 104];
	const a = 1.05 * t;
	const x2 = x + e;
	const [px, py] = [x + d * Math.cos(a), y + d * Math.sin(a)];
	const b = Math.atan2(py - y, px - x2);
	const rate = (d * (d - e * Math.cos(a))) / ((px - x2) ** 2 + (py - y) ** 2); // true speed of gear 2 relative to gear 1
	const u = clamp01((rate - 0.65) / 1.1);
	const on = (key: string, dur = 0.4) => (v.times[key] === undefined ? 1 : appear(t, v.times[key], dur));
	const [slot, pin, cen, meter] = [on('slot'), on('pin'), on('centers'), on('meter')];
	return (
		<Svg>
			<g transform={`translate(${x} ${y}) rotate(${(a * 360) / TAU})`}>
				<path d={`${gearPath(182, 50, 14)} Z`} fill={BRONZE} stroke={C.ink} strokeWidth={5} />
			</g>
			<g transform={`translate(${x2} ${y}) rotate(${(b * 360) / TAU})`} opacity={0.88 * slot}>
				<path d={`${gearPath(170, 50, 14)} Z M 60 -13 L 148 -13 A 13 13 0 0 1 148 13 L 60 13 A 13 13 0 0 1 60 -13 Z`} fill={VERD} fillRule="evenodd" stroke={C.ink} strokeWidth={5} />
			</g>
			<circle cx={px} cy={py} r={13 * pin} fill={RED} stroke={C.ink} strokeWidth={4} />
			{[[x, BRIGHT], [x2, '#CFF0E4']].map(([q, f], i) => (
				<circle key={i} cx={q as number} cy={y} r={9 * cen} fill={f as string} stroke={C.ink} strokeWidth={4} />
			))}
			<T x={640} y={66} size={46} color={RED} a={v.times.pin === undefined ? 0 : pin}>Pin</T>
			<T x={640} y={122} size={46} color="#9FD8C6" a={v.times.slot === undefined ? 0 : slot}>Slot</T>
			<T x={640} y={178} size={46} color={C.beam} a={v.times.centers === undefined ? 0 : cen}>Two centers</T>
			<g opacity={meter}>
				<rect x={490} y={240} width={300} height={44} rx={22} fill="#0A2B34" stroke={C.glow} strokeWidth={3} />
				<circle cx={516 + 248 * u} cy={262} r={18} fill={u > 0.4 ? C.beam : C.glow} />
				<T x={490} y={330} size={34} color={C.glow} anchor="start">Slower</T>
				<T x={790} y={330} size={34} color={C.beam} anchor="end">Faster</T>
			</g>
			<text x={640} y={384} fontSize={24} fontFamily={FONT.body} fontWeight={600} fill={C.neutron} opacity={slot} textAnchor="middle">offset exaggerated to show it</text>
		</Svg>
	);
};

export const MoonPace: React.FC<VisualProps> = ({v, t}) => {
	const pos = (m: number) => {
		let q = m;
		for (let i = 0; i < 7; i++) q = m + 0.5 * Math.sin(q);
		return {x: 390 + 270 * (Math.cos(q) - 0.02), y: 180 + 140 * Math.sin(q)};
	};
	const m = pos(t * 1.05 + 2.4);
	const s = v.times.slow === undefined ? 0 : appear(t, v.times.slow, 0.4);
	return (
		<Svg>
			<ellipse cx={385} cy={180} rx={270} ry={140} fill="none" stroke={C.glow} strokeWidth={3} opacity={0.4} />
			{Array.from({length: 24}, (_, i) => {
				const q = pos((i * TAU) / 24);
				return <circle key={i} cx={q.x} cy={q.y} r={6} fill={C.glow} opacity={0.8} />;
			})}
			<circle cx={520} cy={180} r={46} fill="#3F86B8" stroke={C.ink} strokeWidth={5} />
			<circle cx={506} cy={166} r={17} fill="#7DB07A" />
			<circle cx={534} cy={194} r={20} fill="#7DB07A" />
			<circle cx={m.x} cy={m.y} r={28} fill="#E9EDF2" stroke={C.ink} strokeWidth={5} />
			<circle cx={m.x - 8} cy={m.y - 6} r={7} fill="#C3CAD6" />
			<circle cx={m.x + 9} cy={m.y + 8} r={6} fill="#C3CAD6" />
			<T x={744} y={186} size={40} color={C.beam} a={s}>Faster</T>
			<T x={210} y={192} size={40} color={C.glow} a={s}>Slower</T>
			<text x={390} y={378} fontSize={24} fontFamily={FONT.body} fontWeight={600} fill={C.neutron} textAnchor="middle">exaggerated to show it</text>
		</Svg>
	);
};
