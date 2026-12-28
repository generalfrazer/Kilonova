import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, clamp01, easeOut, num, str} from '../lib/anim';
import type {VisualProps} from './types';

// Video tapes and recorders, drawn from scratch from published measurements and production figures.
// Betamax is always orange and VHS is always teal. Names are plain lettering, never logos.
//   cassettes  both tapes at true relative size. Cues: betaAt, vhsAt (hours pop in), beta2At (Betamax goes to 2 hours)
//   tapereel   tape moving between two reels. Cue: halfAt (half speed)
//   tapehours  recording-time bars. Param: steps [{who, hours, at}] (start values: beta0, vhs0)
//   tapeyears  Betamax machines per year, 1975-1984. Cues: vhsAt (adds VHS on the same scale), bestAt
//   tapeshare  share of the two formats. Param: items [{year, beta, at}]
//   tapeshelf  a rental shelf filling with VHS. Cue: fillAt. Params: from, to (Betamax share, 0-1)
//   taperatio  300 VHS machines for one Betamax. Cue: fillAt

const BETA = '#E07A35';
const VHS = '#2F9C95';
const BETA_L = '#FFB36B';
const VHS_L = '#7FE0D8';
const SHELL = '#2A2C36';
const YEARS: [number, number, number][] = [
	[1975, 20, 0], [1976, 175, 110], [1977, 424, 339], [1978, 594, 878], [1979, 851, 1336],
	[1980, 1489, 2922], [1981, 3020, 6478], [1982, 3717, 9417], [1983, 4572, 13645], [1984, 6042, 23464],
];

type Item = {t?: number; at?: string} & Record<string, unknown>;
const items = (v: VisualProps['v'], key: string): Item[] => (Array.isArray(v.params[key]) ? (v.params[key] as Item[]) : []);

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

const Cassette: React.FC<{x: number; y: number; s: number; who: 'beta' | 'vhs'; t: number}> = ({x, y, s, who, t}) => {
	const [w, h] = who === 'beta' ? [15.6, 9.6] : [18.7, 10.2];
	const hubs = who === 'beta' ? [-3.2, 3.2] : [-4.7, 4.7];
	return (
		<g transform={`translate(${x} ${y}) scale(${s})`}>
			<rect x={-w / 2} y={-h / 2} width={w} height={h} rx={0.5} fill={SHELL} stroke={C.neutron} strokeWidth={0.2} />
			{who === 'beta' ? <rect x={-5.4} y={-3.6} width={10.8} height={2.9} rx={0.4} fill="#11131A" stroke={C.ink} strokeWidth={0.2} /> : hubs.map((q) => <rect key={q} x={q - 2.6} y={-3.7} width={5.2} height={2.9} rx={0.4} fill="#11131A" stroke={C.ink} strokeWidth={0.2} />)}
			{hubs.map((q) => (
				<g key={q} transform={`translate(${q} -2.2) rotate(${t * 70})`}>
					<circle r={1.1} fill="#F4F1E6" />
					{[0, 120, 240].map((a) => <line key={a} x1={0} y1={0} x2={0.9} y2={0} transform={`rotate(${a})`} stroke={C.ink} strokeWidth={0.28} />)}
				</g>
			))}
			<rect x={-w / 2 + 0.9} y={0} width={w - 1.8} height={h / 2 - 0.8} rx={0.3} fill={who === 'beta' ? BETA : VHS} />
			<text x={0} y={2.9} fontSize={who === 'beta' ? 2.3 : 2.9} fontFamily={FONT.display} fontWeight={800} fill={C.white} textAnchor="middle">
				{who === 'beta' ? 'BETAMAX' : 'VHS'}
			</text>
		</g>
	);
};

export const Cassettes: React.FC<VisualProps> = ({v, t}) => {
	const a = v.times.beta === undefined ? 0 : appear(t, v.times.beta, 0.3);
	const b = v.times.vhs === undefined ? 0 : appear(t, v.times.vhs, 0.3);
	const two = appear(t, v.times.beta2, 0.3) > 0.3;
	return (
		<Svg>
			<Cassette x={196} y={130} s={21} who="beta" t={t} />
			<Cassette x={610} y={130} s={21} who="vhs" t={t} />
			<T x={196} y={350} size={84} color={BETA_L} a={a}>{two ? '2 hours' : '1 hour'}</T>
			<T x={610} y={350} size={84} color={VHS_L} a={b}>2 hours</T>
		</Svg>
	);
};

export const TapeReel: React.FC<VisualProps> = ({v, t}) => {
	const half = v.times.half ?? Infinity;
	const ph = Math.min(t, half) - v.start + Math.max(0, t - half) / 2;
	const k = t < half ? 0 : appear(t, v.times.half, 0.3);
	const f = clamp01(0.2 + ph * 0.05);
	const reel = (x: number, q: number) => (
		<g>
			<circle cx={x} cy={140} r={56 + 74 * Math.sqrt(q)} fill="#5A3A2A" stroke={C.neutron} strokeWidth={4} />
			<g transform={`translate(${x} 140) rotate(${ph * 110})`}>
				<circle r={42} fill="#F4F1E6" stroke={C.ink} strokeWidth={4} />
				{[0, 120, 240].map((a) => <line key={a} x1={0} y1={0} x2={32} y2={0} transform={`rotate(${a})`} stroke={C.ink} strokeWidth={11} />)}
			</g>
		</g>
	);
	return (
		<Svg>
			<rect x={90} y={286} width={636} height={36} fill="#7A4E38" stroke={C.neutron} strokeWidth={3} />
			{Array.from({length: 13}, (_, i) => {
				const x = (i * 52 + ph * 130) % 676;
				return x < 630 ? <line key={i} x1={92 + x} x2={92 + x} y1={292} y2={316} stroke="#E6BFA4" strokeWidth={5} /> : null;
			})}
			{reel(200, 1 - f)}
			{reel(616, f)}
			<T x={408} y={388} size={54} color={C.beam} a={k}>Half the speed, twice the time</T>
			<T x={408} y={388} size={54} a={1 - k}>Full speed</T>
		</Svg>
	);
};

export const TapeHours: React.FC<VisualProps> = ({v, t}) => {
	const w = 88;
	const x0 = 200;
	const val = (who: string, start: number) => items(v, 'steps').filter((d) => d.who === who).reduce((q, d) => q + ((d.hours as number) - q) * easeOut((t - (d.t ?? Infinity)) / 0.5), start);
	const row = (who: 'beta' | 'vhs', y: number, h: number) => (
		<g>
			<T x={182} y={y + 14} size={40} color={who === 'beta' ? BETA_L : VHS_L} anchor="end">{who === 'beta' ? 'Betamax' : 'VHS'}</T>
			<rect x={x0} y={y - 48} width={h * w} height={96} rx={10} fill={who === 'beta' ? BETA : VHS} stroke={C.ink} strokeWidth={4} />
			<T x={x0 + 18} y={y + 20} size={56} anchor="start">{`${Math.round(h * 2) / 2} h`}</T>
		</g>
	);
	return (
		<Svg>
			{Array.from({length: 7}, (_, i) => <line key={i} x1={x0 + i * w} x2={x0 + i * w} y1={20} y2={330} stroke={C.neutron} strokeWidth={i ? 2 : 5} opacity={i ? 0.35 : 1} />)}
			{row('beta', 100, val('beta', num(v.params, 'beta0') ?? 2))}
			{row('vhs', 240, val('vhs', num(v.params, 'vhs0') ?? 2))}
			<T x={x0 + 3 * w} y={384} size={36} color={C.neutron}>Hours on one tape</T>
		</Svg>
	);
};

export const TapeYears: React.FC<VisualProps> = ({v, t}) => {
	const k = appear(t, v.times.vhs, 1);
	const best = appear(t, v.times.best, 0.3);
	const top = 6800 + (25500 - 6800) * k;
	const base = 330;
	const H = 270;
	const step = STAGE.w / YEARS.length;
	return (
		<Svg>
			<line x1={0} x2={STAGE.w} y1={base} y2={base} stroke={C.neutron} strokeWidth={4} />
			{YEARS.map(([y, b, a], i) => {
				const u = v.start === 0 ? 1 : easeOut((t - v.start - i * 0.09) / 0.4);
				const x = (i + 0.5) * step;
				const hb = (H * b * u) / top;
				const ha = ((H * a) / top) * k;
				return (
					<g key={y}>
						<rect x={x - 26 - 6 * k} y={base - hb} width={52 - 20 * k} height={hb} fill={BETA} stroke={C.ink} strokeWidth={3} />
						{k > 0 ? <rect x={x + 2} y={base - ha} width={32} height={ha} fill={VHS} stroke={C.ink} strokeWidth={3} /> : null}
						<T x={x} y={base + 44} size={30}>{`’${String(y).slice(2)}`}</T>
					</g>
				);
			})}
			<T x={0} y={60} size={46} color={BETA_L} anchor="start" a={v.times.best === undefined ? 1 : best}>{str(v.params, 'text') ?? '6 million Betamax'}</T>
			<T x={0} y={116} size={46} color={VHS_L} anchor="start" a={k}>{str(v.params, 'text2') ?? '23 million VHS'}</T>
		</Svg>
	);
};

export const TapeShare: React.FC<VisualProps> = ({v, t}) => {
	const list = items(v, 'items');
	return (
		<Svg>
			{list.map((d, i) => {
				const u = easeOut((t - (d.t ?? v.start)) / 0.45);
				const b = d.beta as number;
				const y = 30 + i * 180;
				return (
					<g key={i} opacity={clamp01(u * 2)}>
						<T x={0} y={y + 86} size={56} anchor="start">{String(d.year)}</T>
						<rect x={170} y={y} width={640 * u} height={120} rx={8} fill={VHS} stroke={C.ink} strokeWidth={4} />
						<rect x={170} y={y} width={6.4 * b * u} height={120} rx={8} fill={BETA} stroke={C.ink} strokeWidth={4} />
						<T x={170 + 3.2 * b} y={y + 80} size={54}>{`${b}%`}</T>
						<T x={170 + 6.4 * b + 3.2 * (100 - b)} y={y + 80} size={54}>{`${100 - b}%`}</T>
					</g>
				);
			})}
			<T x={300} y={394} size={38} color={BETA_L}>Betamax</T>
			<T x={680} y={394} size={38} color={VHS_L}>VHS</T>
		</Svg>
	);
};

export const TapeShelf: React.FC<VisualProps> = ({v, t}) => {
	const [cols, rows] = [18, 3];
	const from = num(v.params, 'from') ?? 0.4;
	const to = num(v.params, 'to') ?? 0.05;
	const b = from + (to - from) * easeOut((t - (v.times.fill ?? v.start)) / 2.2);
	return (
		<Svg>
			<rect x={0} y={0} width={STAGE.w} height={392} rx={8} fill="#6B3F22" stroke={C.ink} strokeWidth={5} />
			{Array.from({length: cols * rows}, (_, i) => {
				const x = 18 + (i % cols) * 43.4;
				const y = 14 + Math.floor(i / cols) * 124;
				const isBeta = ((i * 23) % (cols * rows)) / (cols * rows) < b;
				return (
					<g key={i}>
						<rect x={x} y={y + (isBeta ? 8 : 0)} width={36} height={isBeta ? 98 : 106} rx={3} fill={isBeta ? BETA : VHS} stroke={C.ink} strokeWidth={3} />
						<rect x={x + 7} y={y + 20} width={22} height={38} fill={C.paper} />
					</g>
				);
			})}
			{[0, 1, 2].map((r) => <rect key={r} x={4} y={120 + r * 124} width={STAGE.w - 8} height={12} fill="#9A5F35" />)}
		</Svg>
	);
};

export const TapeRatio: React.FC<VisualProps> = ({v, t}) => {
	const k = easeOut((t - (v.times.fill ?? v.start)) / 1.6);
	const n = Math.round(300 * k);
	return (
		<Svg>
			<Cassette x={124} y={130} s={14} who="beta" t={t} />
			<T x={124} y={300} size={84} color={BETA_L}>1</T>
			{Array.from({length: n}, (_, i) => <rect key={i} x={272 + (i % 25) * 21.8} y={34 + Math.floor(i / 25) * 17} width={17} height={12} rx={2} fill={VHS} />)}
			<T x={544} y={300} size={84} color={VHS_L} a={k}>{n >= 300 ? 'about 300' : String(n)}</T>
			<T x={408} y={376} size={40} color={C.neutron}>Machines made, 1988</T>
		</Svg>
	);
};
