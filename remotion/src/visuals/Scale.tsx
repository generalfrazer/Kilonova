import React from 'react';
import {C, FONT} from '../brand';
import {appear} from '../lib/anim';
import type {VisualProps} from './types';

// How Big Ear printed signal strength: 1-9 as digits, then letters from A = 10 (F10).
const DIGITS = ['1', '2', '3', '4', '5', '6', '7', '8', '9'];
const LETTERS: [string, string][] = [
	['A', '10'],
	['B', '11'],
	['C', '12'],
	['…', ''],
	['U', '30'],
];

const chip = (bg: string, fg: string, w: number): React.CSSProperties => ({
	width: w,
	height: 92,
	borderRadius: 14,
	background: bg,
	color: fg,
	border: `4px solid ${C.ink}`,
	display: 'flex',
	flexDirection: 'column',
	alignItems: 'center',
	justifyContent: 'center',
	fontFamily: FONT.display,
	fontWeight: 800,
	fontSize: 46,
	lineHeight: 1,
});

const kicker: React.CSSProperties = {fontFamily: FONT.body, fontWeight: 600, fontSize: 28, letterSpacing: 3, color: C.glow, marginBottom: 14};

export const Scale: React.FC<VisualProps> = ({v, t}) => {
	const lettersT = v.times.letters;
	return (
		<div style={{position: 'absolute', left: 0, top: 0, width: '100%'}}>
			<div style={kicker}>READINGS PRINTED AS NUMBERS</div>
			<div style={{display: 'flex', gap: 12}}>
				{DIGITS.map((d, i) => {
					const a = appear(t, v.start + i * 0.05, 0.25);
					const hiss = i < 2;
					return (
						<div key={d} style={{...chip(hiss ? C.neutron : 'rgba(207,227,255,0.14)', hiss ? C.ink : C.white, 78), opacity: a, transform: `translateY(${(1 - a) * 16}px)`}}>
							{d}
						</div>
					);
				})}
			</div>
			<div style={{fontFamily: FONT.body, fontWeight: 600, fontSize: 28, color: C.neutron, marginTop: 10, opacity: appear(t, v.start + 0.5, 0.3)}}>↑ 1s and 2s: the usual background hiss</div>
			<div style={{marginTop: 34, opacity: appear(t, lettersT, 0.3)}}>
				<div style={kicker}>PAST 9: LETTERS</div>
				<div style={{display: 'flex', gap: 14}}>
					{LETTERS.map(([l, n], i) => {
						const a = appear(t, lettersT === undefined ? undefined : lettersT + i * 0.12, 0.25);
						return (
							<div key={l + i} style={{...chip(l === 'U' ? C.beam : C.forged, C.ink, 140), opacity: a, transform: `scale(${0.8 + 0.2 * a})`}}>
								<span>{l}</span>
								{n ? <span style={{fontFamily: FONT.body, fontWeight: 700, fontSize: 26, marginTop: 4}}>= {n}</span> : null}
							</div>
						);
					})}
				</div>
			</div>
		</div>
	);
};
