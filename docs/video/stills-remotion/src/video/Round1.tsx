// Round 1 video draft: storyboard v2 as a full cut with draft voice, captions and sound effects.
// Voice = Kokoro (timing draft; the team re-records it). Sound effects = made in code (video/sfx.py).
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import voice from './voice.json';

export const FPS = 30;
type Word = {text: string; start: number; end: number};
const V = voice as Record<string, {duration: number; words: Word[]}>;
const LEAD = 0.7, TAIL = 0.9;
const FONT = "'Inter', 'Helvetica Neue', Arial, sans-serif";
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

type Fx = {src: string; at: number; vol?: number; loop?: boolean; len?: number};
type Shot = {img?: string; card?: React.FC; from?: number; to?: number; x?: [number, number]; y?: [number, number]; at?: number};
type Scene = {id: string; voice?: string; dur?: number; shots: Shot[]; fx?: Fx[]; overlay?: React.FC<{t: number}>; corner?: string; drama?: boolean; previs?: boolean};

// ---------- cards (number cards for scene 3, end card) ----------
const NumberCard: React.FC<{big: string; line: string; sub?: string; src: string}> = ({big, line, sub, src}) => (
	<AbsoluteFill style={{background: '#fafaf8', fontFamily: FONT, padding: '0 220px', justifyContent: 'center'}}>
		<div style={{fontSize: 230, fontWeight: 800, color: '#111', letterSpacing: -8, lineHeight: 1}}>{big}</div>
		<div style={{fontSize: 58, fontWeight: 600, color: '#111', marginTop: 24}}>{line}</div>
		{sub && <div style={{fontSize: 44, color: '#333', marginTop: 10}}>{sub}</div>}
		<div style={{position: 'absolute', top: 120, left: 220, fontSize: 26, color: '#777'}}>{src}</div>
	</AbsoluteFill>
);
const C3a = () => <NumberCard big="697" line="major health data breaches in 2025" sub="about 61 million people affected" src="Source: HIPAA Journal, Dec 2025 breach report (HHS OCR portal)" />;
const C3b = () => <NumberCard big="80–90%" line="of one hacking campaign was run by AI" src="Source: Anthropic threat report, Nov 2025" />;
const C3c = () => <NumberCard big="17" line="organizations extorted with AI help, incl. healthcare" src="Source: Anthropic threat intelligence report, Aug 2025" />;
const C3d = () => <NumberCard big="50%" line="of rural health organizations: budget blocks security upgrades" src="Source: Paubox survey via Help Net Security [check original]" />;
const EndCard = () => (
	<AbsoluteFill style={{background: '#111', color: '#fff', fontFamily: FONT, justifyContent: 'center', alignItems: 'center', textAlign: 'center'}}>
		<div style={{fontSize: 64, fontWeight: 700}}>Planned for Regionals 2027</div>
		<div style={{fontSize: 38, color: '#ccc', marginTop: 26}}>We'll measure: code pickup rate · attacker time wasted · AI-detection accuracy</div>
		<div style={{fontSize: 30, color: '#888', marginTop: 70}}>[team name] · Presidential SI Challenge · Trailblazer</div>
	</AbsoluteFill>
);

// ---------- overlays ----------
const Term: React.FC<{x: number; y: number; lines: string[]; t: number; at: number}> = ({x, y, lines, t, at}) => {
	const o = interpolate(t, [at, at + 0.15], [0, 1], clamp);
	const s = interpolate(t, [at, at + 0.2], [0.92, 1], clamp);
	return (
		<div style={{position: 'absolute', left: x, top: y, opacity: o, transform: `scale(${s})`, background: 'rgba(20,20,20,0.85)', borderRadius: 8, padding: '12px 18px', fontFamily: "'DejaVu Sans Mono', monospace", fontSize: 26, lineHeight: '36px'}}>
			{lines.map((l, i) => (
				<div key={i} style={{color: l.startsWith('agent') ? '#ff6961' : '#ddd'}}>{l}</div>
			))}
		</div>
	);
};
const Hallway: React.FC<{t: number}> = ({t}) => (
	<>
		<Term x={120} y={560} at={3.0} t={t} lines={['GET /imaging/worklist  200']} />
		<Term x={1180} y={470} at={6.0} t={t} lines={['GET /api/orders  200']} />
		<Term x={640} y={760} at={9.0} t={t} lines={['GET /api/patients  200']} />
		<Term x={640} y={760} at={11.0} t={t} lines={['GET /api/patients  200', 'agent> found patient records']} />
	</>
);
const Lower: React.FC<{t: number}> = ({t}) => {
	const o = interpolate(t, [4, 4.4, 13, 13.4], [0, 1, 1, 0], clamp);
	return (
		<div style={{position: 'absolute', left: 60, top: 740, opacity: o, background: 'rgba(255,255,255,0.93)', padding: '16px 28px 16px 36px', borderLeft: '10px solid #d70015', fontFamily: FONT, fontSize: 32, fontWeight: 500, color: '#141414'}}>
			Brockton Hospital, MA, Apr 2026: ambulances diverted, chemo canceled
		</div>
	);
};
const TeamLine: React.FC<{t: number}> = ({t}) => (
	<div style={{position: 'absolute', top: 60, width: '100%', textAlign: 'center', opacity: interpolate(t, [6.8, 7.2], [0, 1], clamp), fontFamily: FONT, fontSize: 48, fontWeight: 500, color: '#fff', textShadow: '0 2px 8px #000'}}>
		“We're [team name]…” (each teammate says one line)
	</div>
);

const Tags: React.FC<{s: Scene}> = ({s}) => (
	<>
		{s.corner && <div style={{position: 'absolute', left: 60, top: 46, fontFamily: "'DejaVu Sans Mono', monospace", fontSize: 52, color: '#fff'}}>{s.corner}</div>}
		{s.drama && <div style={{position: 'absolute', right: 60, top: 52, fontFamily: FONT, fontSize: 30, fontWeight: 500, color: '#fff'}}>Dramatization</div>}
		{s.previs && <div style={{position: 'absolute', right: 26, bottom: 22, background: 'rgba(0,0,0,0.6)', borderRadius: 6, padding: '4px 12px', fontFamily: FONT, fontSize: 22, fontWeight: 500, color: '#fff'}}>Previs render (Blender) · team films the real shot</div>}
	</>
);

// ---------- the edit ----------
const I = (n: string) => `img/${n}.png`;
export const SCENES: Scene[] = [
	{id: 's01a', dur: 4.5, corner: '3:12 AM', drama: true, previs: true, shots: [{img: I('b01a'), from: 1.0, to: 1.06}], fx: [{src: 'night', at: 0, vol: 0.9}]},
	{id: 's01b', dur: 13, corner: '3:12 AM', drama: true, previs: true, shots: [{img: I('b01b'), from: 1.0, to: 1.18}], overlay: Hallway,
		fx: [{src: 'hum', at: 0, vol: 0.5}, {src: 'drone', at: 2, vol: 0.5},
			...[0.6, 1.3, 2.0, 2.7, 3.4, 4.1, 4.8, 5.5, 6.2, 6.9, 7.6, 8.3, 9.0, 9.7, 10.4].map((a) => ({src: 'step', at: a, vol: 0.6})),
			{src: 'blip', at: 3.0}, {src: 'blip', at: 6.0}, {src: 'blip', at: 9.0}, {src: 'alert', at: 11.0, vol: 0.7}]},
	{id: 's02', voice: 's02', drama: true, previs: true, shots: [{img: I('b02'), from: 1.02, to: 1.12, x: [0, -30]}], overlay: Lower,
		fx: [{src: 'alert', at: 0.1}, {src: 'ring', at: 1.0, vol: 0.6}, {src: 'drone', at: 0, vol: 0.35}]},
	{id: 's03a', voice: 's03a', shots: [{card: C3a, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03b', voice: 's03b', shots: [{card: C3b, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03c', voice: 's03c', shots: [{card: C3c, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03d', voice: 's03d', shots: [{card: C3d, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's04', voice: 's04', shots: [{img: I('r03'), from: 1.0, to: 1.02, y: [0, 0]}], fx: [{src: 'whoosh', at: 0}, {src: 'typing', at: 1.0, vol: 0.5}]},
	{id: 's05', voice: 's05', shots: [{img: I('v05'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's06a', voice: 's06a', shots: [{img: I('r05a'), from: 1.0, to: 1.02, x: [0, 0]}], fx: [{src: 'whoosh', at: 0}, {src: 'typing', at: 1.5, vol: 0.45}, {src: 'drone', at: 0, vol: 0.3}]},
	{id: 's06b', voice: 's06b', shots: [{img: I('r05b'), from: 1.0, to: 1.02, x: [0, 0]}], fx: [{src: 'typing', at: 0.4, vol: 0.4}, {src: 'alert', at: 2.2, vol: 0.6}]},
	{id: 's06c', voice: 's06c', shots: [{img: I('r05c'), from: 1.0, to: 1.02, y: [0, 0]}], fx: [{src: 'typing', at: 0.4, vol: 0.4}, {src: 'typing', at: 4.5, vol: 0.4}]},
	{id: 's06d', voice: 's06d', shots: [{img: I('r05d'), from: 1.0, to: 1.02}], fx: [{src: 'buzz', at: 8.9, vol: 0.8}, {src: 'ding', at: 10.5, vol: 0.8}]},
	{id: 's06e', voice: 's06e', shots: [{img: I('r05e'), from: 1.0, to: 1.02, x: [0, 0]}], fx: [{src: 'pickup', at: 2.1, vol: 0.9}, {src: 'drone', at: 0, vol: 0.25}]},
	{id: 's07', voice: 's07', overlay: ({t}) => (t < 4.6 ? <Tags s={{id: 'x', shots: [], corner: '7:02 AM', previs: true}} /> : null), shots: [{img: I('b07'), from: 1.0, to: 1.08}, {img: I('r06'), at: 4.6, from: 1.0, to: 1.02}], fx: [{src: 'birds', at: 0, vol: 0.5}, {src: 'ping', at: 1.2}, {src: 'whoosh', at: 4.4}]},
	{id: 's08', voice: 's08', shots: [{img: I('v08'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's09', voice: 's09', shots: [{img: I('r07'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's11', voice: 's11', previs: true, dur: V.s11.duration + LEAD + 2.5, shots: [{img: I('b11a'), from: 1.0, to: 1.06}, {img: I('b11b'), at: 6.4, from: 1.0, to: 1.06}], overlay: TeamLine, fx: [{src: 'birds', at: 0, vol: 0.7}]},
	{id: 'end', dur: 5, shots: [{card: EndCard}], fx: [{src: 'whoosh', at: 0}]},
];
const durOf = (s: Scene) => s.dur ?? LEAD + V[s.voice!].duration + TAIL;
export const totalSeconds = SCENES.reduce((a, s) => a + durOf(s), 0);
const SFX_LEN: Record<string, number> = {night: 8, hum: 16, drone: 20, birds: 10, typing: 3, ring: 3.2, alert: 1.1, whoosh: 0.55, step: 0.25, blip: 0.12, buzz: 0.35, ding: 1, ping: 0.6, pickup: 0.8};

const ShotView: React.FC<{shot: Shot; len: number}> = ({shot, len}) => {
	const f = useCurrentFrame();
	const t = f / FPS;
	const p = interpolate(t, [0, len], [0, 1], {...clamp, easing: Easing.inOut(Easing.quad)});
	const sc = (shot.from ?? 1) + ((shot.to ?? 1) - (shot.from ?? 1)) * p;
	const x = shot.x ? shot.x[0] + (shot.x[1] - shot.x[0]) * p : 0;
	const y = shot.y ? shot.y[0] + (shot.y[1] - shot.y[0]) * p : 0;
	const fade = interpolate(t, [0, 0.35], [0, 1], clamp);
	const Card = shot.card;
	return (
		<AbsoluteFill style={{opacity: fade, transform: `translate(${x}px, ${y}px) scale(${sc})`}}>
			{Card ? <Card /> : <Img src={staticFile(shot.img!)} style={{width: '100%', height: '100%'}} />}
		</AbsoluteFill>
	);
};

const Captions: React.FC<{words: Word[]}> = ({words}) => {
	const t = useCurrentFrame() / FPS - LEAD;
	// split into sentences, then lines of ≤ 52 chars
	const lines: Word[][] = [];
	let cur: Word[] = [];
	for (const w of words) {
		cur.push(w);
		const len = cur.reduce((a, b) => a + b.text.length + 1, 0);
		if (/[.!?:]$/.test(w.text) || len > 46) { lines.push(cur); cur = []; }
	}
	if (cur.length) lines.push(cur);
	const idx = lines.findLastIndex((l) => l[0].start <= t);
	const line = lines[idx];
	if (!line || t > line[line.length - 1].end + 0.6) return null;
	return (
		<AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 92}}>
			<div style={{background: 'rgba(0,0,0,0.62)', borderRadius: 10, padding: '10px 26px', fontFamily: FONT, fontSize: 44, fontWeight: 600, color: '#fff', maxWidth: 1500, textAlign: 'center'}}>
				{line.map((w, i) => <span key={i}>{w.text} </span>)}
			</div>
		</AbsoluteFill>
	);
};

const SceneView: React.FC<{s: Scene; len: number}> = ({s, len}) => {
	const t = useCurrentFrame() / FPS;
	const O = s.overlay;
	return (
		<AbsoluteFill style={{background: '#000'}}>
			{s.shots.map((sh, i) => {
				const start = sh.at ?? 0;
				const end = s.shots[i + 1]?.at ?? len;
				return (
					<Sequence key={i} from={Math.round(start * FPS)} durationInFrames={Math.round((end - start + (i < s.shots.length - 1 ? 0.35 : 0)) * FPS)}>
						<ShotView shot={sh} len={end - start} />
					</Sequence>
				);
			})}
			{O && <O t={t} />}
			<Tags s={s} />
			{s.voice && <Captions words={V[s.voice].words} />}
		</AbsoluteFill>
	);
};

export const Round1: React.FC<{captions?: boolean}> = () => {
	let at = 0;
	return (
		<AbsoluteFill style={{background: '#000'}}>
			{SCENES.map((s) => {
				const len = durOf(s);
				const from = Math.round(at * FPS);
				at += len;
				return (
					<Sequence key={s.id} from={from} durationInFrames={Math.round(len * FPS)}>
						<SceneView s={s} len={len} />
						{s.voice && <Sequence from={Math.round(LEAD * FPS)}><Audio src={staticFile(`voice/${s.voice}.wav`)} /></Sequence>}
						{(s.fx ?? []).map((fx, i) => {
							const d = Math.min(SFX_LEN[fx.src] ?? 2, len - fx.at);
							return (
								<Sequence key={i} from={Math.round(fx.at * FPS)} durationInFrames={Math.max(1, Math.round(d * FPS))}>
									<Audio src={staticFile(`sfx/${fx.src}.wav`)} volume={(f) => (fx.vol ?? 1) * (s.voice ? 0.75 : 1) * interpolate(f, [Math.max(0, d * FPS - 12), d * FPS], [1, 0], clamp)} />
								</Sequence>
							);
						})}
					</Sequence>
				);
			})}
		</AbsoluteFill>
	);
};
