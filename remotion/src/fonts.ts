// Brand fonts from assets/brand/fonts (copied to public/fonts by scripts/sync-assets.mjs).
// Loading at the top level makes Remotion wait for them before drawing any frame.
import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';

const FONTS: [family: string, file: string, weight: string][] = [
	['Inter Display', 'InterDisplay-ExtraBold.woff', '800'],
	['Inter Display', 'InterDisplay-Bold.woff', '700'],
	['Inter', 'Inter-Regular.woff', '400'],
	['Inter', 'Inter-SemiBold.woff', '600'],
	['Inter', 'Inter-Bold.woff', '700'],
];

for (const [family, file, weight] of FONTS) {
	loadFont({family, url: staticFile(`fonts/${file}`), weight});
}
