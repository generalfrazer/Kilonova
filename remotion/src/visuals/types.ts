import type {ResolvedVisual, ShortData} from '../lib/types';

/** What every visual receives. `t` is seconds since the start of the Short. */
export type VisualProps = {
	v: ResolvedVisual;
	t: number;
	frame: number;
	fps: number;
	data: ShortData;
};
