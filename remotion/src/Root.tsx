import React from 'react';
import {Composition, Folder} from 'remotion';
import './fonts';
import {FPS, H, W} from './brand';
import {calculateShortMetadata} from './lib/load';
import {Short, type ShortProps} from './Short';
import shorts from './shorts.json';

type ShortEntry = {id: string; folder: string};

/** One composition per Short listed in src/shorts.json, grouped by episode. */
export const RemotionRoot: React.FC = () => {
	const list = shorts as ShortEntry[];
	const episodes = Array.from(new Set(list.map((s) => s.id.split('-')[0])));
	return (
		<>
			{episodes.map((ep) => (
				<Folder key={ep} name={ep}>
					{list
						.filter((s) => s.id.startsWith(`${ep}-`))
						.map((s) => {
							const defaultProps: ShortProps = {folder: s.folder, showSafeZone: false, data: null};
							return (
								<Composition
									key={s.id}
									id={s.id}
									component={Short}
									width={W}
									height={H}
									fps={FPS}
									durationInFrames={FPS * 60}
									defaultProps={defaultProps}
									calculateMetadata={calculateShortMetadata}
								/>
							);
						})}
				</Folder>
			))}
		</>
	);
};
