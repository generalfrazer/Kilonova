import React from 'react';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {STAGE} from '../brand';
import {clamp01} from '../lib/anim';
import type {ShortData} from '../lib/types';
import {Bars} from './Bars';
import {BigText} from './BigText';
import {EndCard} from './EndCard';
import {Boom, Carpet, Jet, Ocean} from './Flight';
import {Freq} from './Freq';
import {Ideas} from './Ideas';
import {Cycle, EclipseDial, GearWheel, MoonPace, PinSlot} from './Mechanism';
import {Printout} from './Printout';
import {Scale} from './Scale';
import {Cassettes, TapeHours, TapeRatio, TapeReel, TapeShare, TapeShelf, TapeYears} from './Tapes';
import {Telescope} from './Telescope';
import type {VisualProps} from './types';

/** Visual types available to short.json ("type": "..."). Add new ones here. */
export const VISUALS: Record<string, React.FC<VisualProps>> = {
	printout: Printout,
	telescope: Telescope,
	scale: Scale,
	bars: Bars,
	bigtext: BigText,
	freq: Freq,
	ideas: Ideas,
	jet: Jet,
	boom: Boom,
	carpet: Carpet,
	ocean: Ocean,
	gearwheel: GearWheel,
	eclipsedial: EclipseDial,
	cycle: Cycle,
	pinslot: PinSlot,
	moonpace: MoonPace,
	cassettes: Cassettes,
	tapereel: TapeReel,
	tapehours: TapeHours,
	tapeyears: TapeYears,
	tapeshare: TapeShare,
	tapeshelf: TapeShelf,
	taperatio: TapeRatio,
	endcard: EndCard,
};

const FADE = 0.22; // seconds of cross-fade between two different visuals

/** Draws the current visual in the stage box, cross-fading between different types. */
export const Stage: React.FC<{data: ShortData}> = ({data}) => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const t = frame / fps;
	return (
		<div style={{position: 'absolute', left: STAGE.x, top: STAGE.y, width: STAGE.w, height: STAGE.h}}>
			{data.visuals.map((v, i) => {
				const next = data.visuals[i + 1];
				const prev = data.visuals[i - 1];
				const sameAsNext = next !== undefined && next.type === v.type;
				const sameAsPrev = prev !== undefined && prev.type === v.type;
				const tail = sameAsNext ? 0 : FADE;
				if (t < v.start || t >= v.end + tail) return null;
				const Comp = VISUALS[v.type];
				if (!Comp) throw new Error(`Unknown visual type "${v.type}" in short.json. Known: ${Object.keys(VISUALS).join(', ')}`);
				const fadeIn = sameAsPrev || v.start === 0 ? 1 : clamp01((t - v.start) / FADE);
				const fadeOut = t < v.end ? 1 : clamp01(1 - (t - v.end) / FADE);
				return (
					<div key={i} style={{position: 'absolute', left: 0, top: 0, width: STAGE.w, height: STAGE.h, opacity: Math.min(fadeIn, fadeOut)}}>
						<Comp v={v} t={t} frame={frame} fps={fps} data={data} />
					</div>
				);
			})}
		</div>
	);
};
