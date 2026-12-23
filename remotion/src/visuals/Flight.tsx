import React from 'react';
import {C, FONT, STAGE} from '../brand';
import {appear, clamp01, easeOut, str} from '../lib/anim';
import type {VisualProps} from './types';

// Flight visuals: an original white delta-wing jet (no livery, no logos) and the physics around it.
//   jet    side view. Cues: hotAt (skin heats up), stretchAt (grows; exaggerated on purpose),
//          noseUpAt, seeAt (sight line blocked), droopAt. Params: craft "x59", hotText, stretchText, label
//   boom   real wave geometry, plus houses. Cues: superAt (passes the speed of sound)
//   carpet the boom's path over land, seen from above. Cue: widthAt. Param: widthText
//   ocean  North Atlantic map. Cues: banAt (shades the US), routeAt. Params: banText

const BODY = '#F4F6FA';
const SHADE = '#C9D2E0';
const mix = (a: number, b: number, k: number) => a + (b - a) * k;

export const JetSide: React.FC<{x: number; y: number; s: number; pitch?: number; droop?: number; stretch?: number; heat?: number}> = ({x, y, s, pitch = 0, droop = 0, stretch = 1, heat = 0}) => {
	const w = 5 / s;
	const body = 'M -520 -20 C -300 -34 -60 -38 240 -38 C 282 -38 300 -34 318 -28 L 318 24 C -200 26 -330 22 -520 -20 Z';
	const nose = 'M 314 -29 C 380 -18 460 -2 530 9 C 460 18 390 23 314 24 Z';
	const line = {stroke: C.ink, strokeWidth: w, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const};
	return (
		<g transform={`translate(${x} ${y}) rotate(${-pitch}) scale(${s * stretch} ${s})`}>
			<defs>
				<linearGradient id="skin" gradientUnits="userSpaceOnUse" x1={530} y1={0} x2={-520} y2={0}>
					<stop offset="0" stopColor="#D7263D" stopOpacity={0.92 * heat} />
					<stop offset="0.22" stopColor="#F0803C" stopOpacity={0.82 * heat} />
					<stop offset="0.6" stopColor={C.beam} stopOpacity={0.65 * heat} />
					<stop offset="1" stopColor={C.beam} stopOpacity={0.27 * heat} />
				</linearGradient>
			</defs>
			<path d="M -270 -32 C -330 -60 -400 -140 -432 -168 L -486 -168 L -498 -24 Z" fill={BODY} {...line} />
			{[-330, -215].map((ex) => (
				<rect key={ex} x={ex} y={24} width={100} height={38} rx={6} fill={SHADE} {...line} />
			))}
			<path d={body} fill={BODY} {...line} />
			<path d={body} fill="url(#skin)" />
			<g transform={`rotate(${12.5 * droop} 318 -4)`}>
				<path d={nose} fill={BODY} {...line} />
				<path d={nose} fill="url(#skin)" />
			</g>
			<path d="M 268 -37 L 292 -35 L 312 -27 L 312 -16 L 274 -16 Z" fill="#27324A" />
			{Array.from({length: 24}, (_, i) => (
				<circle key={i} cx={-300 + i * 22} cy={-16} r={4.5} fill="#5B667A" />
			))}
			<path d="M 214 14 C 40 10 -180 14 -392 30 L -404 40 C -180 42 40 32 214 14 Z" fill="#DDE4EE" {...line} />
		</g>
	);
};

const X59: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => {
	const line = {stroke: C.ink, strokeWidth: 5 / s, strokeLinejoin: 'round' as const};
	return (
		<g transform={`translate(${x} ${y}) rotate(-3) scale(${s})`}>
			<path d="M -300 -30 L -390 -150 L -450 -150 L -452 -26 Z" fill={BODY} {...line} />
			<rect x={-462} y={-162} width={92} height={16} rx={5} fill={SHADE} {...line} />
			<path d="M -470 -42 C -300 -76 -160 -66 -60 -40 C 120 -22 360 -6 620 8 C 360 18 100 24 -120 26 C -300 28 -420 20 -470 8 Z" fill={BODY} {...line} />
			<path d="M -120 -56 C -88 -52 -60 -44 -40 -36 L -104 -36 Z" fill="#27324A" />
			<path d="M 20 12 C -150 10 -290 14 -400 26 L -400 36 C -240 38 -80 30 20 12 Z" fill="#DDE4EE" {...line} />
		</g>
	);
};

export const JetTop: React.FC<{x: number; y: number; s: number; rot?: number}> = ({x, y, s, rot = 0}) => {
	const line = {stroke: C.ink, strokeWidth: 4 / s, strokeLinejoin: 'round' as const};
	return (
		<g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
			<path d="M 300 -20 C 190 -34 120 -52 20 -96 C -90 -146 -190 -216 -268 -262 L -330 -262 L -380 -40 L -380 40 L -330 262 L -268 262 C -190 216 -90 146 20 96 C 120 52 190 34 300 20 Z" fill={SHADE} {...line} />
			<path d="M 530 0 C 430 -18 360 -25 260 -27 L -300 -27 C -400 -22 -470 -10 -525 0 C -470 10 -400 22 -300 27 L 260 27 C 360 25 430 18 530 0 Z" fill={BODY} {...line} />
		</g>
	);
};

const Frame: React.FC<{children: React.ReactNode; clip?: boolean}> = ({children, clip}) => (
	<svg width={STAGE.w} height={STAGE.h} viewBox={`0 0 ${STAGE.w} ${STAGE.h}`} style={{position: 'absolute', left: 0, top: 0, overflow: clip ? 'hidden' : 'visible', borderRadius: clip ? 22 : 0}}>
		{children}
	</svg>
);

const Pill: React.FC<{text: string; a: number; x?: number; y: number; right?: boolean}> = ({text, a, x = 0, y, right}) => (
	<div style={{position: 'absolute', [right ? 'right' : 'left']: x, top: y, opacity: a, transform: `translateY(${(1 - a) * 10}px)`, background: C.beam, color: C.ink, fontFamily: FONT.display, fontWeight: 800, fontSize: 40, padding: '8px 18px', borderRadius: 10}}>
		{text}
	</div>
);

export const Jet: React.FC<VisualProps> = ({v, t}) => {
	const p = v.params;
	const T = v.times;
	const x59 = str(p, 'craft') === 'x59';
	const heat = T.hot === undefined ? 0 : appear(t, T.hot, 1.2);
	const st = T.stretch === undefined ? 0 : appear(t, T.stretch, 1.4);
	const up = appear(t, T.noseUp, 0.8);
	const see = appear(t, T.see, 0.4);
	const droop = appear(t, T.droop, 0.8);
	const label = str(p, 'label');
	const runway = T.noseUp !== undefined;
	const y = (runway ? 190 : 215) + 5 * Math.sin(t * 1.5);
	const x = runway ? 380 : 400;
	const s = runway ? 0.74 : 0.7;
	const stretch = 1 + 0.09 * st;
	const pitch = runway ? 10 * up : 2 * (1 - (T.stretch === undefined ? 0 : appear(t, T.stretch - 0.4, 0.4)));
	// cockpit position, and a point on the runway to look at
	const a = (-pitch * Math.PI) / 180;
	const cx = x + (308 * Math.cos(a) + 24 * Math.sin(a)) * s;
	const cy = y + (308 * Math.sin(a) - 24 * Math.cos(a)) * s;
	const clear = droop > 0.7;
	const k = clear ? 1 : 0.42;
	const ex = mix(cx, 790, k * see);
	const ey = mix(cy, 376, k * see);
	const x0 = x - 520 * s * stretch;
	const x1 = x + 530 * s * stretch;
	return (
		<>
			{label ? <div style={{position: 'absolute', left: 0, top: 0, fontFamily: FONT.body, fontWeight: 600, fontSize: 28, letterSpacing: 3, color: C.glow}}>{label}</div> : null}
			<Frame>
				{!runway &&
					[0, 1, 2, 3, 4].map((i) => {
						const lx = 816 - ((t * 620 + i * 190) % 1000);
						return <line key={i} x1={Math.max(0, lx)} x2={Math.max(0, lx + 90)} y1={110 + i * 48} y2={110 + i * 48} stroke={C.glow} strokeWidth={4} opacity={0.35} strokeLinecap="round" />;
					})}
				{runway ? <rect x={430} y={366} width={386} height={26} rx={6} fill="#596273" stroke={C.ink} strokeWidth={4} opacity={up} /> : null}
				{runway ? [0, 1, 2, 3].map((i) => <rect key={i} x={460 + i * 90} y={376} width={46} height={6} fill={C.white} opacity={up} />) : null}
				{see > 0 ? <line x1={cx} y1={cy} x2={ex} y2={ey} stroke={clear ? C.beam : '#FF5A64'} strokeWidth={8} strokeDasharray="16 14" strokeLinecap="round" /> : null}
				{x59 ? <X59 x={370} y={y} s={0.66} /> : <JetSide x={x} y={y} s={s} pitch={pitch} droop={droop} stretch={stretch} heat={heat} />}
				{see > 0.9 && !clear ? (
					<g stroke="#FF5A64" strokeWidth={10} strokeLinecap="round">
						<line x1={ex - 16} y1={ey - 16} x2={ex + 16} y2={ey + 16} />
						<line x1={ex - 16} y1={ey + 16} x2={ex + 16} y2={ey - 16} />
					</g>
				) : null}
				{st > 0 ? (
					<g stroke={C.beam} strokeWidth={6} strokeLinecap="round" opacity={clamp01(st * 3)}>
						<line x1={x0} y1={300} x2={x1} y2={300} />
						<line x1={x0} y1={282} x2={x0} y2={318} />
						<line x1={x1} y1={282} x2={x1} y2={318} />
					</g>
				) : null}
			</Frame>
			{str(p, 'hotText') ? <Pill text={str(p, 'hotText') as string} a={T.stretch === undefined ? appear(t, T.hotText ?? T.hot, 0.35) : 0} x={0} y={52} right /> : null}
			{str(p, 'stretchText') && T.stretch !== undefined ? (
				<div style={{position: 'absolute', left: 0, width: STAGE.w, top: 322, textAlign: 'center', opacity: appear(t, T.stretchText ?? T.stretch, 0.35)}}>
					<div style={{fontFamily: FONT.display, fontWeight: 800, fontSize: 50, color: C.beam, lineHeight: 1}}>{str(p, 'stretchText')}</div>
					<div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 22, color: C.neutron, marginTop: 6}}>stretch exaggerated to show it</div>
				</div>
			) : null}
			{str(p, 'note') ? <Pill text={str(p, 'note') as string} a={appear(t, T.note ?? v.start, 0.35)} y={42} /> : null}
		</>
	);
};

// Each ring grows at the speed of sound from the spot where the jet made it.
export const Boom: React.FC<VisualProps> = ({v, t}) => {
	const cs = 120;
	const ts = v.times.super ?? v.start;
	const q0 = t - v.start + 6; // the jet was already flying before the visual starts
	const tS = ts - v.start + 6;
	const dist = (q: number) => {
		if (q <= tS) return 0.55 * cs * q;
		const r = Math.min(q - tS, 0.8);
		return 0.55 * cs * tS + cs * (0.55 * r + (1.45 * r * r) / 1.6) + Math.max(0, q - tS - 0.8) * 2 * cs;
	};
	const jx = 640;
	const jy = 120;
	const n = Math.floor(q0 / 0.34);
	const sup = clamp01((t - ts - 0.8) / 0.5);
	const L = 760 * sup;
	return (
		<Frame clip>
			<rect x={0} y={0} width={STAGE.w} height={STAGE.h} fill="#1B2E57" />
			{Array.from({length: 18}, (_, i) => {
				const te = (n - i) * 0.34;
				const r = cs * (q0 - te);
				return te < 0 || r <= 0 ? null : <circle key={n - i} cx={jx - (dist(q0) - dist(te))} cy={jy} r={r} fill="none" stroke={C.neutron} strokeWidth={4} opacity={Math.max(0, 0.8 - (q0 - te) * 0.13)} />;
			})}
			<rect x={0} y={340} width={STAGE.w} height={60} fill="#4C6E58" />
			{[0, 1, 2, 3, 4, 5].map((i) => (
				<g key={i} transform={`translate(${70 + i * 136} 368)`} stroke={C.ink} strokeWidth={3}>
					<rect x={-22} y={-32} width={44} height={32} fill={i % 2 ? '#E8D6B0' : C.paper} />
					<polygon points="-30,-30 0,-56 30,-30" fill="#B9574A" />
				</g>
			))}
			{[1, -1].map((sg) => (
				<line key={sg} x1={jx + 34} y1={jy} x2={jx + 34 - L * 0.866} y2={jy + sg * L * 0.5} stroke={C.beam} strokeWidth={9} strokeLinecap="round" opacity={sup} />
			))}
			<JetSide x={jx - 62} y={jy} s={0.18} />
		</Frame>
	);
};

export const Carpet: React.FC<VisualProps> = ({v, t}) => {
	const x = mix(-40, 700, clamp01((t - v.start + 0.3) / Math.max(2.5, (v.end - v.start) * 0.8)));
	const w = appear(t, v.times.width, 0.45);
	const h = 118;
	return (
		<>
			<Frame clip>
				<rect width={STAGE.w} height={STAGE.h} fill="#86AD72" />
				<rect x={-30} y={-40} width={300} height={190} rx={24} fill="#94B87E" />
				<rect x={330} y={230} width={320} height={220} rx={24} fill="#7BA268" />
				<rect x={560} y={-30} width={320} height={200} rx={24} fill="#A2C08A" />
				{Array.from({length: 22}, (_, i) => (
					<g key={i} transform={`translate(${(i * 137) % 800} ${(i * 89) % 390})`} stroke={C.ink} strokeWidth={2}>
						<rect width={13} height={12} fill="#E8D6B0" />
						<rect x={17} y={8} width={13} height={12} fill="#D98E73" />
					</g>
				))}
				<polygon points={`-60,${200 - h} ${x - 150},${200 - h} ${x},200 ${x - 150},${200 + h} -60,${200 + h}`} fill={C.forged} fillOpacity={0.5} stroke={C.beam} strokeWidth={5} />
				<JetTop x={x} y={200} s={0.2} />
				{w > 0 ? (
					<g stroke={C.red} strokeWidth={8} strokeLinecap="round" fill="none">
						<line x1={110} x2={110} y1={200 - (h - 8) * w} y2={200 + (h - 8) * w} />
						<polyline points={`92,${222 - (h - 8) * w} 110,${200 - (h - 8) * w} 128,${222 - (h - 8) * w}`} />
						<polyline points={`92,${178 + (h - 8) * w} 110,${200 + (h - 8) * w} 128,${178 + (h - 8) * w}`} />
					</g>
				) : null}
			</Frame>
			{str(v.params, 'widthText') ? <Pill text={str(v.params, 'widthText') as string} a={w} x={150} y={170} /> : null}
		</>
	);
};

// Simplified North Atlantic coastlines (longitude, latitude).
type P = [number, number];
const AMERICA: P[] = [[-100, 75], [-80, 74], [-78, 62], [-70, 61], [-64, 59], [-57, 53], [-60, 50], [-66, 50], [-65, 48.5], [-60, 46.5], [-66, 44], [-70, 43.5], [-70, 41.7], [-74, 40.6], [-76, 37], [-75.7, 35.3], [-79, 33.2], [-81.3, 31], [-80.2, 26], [-82, 26], [-84, 30], [-90, 29.5], [-97, 27], [-97, 10], [-130, 10], [-130, 75]];
const USA: P[] = [[-130, 48], [-95, 49], [-84, 46.5], [-82.5, 42.5], [-79, 43], [-75, 45], [-71, 45.2], [-67.5, 47.2], [-67, 44.7], [-70, 43.5], [-70, 41.7], [-74, 40.6], [-76, 37], [-75.7, 35.3], [-79, 33.2], [-81.3, 31], [-80.2, 26], [-82, 26], [-84, 30], [-90, 29.5], [-97, 27], [-130, 27]];
const EUROPE: P[] = [[30, 75], [15, 68], [5, 62], [6, 58], [10, 57], [8, 54], [4, 52], [1.5, 50.2], [-1.5, 49], [-4.7, 48.4], [-1.2, 46], [-1.5, 43.5], [-9, 43.2], [-9.4, 38.7], [-8.8, 37], [-5.6, 36], [-6, 35.5], [-9.8, 31], [-13, 27.5], [-17, 21], [-17, 5], [30, 5]];
const BRITAIN: P[] = [[-5.5, 50], [1.3, 51.2], [1.7, 52.7], [-1.5, 55], [-2, 57.6], [-5, 58.6], [-6, 56.5], [-3, 54.5], [-4.6, 53], [-5, 51.8], [-3, 51.4]];
const IRELAND: P[] = [[-6, 52.2], [-10, 51.6], [-9.8, 54], [-7.5, 55.3], [-5.6, 54.4]];
const geo = ([lon, lat]: P): P => [(lon + 100) * 7.5, 20 + (62 - lat) * 11];
const pts = (a: P[]) => a.map((q) => geo(q).join(',')).join(' ');

export const Ocean: React.FC<VisualProps> = ({v, t}) => {
	const ban = appear(t, v.times.ban, 0.4);
	const r = v.times.route === undefined ? 0 : easeOut((t - v.times.route) / 2);
	const [ax, ay] = geo([-0.3, 51.5]);
	const [bx, by] = geo([-73.8, 40.7]);
	const at = (f: number): P => [mix(ax, bx, f), mix(ay, by, f) - 60 * Math.sin(Math.PI * f)];
	const q = at(Math.min(r, 0.97));
	const q2 = at(Math.max(0, Math.min(r, 0.97) - 0.02));
	return (
		<>
			<Frame clip>
				<rect width={STAGE.w} height={STAGE.h} fill="#24508A" />
				{[AMERICA, EUROPE, BRITAIN, IRELAND].map((a, i) => (
					<polygon key={i} points={pts(a)} fill="#B9C99A" stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
				))}
				<polygon points={pts(USA)} fill={C.red} fillOpacity={0.75 * ban} stroke={C.ink} strokeWidth={4} strokeOpacity={ban} strokeLinejoin="round" />
				{Array.from({length: 30}, (_, i) => (i / 29 <= r ? <circle key={i} cx={at(i / 29)[0]} cy={at(i / 29)[1]} r={5} fill={C.beam} /> : null))}
				{r > 0 ? <JetTop x={q[0]} y={q[1]} s={0.1} rot={(Math.atan2(q[1] - q2[1], q[0] - q2[0]) * 180) / Math.PI} /> : null}
			</Frame>
			{str(v.params, 'banText') ? <Pill text={str(v.params, 'banText') as string} a={ban} x={24} y={316} /> : null}
		</>
	);
};
