// Small animation helpers shared by the visuals.
import {spring} from 'remotion';

export const clamp01 = (x: number): number => Math.max(0, Math.min(1, x));
export const easeOut = (x: number): number => 1 - Math.pow(1 - clamp01(x), 3);

/** 0 -> 1 over `dur` seconds after time `at` (eased). 0 when `at` is undefined. */
export const appear = (t: number, at: number | undefined, dur = 0.35): number =>
	at === undefined ? 0 : easeOut((t - at) / dur);

/** A springy 0 -> ~1 pop that starts at time `at`. 0 when `at` is undefined or in the future. */
export const pop = (frame: number, fps: number, at: number | undefined, stiffness = 170, damping = 13): number => {
	if (at === undefined) return 0;
	const f = frame - Math.round(at * fps);
	if (f < 0) return 0;
	return spring({frame: f, fps, config: {stiffness, damping}});
};

/** Reads a typed param from a resolved visual. */
export const str = (p: Record<string, unknown>, k: string): string | undefined =>
	typeof p[k] === 'string' ? (p[k] as string) : undefined;
export const num = (p: Record<string, unknown>, k: string): number | undefined =>
	typeof p[k] === 'number' ? (p[k] as number) : undefined;
export const bool = (p: Record<string, unknown>, k: string): boolean => p[k] === true;
