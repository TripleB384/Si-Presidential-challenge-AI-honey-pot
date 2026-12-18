import React from 'react';
import {Still} from 'remotion';
import {scenes} from './scenes';
import {scenes2} from './scenes2';

export const Root: React.FC = () => (
	<>
		{scenes.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
		{scenes2.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
	</>
);
