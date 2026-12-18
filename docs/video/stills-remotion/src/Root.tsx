import React from 'react';
import {Composition, Still} from 'remotion';
import {Round1, FPS, totalSeconds} from './video/Round1';
import {scenes} from './scenes';
import {scenes2} from './scenes2';
import {N1a, N1b, N2, N3, N7, N8, N11} from './sketch';

const sketches = [
	{id: 'n01a', C: N1a},
	{id: 'n01b', C: N1b},
	{id: 'n02', C: N2},
	{id: 'n03', C: N3},
	{id: 'n07', C: N7},
	{id: 'n08', C: N8},
	{id: 'n11', C: N11},
];

export const Root: React.FC = () => (
	<>
		<Composition id="Round1" component={Round1} fps={FPS} width={1920} height={1080} durationInFrames={Math.round(totalSeconds * FPS)} />
		{scenes.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
		{scenes2.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
		{sketches.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
	</>
);
