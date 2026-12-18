import React from 'react';
import {AbsoluteFill} from 'remotion';

export const C = {
	bg: '#0b1424',
	panel: '#132139',
	panel2: '#1a2b48',
	line: '#2a3d5e',
	text: '#e8eef7',
	dim: '#8ea3c2',
	blue: '#4aa8ff',
	green: '#2fd27a',
	red: '#ff4d5e',
	amber: '#ffb020',
	purple: '#b48cff',
};
export const sans = 'Inter, Helvetica, Arial, sans-serif';
export const mono = '"JetBrains Mono", "DejaVu Sans Mono", monospace';

export const Frame: React.FC<{
	title?: string;
	badge?: string | null;
	children: React.ReactNode;
}> = ({title, badge = 'Concept mockup, not a working tool', children}) => (
	<AbsoluteFill
		style={{
			background: `radial-gradient(1400px 800px at 20% 0%, #16284a 0%, ${C.bg} 60%)`,
			fontFamily: sans,
			color: C.text,
		}}
	>
		{title ? (
			<div style={{position: 'absolute', left: 70, top: 52, fontSize: 56, fontWeight: 800, letterSpacing: -1}}>
				{title}
			</div>
		) : null}
		{badge ? <Badge text={badge} /> : null}
		{children}
	</AbsoluteFill>
);

export const Badge: React.FC<{text: string; color?: string; style?: React.CSSProperties}> = ({
	text,
	color = C.amber,
	style,
}) => (
	<div
		style={{
			position: 'absolute',
			right: 60,
			top: 60,
			border: `2px dashed ${color}`,
			color,
			borderRadius: 10,
			padding: '8px 16px',
			fontSize: 24,
			fontWeight: 600,
			...style,
		}}
	>
		{text}
	</div>
);

export const Panel: React.FC<{
	x: number;
	y: number;
	w: number;
	h: number;
	title?: string;
	glow?: string;
	children?: React.ReactNode;
	style?: React.CSSProperties;
}> = ({x, y, w, h, title, glow, children, style}) => (
	<div
		style={{
			position: 'absolute',
			left: x,
			top: y,
			width: w,
			height: h,
			background: C.panel,
			border: `2px solid ${glow ?? C.line}`,
			borderRadius: 18,
			boxShadow: glow ? `0 0 40px ${glow}66` : '0 10px 30px #0006',
			overflow: 'hidden',
			...style,
		}}
	>
		{title ? (
			<div
				style={{
					padding: '16px 24px',
					fontSize: 26,
					fontWeight: 700,
					borderBottom: `1px solid ${C.line}`,
					background: C.panel2,
				}}
			>
				{title}
			</div>
		) : null}
		{children}
	</div>
);

export const Pill: React.FC<{text: string; color: string; size?: number; solid?: boolean}> = ({
	text,
	color,
	size = 24,
	solid,
}) => (
	<span
		style={{
			display: 'inline-block',
			padding: '6px 14px',
			borderRadius: 999,
			fontSize: size,
			fontWeight: 700,
			color: solid ? '#08111f' : color,
			background: solid ? color : `${color}22`,
			border: `2px solid ${color}`,
		}}
	>
		{text}
	</span>
);

export const Caption: React.FC<{text: React.ReactNode; y?: number}> = ({text, y = 990}) => (
	<div style={{position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center'}}>
		<span
			style={{
				background: '#000a',
				padding: '10px 26px',
				borderRadius: 12,
				fontSize: 34,
				fontWeight: 700,
			}}
		>
			{text}
		</span>
	</div>
);

export const Src: React.FC<{text: string; x?: number; y?: number}> = ({text, x = 70, y = 1040}) => (
	<div style={{position: 'absolute', left: x, top: y, fontSize: 20, color: C.dim}}>{text}</div>
);
