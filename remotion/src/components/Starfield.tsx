import React from 'react';
import {AbsoluteFill, random, useCurrentFrame} from 'remotion';
import {C, H, W} from '../brand';

// Deterministic stars (Remotion's random() gives the same numbers on every render).
const STARS = new Array(160).fill(0).map((_, i) => ({
	x: random(`sx${i}`) * W,
	y: random(`sy${i}`) * H,
	r: 0.8 + random(`sr${i}`) * 1.9,
	phase: random(`sp${i}`) * Math.PI * 2,
	speed: 0.4 + random(`sv${i}`) * 1.2,
}));

/** Deep-space background: slow drifting, twinkling stars and a faint glow low in the frame. */
export const Starfield: React.FC = () => {
	const frame = useCurrentFrame();
	return (
		<AbsoluteFill style={{backgroundColor: C.space}}>
			<svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
				<defs>
					<radialGradient id="kn-haze" cx="50%" cy="50%" r="50%">
						<stop offset="0%" stopColor="#2A3A6A" stopOpacity={0.55} />
						<stop offset="100%" stopColor="#2A3A6A" stopOpacity={0} />
					</radialGradient>
				</defs>
				<ellipse cx={W * 0.45} cy={H * 0.9} rx={900} ry={520} fill="url(#kn-haze)" />
				<ellipse cx={W * 0.8} cy={H * 0.12} rx={520} ry={300} fill="url(#kn-haze)" opacity={0.5} />
				{STARS.map((s, i) => {
					const y = (((s.y - frame * 0.15 * s.speed) % H) + H) % H;
					const o = 0.4 + 0.45 * (0.5 + 0.5 * Math.sin((frame / 30) * s.speed * 1.4 + s.phase));
					return <circle key={i} cx={s.x} cy={y} r={s.r} fill={C.white} opacity={o} />;
				})}
			</svg>
		</AbsoluteFill>
	);
};
