import React, {useEffect, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender} from 'remotion';
import '@fontsource/caveat/700.css';

/* Realistic style: plain apps, light mode, one red accent, no glow. */
export const R = {
	desk: '#c9ccd1',
	ink: '#1d1d1f',
	gray: '#6e6e73',
	line: '#d2d2d7',
	red: '#d70015',
	term: '#1e1e1e',
	termText: '#d4d4d4',
};
export const ui = '-apple-system, "Inter", Helvetica, Arial, sans-serif';
export const tmono = '"DejaVu Sans Mono", Menlo, monospace';
export const hand = 'Caveat, cursive';

export const useHandFont = () => {
	const [h] = useState(() => delayRender('caveat'));
	useEffect(() => {
		document.fonts.load('700 40px Caveat').then(() => continueRender(h));
	}, [h]);
};

export const Tag: React.FC<{text?: string}> = ({text = 'Concept mockup'}) => (
	<div
		style={{
			position: 'absolute',
			right: 24,
			bottom: 18,
			fontFamily: ui,
			fontSize: 20,
			color: '#fff',
			background: '#0008',
			padding: '4px 10px',
			borderRadius: 6,
		}}
	>
		{text}
	</div>
);

export const Desk: React.FC<{children: React.ReactNode; tag?: string | null}> = ({children, tag}) => (
	<AbsoluteFill style={{background: R.desk, fontFamily: ui, color: R.ink}}>
		{children}
		{tag === null ? null : <Tag text={tag} />}
	</AbsoluteFill>
);

export const Win: React.FC<{
	x: number;
	y: number;
	w: number;
	h: number;
	kind: 'browser' | 'term' | 'app';
	title: string;
	url?: string;
	children: React.ReactNode;
	z?: number;
}> = ({x, y, w, h, kind, title, url, children, z}) => {
	const dark = kind === 'term';
	return (
		<div
			style={{
				position: 'absolute',
				left: x,
				top: y,
				width: w,
				height: h,
				borderRadius: 10,
				overflow: 'hidden',
				boxShadow: '0 18px 50px #0004, 0 0 0 1px #0002',
				background: dark ? R.term : '#fff',
				zIndex: z,
			}}
		>
			<div
				style={{
					height: kind === 'browser' ? 82 : 40,
					background: dark ? '#2d2d2d' : '#ececec',
					borderBottom: `1px solid ${dark ? '#000' : '#d0d0d0'}`,
					position: 'relative',
				}}
			>
				<div style={{position: 'absolute', left: 14, top: 13, display: 'flex', gap: 8}}>
					{['#ff5f57', '#febc2e', '#28c840'].map((c) => (
						<div key={c} style={{width: 14, height: 14, borderRadius: 7, background: c}} />
					))}
				</div>
				<div
					style={{
						position: 'absolute',
						left: 0,
						right: 0,
						top: 9,
						textAlign: 'center',
						fontSize: 17,
						color: dark ? '#aaa' : '#555',
					}}
				>
					{title}
				</div>
				{kind === 'browser' ? (
					<div
						style={{
							position: 'absolute',
							left: 110,
							right: 110,
							top: 42,
							height: 30,
							background: '#fff',
							borderRadius: 7,
							border: '1px solid #d0d0d0',
							fontSize: 17,
							color: '#444',
							padding: '4px 14px',
						}}
					>
						{url}
					</div>
				) : null}
			</div>
			<div style={{position: 'relative', height: h - (kind === 'browser' ? 82 : 40)}}>{children}</div>
		</div>
	);
};

export const Term: React.FC<{lines: (string | {t: string; c?: string; b?: boolean})[]; size?: number}> = ({
	lines,
	size = 19,
}) => (
	<div style={{padding: '12px 16px', fontFamily: tmono, fontSize: size, lineHeight: 1.5, color: R.termText}}>
		{lines.map((l, i) => {
			const o = typeof l === 'string' ? {t: l} : l;
			return (
				<div key={i} style={{whiteSpace: 'pre', color: o.c ?? R.termText, fontWeight: o.b ? 700 : 400}}>
					{o.t || ' '}
				</div>
			);
		})}
	</div>
);

/* Placeholder for a shot the team films with a phone. */
export const FilmShot: React.FC<{what: string; lower?: React.ReactNode; children?: React.ReactNode}> = ({
	what,
	lower,
	children,
}) => (
	<AbsoluteFill style={{background: '#3a3a3c', fontFamily: ui}}>
		<div
			style={{
				position: 'absolute',
				inset: 40,
				border: '3px dashed #8e8e93',
				borderRadius: 8,
			}}
		/>
		<div style={{position: 'absolute', left: 80, top: 70, color: '#ffd60a', fontSize: 26, fontWeight: 700, letterSpacing: 1}}>
			FILMED SHOT (team records with a phone)
		</div>
		<div style={{position: 'absolute', left: 80, top: 116, color: '#f2f2f7', fontSize: 40, fontWeight: 600, width: 1100, lineHeight: 1.3}}>
			{what}
		</div>
		{children}
		{lower ? (
			<div
				style={{
					position: 'absolute',
					left: 80,
					bottom: 90,
					background: '#ffffff',
					color: R.ink,
					padding: '16px 24px',
					borderLeft: `8px solid ${R.red}`,
					fontSize: 30,
					maxWidth: 1300,
				}}
			>
				{lower}
			</div>
		) : null}
	</AbsoluteFill>
);

export const nginx = (ip: string, t: string, req: string, code: number, ua = 'python-requests/2.32.3') =>
	`${ip} - - [21/Dec/2026:${t} -0500] "${req} HTTP/1.1" ${code} ${code === 200 ? 4127 : 162} "-" "${ua}"`;
