import React from 'react';
import {Still} from 'remotion';
import {scenes} from './scenes';

export const Root: React.FC = () => (
	<>
		{scenes.map((s) => (
			<Still key={s.id} id={s.id} component={s.C} width={1920} height={1080} />
		))}
	</>
);
