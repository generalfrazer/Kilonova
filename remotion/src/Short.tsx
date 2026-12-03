import React from 'react';
import {AbsoluteFill, staticFile} from 'remotion';
import {Audio} from '@remotion/media';
import {C} from './brand';
import {Captions} from './components/Captions';
import {Newt} from './components/Newt';
import {DraftBadge, SafeZone, SourceTags} from './components/Overlays';
import {Starfield} from './components/Starfield';
import type {ShortData} from './lib/types';
import {Stage} from './visuals/Stage';

export type ShortProps = {
	/** Episode-relative folder, e.g. "E04-wow-signal/shorts/S1". */
	folder: string;
	/** Studio helper: tint the parts of the frame that YouTube's own buttons and text cover. */
	showSafeZone: boolean;
	/** Filled in by calculateShortMetadata (src/lib/load.ts); leave null. */
	data: ShortData | null;
};

/** One vertical Short: 1080 x 1920, Newt's voice, burned-in captions, one visual at a time. */
export const Short: React.FC<ShortProps> = ({data, showSafeZone}) => {
	if (!data) return <AbsoluteFill style={{backgroundColor: C.space}} />;
	return (
		<AbsoluteFill>
			<Starfield />
			<Stage data={data} />
			<Newt data={data} />
			<SourceTags sources={data.sources} />
			<Captions pages={data.pages} />
			{data.voiceSrc ? <Audio src={staticFile(data.voiceSrc)} /> : null}
			{data.estimated ? <DraftBadge /> : null}
			{showSafeZone ? <SafeZone /> : null}
		</AbsoluteFill>
	);
};
