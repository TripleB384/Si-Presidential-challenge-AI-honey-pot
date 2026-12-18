// Round 1 video draft v2: storyboard v2 as a full cut with draft voice, captions, sound effects and VFX.
// Voice = Kokoro (timing draft; the team re-records it). Sound effects = made in code (video/sfx.py).
import React from 'react';
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, random, staticFile, useCurrentFrame} from 'remotion';
import voice from './voice.json';
import {useHandFont} from '../real';

export const FPS = 30;
type Word = {text: string; start: number; end: number};
const V = voice as Record<string, {duration: number; words: Word[]}>;
const LEAD = 0.7, TAIL = 0.9;
const FONT = "'Inter', 'Helvetica Neue', Arial, sans-serif";
const MONO = "'DejaVu Sans Mono', monospace";
const HAND = "'Caveat', cursive";
const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = (t: number, a: number, b: number, from: number, to: number, e = Easing.inOut(Easing.cubic)) =>
	interpolate(t, [a, b], [from, to], {...clamp, easing: e});

type Fx = {src: string; at: number; vol?: number};
type Line = {id: string; at: number};
type Shot = {img?: string; card?: React.FC; view?: React.FC<{t: number; len: number}>; from?: number; to?: number; x?: [number, number]; y?: [number, number]; at?: number; walk?: boolean};
type Scene = {id: string; lines?: Line[]; dur?: number; shots: Shot[]; fx?: Fx[]; overlay?: React.FC<{t: number}>; corner?: string; drama?: boolean; previs?: boolean; fictional?: boolean};
const say = (id: string, at = LEAD): Line[] => [{id, at}];
// start time (s) of a spoken word in a voice clip, so effects follow the narration
const wt = (id: string, word: string) => {
	const w = V[id].words.find((x) => x.text.toLowerCase().replace(/[^a-z0-9-]/g, '') === word);
	if (!w) throw new Error(`word ${word} not in ${id}`);
	return w.start;
};
const S02 = 0.9;
const DARK = S02 + wt('s02', 'dark') - 0.1;
const OUT = S02 + wt('s02', 'ambulances') - 0.5;

// ---------- cards ----------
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
		<div style={{fontSize: 24, color: '#777', marginTop: 18}}>I-Spark Medical Center is a fictional hospital. All patients are fake.</div>
	</AbsoluteFill>
);

// ---------- small overlays ----------
const Term: React.FC<{x: number; y: number; lines: string[]; t: number; at: number}> = ({x, y, lines, t, at}) => {
	const o = interpolate(t, [at, at + 0.15], [0, 1], clamp);
	const s = interpolate(t, [at, at + 0.2], [0.92, 1], clamp);
	return (
		<div style={{position: 'absolute', left: x, top: y, opacity: o, transform: `scale(${s})`, background: 'rgba(20,20,20,0.85)', borderRadius: 8, padding: '12px 18px', fontFamily: MONO, fontSize: 26, lineHeight: '36px'}}>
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
	const o = interpolate(t, [OUT + 0.8, OUT + 1.2, OUT + 8, OUT + 8.4], [0, 1, 1, 0], clamp);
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
const Tags: React.FC<{s: Partial<Scene>}> = ({s}) => (
	<>
		{s.corner && <div style={{position: 'absolute', left: 60, top: 46, fontFamily: MONO, fontSize: 52, color: '#fff'}}>{s.corner}</div>}
		{s.drama && <div style={{position: 'absolute', right: 60, top: 52, fontFamily: FONT, fontSize: 30, fontWeight: 500, color: '#fff'}}>Dramatization</div>}
		{s.fictional && <div style={{position: 'absolute', left: 26, bottom: 22, background: 'rgba(0,0,0,0.6)', borderRadius: 6, padding: '4px 12px', fontFamily: FONT, fontSize: 22, fontWeight: 600, color: '#fff'}}>I-Spark Medical Center is a fictional hospital</div>}
		{s.previs && <div style={{position: 'absolute', right: 26, bottom: 22, background: 'rgba(0,0,0,0.6)', borderRadius: 6, padding: '4px 12px', fontFamily: FONT, fontSize: 22, fontWeight: 500, color: '#fff'}}>Previs render (Blender) · team films the real shot</div>}
	</>
);

// ---------- 1b: handheld walk (head bob, sway, roll) ----------
const STEP_HZ = 1.85;
const walkTransform = (t: number) => {
	const ph = Math.PI * STEP_HZ * t;
	const bob = -7 * Math.abs(Math.sin(ph)) + 3.5; // down on each footfall
	const sway = 10 * Math.sin(ph); // one side-to-side per two steps
	const roll = 0.45 * Math.sin(ph + 0.4);
	const jx = (random(`jx${Math.floor(t * 6)}`) - 0.5) * 2.2;
	const jy = (random(`jy${Math.floor(t * 6)}`) - 0.5) * 1.6;
	return `translate(${sway + jx}px, ${bob + jy}px) rotate(${roll}deg)`;
};

// ---------- 2: attack hit (fast zoom into the monitor + glitch) ----------
const MON: [number, number] = [908, 345];
const AttackView: React.FC<{t: number; len: number}> = ({t}) => {
	const f = Math.floor(t * FPS);
	const zoomIn = ease(t, 0.15, 0.72, 1.0, 2.7, Easing.in(Easing.cubic));
	const drift = ease(t, 0.72, OUT, 0, 0.18, Easing.linear);
	const out = ease(t, OUT, OUT + 0.45, 1, 0, Easing.out(Easing.cubic));
	const scale = t < OUT ? zoomIn + drift : 1.03 + (2.88 - 1.03) * out + ease(t, OUT + 0.45, OUT + 9, 0, 0.06, Easing.linear);
	const glitchOn = (t > 0.1 && t < 1.15) || (t > DARK - 0.15 && t < DARK + 0.5) || (t > OUT - 0.05 && t < OUT + 0.25);
	const amt = glitchOn ? 0.4 + random(`g${f}`) * 0.6 : 0;
	const shake = t > 0.7 && t < 1.3 ? (1.3 - t) * 18 : 0;
	const sx = (random(`sx${f}`) - 0.5) * shake, sy = (random(`sy${f}`) - 0.5) * shake;
	const flash = interpolate(t, [0.7, 0.74, 1.05], [0, 0.85, 0], clamp);
	const dark = t > DARK && t < OUT ? (t < DARK + 0.5 ? (random(`d${f}`) > 0.5 ? 0.85 : 0.2) : 0.62) : 0;
	const src = staticFile('img/b02.png');
	const layer = (dx: number, tint?: string, op = 1) => (
		<AbsoluteFill style={{transform: `translate(${dx}px,0)`, opacity: op, mixBlendMode: tint ? 'screen' : undefined}}>
			<Img src={src} style={{width: '100%', height: '100%', filter: tint}} />
		</AbsoluteFill>
	);
	const bands = glitchOn
		? Array.from({length: 5}, (_, i) => {
				const y0 = random(`by${f}${i}`) * 1000;
				const h = 10 + random(`bh${f}${i}`) * 60;
				const dx = (random(`bx${f}${i}`) - 0.5) * 140 * amt;
				return (
					<AbsoluteFill key={i} style={{clipPath: `inset(${y0}px 0 ${1080 - y0 - h}px 0)`, transform: `translate(${dx}px,0)`}}>
						<Img src={src} style={{width: '100%', height: '100%'}} />
					</AbsoluteFill>
				);
		  })
		: null;
	return (
		<AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
			<AbsoluteFill style={{transformOrigin: `${MON[0]}px ${MON[1]}px`, transform: `translate(${sx}px,${sy}px) scale(${scale})`}}>
				{layer(0)}
				{amt > 0 && layer(-14 * amt, 'grayscale(1) sepia(1) saturate(8) hue-rotate(-50deg)', 0.45)}
				{amt > 0 && layer(14 * amt, 'grayscale(1) sepia(1) saturate(8) hue-rotate(150deg)', 0.45)}
				{bands}
			</AbsoluteFill>
			{glitchOn && <AbsoluteFill style={{background: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.18) 0 2px, transparent 2px 4px)'}} />}
			<AbsoluteFill style={{background: '#000', opacity: dark}} />
			<AbsoluteFill style={{background: '#fff', opacity: flash}} />
		</AbsoluteFill>
	);
};

// ---------- 5: whiteboard written in sync with the narration ----------
// Board corners in the frame (from Blender world_to_camera_view on the board plane).
const Q = {tl: [270.9, 146.3], tr: [1722.7, 99.2], br: [1727.7, 920.5], bl: [266.8, 884.9]};
const BW = 1770, BH = 875; // board texture size (crop of the 1920×1080 drawing at x 75, y 135)
const boardMatrix = () => {
	const [x0, y0] = Q.tl, [x1, y1] = Q.tr, [x2, y2] = Q.br, [x3, y3] = Q.bl;
	const dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3;
	const dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3;
	const det = dx1 * dy2 - dx2 * dy1;
	const g = (dx3 * dy2 - dx2 * dy3) / det, h = (dx1 * dy3 - dx3 * dy1) / det;
	const a = x1 - x0 + g * x1, b = x3 - x0 + h * x3, d = y1 - y0 + g * y1, e = y3 - y0 + h * y3;
	return `matrix3d(${a / BW},${d / BW},0,${g / BW},${b / BH},${e / BH},0,${h / BH},0,0,1,0,${x0},${y0},0,1)`;
};
const RED = '#c62828', BLUE = '#1a3fbf', GREEN = '#1d7a33';
const wb = (w: string) => LEAD + wt('s05', w);
const WB_TIMES = {title: 0.2, hospital: wb('hospital') - 0.3, defender: wb('defender') - 0.3, arrowHD: wb('defender') + 0.4, swarm: wb('attacker') - 0.2, arrowSH: wb('attacker') + 0.5, checker: wb('checker') - 0.3, arrowDC: wb('checker') + 0.4, rule: wb('approves') + 0.3, report: wb('then'), arrowCR: wb('then') + 0.6, notes: wb('then') + 1.2};
const Reveal: React.FC<{t: number; at: number; dur?: number; children: React.ReactNode; x: number; w: number; id: string}> = ({t, at, dur = 0.6, children, x, w, id}) => {
	const p = ease(t, at, at + dur, 0, 1, Easing.linear);
	return (
		<g>
			<defs>
				<clipPath id={id}>
					<rect x={x} y={0} width={w * p} height={1080} />
				</clipPath>
			</defs>
			<g clipPath={`url(#${id})`}>{children}</g>
		</g>
	);
};
const Stroke: React.FC<{t: number; at: number; d: string; c: string; dur?: number}> = ({t, at, d, c, dur = 0.5}) => {
	const p = ease(t, at, at + dur, 0, 1, Easing.inOut(Easing.quad));
	return <path d={d} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} fill="none" stroke={c} strokeWidth={5} strokeLinejoin="round" strokeLinecap="round" />;
};
const WbBox: React.FC<{t: number; at: number; x: number; y: number; w: number; title: string; sub: string; c?: string}> = ({t, at, x, y, w, title, sub, c = BLUE}) => (
	<g>
		<Stroke t={t} at={at} c={c} d={`M${x} ${y + 3} L${x + w - 2} ${y} L${x + w + 3} ${y + 130} L${x + 2} ${y + 134} Z`} />
		<Reveal t={t} at={at + 0.35} x={x} w={w} id={`r${x}`}>
			<text x={x + w / 2} y={y + 60} textAnchor="middle" fontFamily={HAND} fontSize={50} fontWeight={700} fill={c}>{title}</text>
		</Reveal>
		<Reveal t={t} at={at + 0.8} x={x} w={w} id={`s${x}`}>
			<text x={x + w / 2} y={y + 108} textAnchor="middle" fontFamily={HAND} fontSize={34} fill="#333">{sub}</text>
		</Reveal>
	</g>
);
const WbArrow: React.FC<{t: number; at: number; x1: number; x2: number; y: number}> = ({t, at, x1, x2, y}) => (
	<g>
		<Stroke t={t} at={at} c="#333" dur={0.3} d={`M${x1} ${y} Q${(x1 + x2) / 2} ${y - 8} ${x2} ${y + 2}`} />
		<Stroke t={t} at={at + 0.25} c="#333" dur={0.15} d={`M${x2 - 18} ${y - 12} L${x2} ${y + 2} L${x2 - 16} ${y + 16}`} />
	</g>
);
const WhiteboardView: React.FC<{t: number; len: number}> = ({t, len}) => {
	useHandFont();
	const s = ease(t, 0, len, 1.0, 1.035, Easing.linear);
	const W = WB_TIMES;
	return (
		<AbsoluteFill style={{transform: `scale(${s})`}}>
			<Img src={staticFile('img/b05.png')} style={{width: '100%', height: '100%'}} />
			<div style={{position: 'absolute', left: 0, top: 0, width: BW, height: BH, transformOrigin: '0 0', transform: boardMatrix(), opacity: 0.93}}>
				<svg width={BW} height={BH} viewBox={`75 135 ${BW} ${BH}`}>
					<Reveal t={t} at={W.title} dur={0.8} x={140} w={420} id="title">
						<text x={150} y={190} fontFamily={HAND} fontSize={70} fontWeight={700} fill="#222">How it works</text>
					</Reveal>
					<WbBox t={t} at={W.swarm} x={110} y={380} w={250} title="AI swarm" sub="the attacker" c={RED} />
					<WbArrow t={t} at={W.arrowSH} x1={370} x2={450} y={450} />
					<WbBox t={t} at={W.hospital} x={460} y={380} w={300} title="Fake hospital" sub="fake patients" />
					<WbArrow t={t} at={W.arrowHD} x1={770} x2={850} y={450} />
					<WbBox t={t} at={W.defender} x={860} y={380} w={300} title="AI defender" sub="writes new bait" />
					<WbArrow t={t} at={W.arrowDC} x1={1170} x2={1250} y={450} />
					<WbBox t={t} at={W.checker} x={1260} y={380} w={290} title="Rule checker" sub="final say" c={GREEN} />
					<WbArrow t={t} at={W.arrowCR} x1={1560} x2={1630} y={450} />
					<WbBox t={t} at={W.report} x={1640} y={380} w={200} title="Report" sub="" />
					<Reveal t={t} at={W.notes} dur={0.7} x={1640} w={220} id="notes">
						<text x={1740} y={600} textAnchor="middle" fontFamily={HAND} fontSize={34} fill="#333">↓ hospital, FBI,</text>
						<text x={1740} y={640} textAnchor="middle" fontFamily={HAND} fontSize={34} fill="#333">AI company</text>
					</Reveal>
					<Reveal t={t} at={W.rule} dur={1.0} x={620} w={700} id="rule">
						<text x={960} y={880} textAnchor="middle" fontFamily={HAND} fontSize={52} fill={RED} fontWeight={700}>AI suggests → simple rules decide</text>
					</Reveal>
				</svg>
			</div>
		</AbsoluteFill>
	);
};

// ---------- 7a: phone buzzes and the notification floats out ----------
const PHONE_BOX = {x: 645, y: 667, w: 296, h: 276};
const PHONE_TOP: [number, number] = [800, 715];
const BUZZ = [0.6, 1.5];
const PhoneView: React.FC<{t: number; len: number}> = ({t, len}) => {
	const f = Math.floor(t * FPS);
	const s = ease(t, 0, len, 1.0, 1.05, Easing.linear);
	const buzzing = BUZZ.some((b) => t > b && t < b + 0.55);
	const hop = BUZZ.reduce((a, b) => a + (t > b && t < b + 0.25 ? Math.sin(((t - b) / 0.25) * Math.PI) * 14 : 0), 0);
	const jx = buzzing ? (random(`px${f}`) - 0.5) * 7 : 0;
	const rot = buzzing ? (random(`pr${f}`) - 0.5) * 4 : 0;
	const pop = ease(t, 1.0, 1.55, 0, 1, Easing.out(Easing.back(1.6)));
	const fade = ease(t, 1.0, 1.25, 0, 1, Easing.linear);
	const bx = 1010, by = 360; // bubble top-left when settled
	const cx = interpolate(pop, [0, 1], [PHONE_TOP[0] - 60, bx]);
	const cy = interpolate(pop, [0, 1], [PHONE_TOP[1] - 40, by]);
	const bobY = Math.sin(t * 2.2) * 4 * pop;
	const tailX = cx + 40, tailY = cy + 150 + bobY; // tail leaves the bubble's lower-left
	const ptx = PHONE_TOP[0] + jx, pty = PHONE_TOP[1] - hop;
	const mx = (tailX + ptx) / 2 - 170, my = (tailY + pty) / 2 + 90;
	return (
		<AbsoluteFill style={{transform: `scale(${s})`, transformOrigin: '800px 600px'}}>
			<Img src={staticFile('img/b07n.png')} style={{width: '100%', height: '100%'}} />
			<Img src={staticFile('img/phone_sprite.png')} style={{position: 'absolute', left: PHONE_BOX.x + jx, top: PHONE_BOX.y - hop, width: PHONE_BOX.w, height: PHONE_BOX.h, transform: `rotate(${rot}deg)`}} />
			{buzzing && (
				<svg width={1920} height={1080} style={{position: 'absolute'}}>
					{[0, 1].map((i) => (
						<path key={i} d={`M${PHONE_BOX.x + 40 - i * 14} ${PHONE_BOX.y + 70 - hop} q-10 18 0 36 q10 18 0 36`} stroke="rgba(255,255,255,0.75)" strokeWidth={4} fill="none" strokeLinecap="round" />
					))}
					{[0, 1].map((i) => (
						<path key={`r${i}`} d={`M${PHONE_BOX.x + 256 + i * 14} ${PHONE_BOX.y + 70 - hop} q10 18 0 36 q-10 18 0 36`} stroke="rgba(255,255,255,0.75)" strokeWidth={4} fill="none" strokeLinecap="round" />
					))}
				</svg>
			)}
			{pop > 0 && (
				<>
					<svg width={1920} height={1080} style={{position: 'absolute', opacity: fade}}>
						<defs>
							<linearGradient id="wisp" x1={ptx} y1={pty} x2={tailX} y2={tailY} gradientUnits="userSpaceOnUse">
								<stop offset="0" stopColor="#fff" stopOpacity={0.15} />
								<stop offset="1" stopColor="#fff" stopOpacity={0.95} />
							</linearGradient>
						</defs>
						<path d={`M${ptx} ${pty} Q${mx} ${my} ${tailX - 22} ${tailY} L${tailX + 22} ${tailY} Q${mx + 34} ${my - 16} ${ptx} ${pty} Z`} fill="url(#wisp)" />
						<circle cx={ptx} cy={pty} r={5} fill="#fff" opacity={0.7} />
					</svg>
					<div style={{position: 'absolute', left: cx, top: cy + bobY, width: 620, opacity: fade, transform: `scale(${0.4 + 0.6 * pop})`, transformOrigin: '0% 100%', background: 'rgba(250,250,250,0.96)', borderRadius: 26, padding: '22px 26px', boxShadow: '0 18px 50px rgba(0,0,0,0.35)', fontFamily: FONT}}>
						<div style={{display: 'flex', alignItems: 'center', gap: 14, fontSize: 22, color: '#666'}}>
							<div style={{width: 40, height: 40, borderRadius: 10, background: '#0f6b6b', color: '#fff', fontWeight: 800, fontSize: 22, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>IS</div>
							<div style={{fontWeight: 600, color: '#333'}}>I-Spark Medical Center IT</div>
							<div style={{marginLeft: 'auto'}}>now</div>
						</div>
						<div style={{fontSize: 30, fontWeight: 700, color: '#111', marginTop: 14}}>Overnight AI attack on the decoy portal</div>
						<div style={{fontSize: 25, color: '#333', marginTop: 6}}>No real patient data reached. Morning report is ready.</div>
					</div>
				</>
			)}
		</AbsoluteFill>
	);
};

// ---------- walkthrough clip (scene 6 and the report in 7) ----------
const Clip: React.FC<{from: number; until: number; freeze?: string}> = ({from, until, freeze}) => {
	const t = useCurrentFrame() / FPS;
	if (freeze && t >= until - from) return <Img src={staticFile(freeze)} style={{width: '100%', height: '100%'}} />;
	return <OffthreadVideo src={staticFile('clips/scene6-clean.mp4')} startFrom={Math.round(from * FPS)} muted style={{width: '100%', height: '100%'}} />;
};
const Walkthrough = () => <Clip from={0} until={75} />;
const ReportClip = () => <Clip from={75} until={78.4} freeze="img/s6_last.png" />;

// ---------- the edit ----------
const I = (n: string) => `img/${n}.png`;
const steps = Array.from({length: 24}, (_, k) => (k + 1) / STEP_HZ).filter((a) => a < 12.6);
export const SCENES: Scene[] = [
	{id: 's01a', dur: 4.5, corner: '3:12 AM', drama: true, previs: true, fictional: true, shots: [{img: I('b01a'), from: 1.0, to: 1.06}], fx: [{src: 'night', at: 0, vol: 0.9}]},
	{id: 's01b', dur: 13, corner: '3:12 AM', drama: true, previs: true, shots: [{img: I('b01b'), from: 1.06, to: 1.24, walk: true}], overlay: Hallway,
		fx: [{src: 'hum', at: 0, vol: 0.5}, {src: 'drone', at: 2, vol: 0.5}, ...steps.map((a) => ({src: 'step', at: a, vol: 0.6})),
			{src: 'blip', at: 3.0}, {src: 'blip', at: 6.0}, {src: 'blip', at: 9.0}, {src: 'alert', at: 11.0, vol: 0.7}]},
	{id: 's02', lines: say('s02', 0.9), dur: 0.9 + V.s02.duration + 6.5, drama: true, previs: true, shots: [{view: AttackView}], overlay: Lower,
		fx: [{src: 'glitch', at: 0.1, vol: 0.9}, {src: 'whoosh', at: 0.2, vol: 0.8}, {src: 'impact', at: 0.7}, {src: 'alert', at: 1.2, vol: 0.7}, {src: 'glitch', at: DARK - 0.15, vol: 0.7}, {src: 'whoosh', at: OUT - 0.1, vol: 0.7}, {src: 'ring', at: OUT + 0.6, vol: 0.6}, {src: 'drone', at: 0, vol: 0.35}]},
	{id: 's03a', lines: say('s03a'), shots: [{card: C3a, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03b', lines: say('s03b'), shots: [{card: C3b, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03c', lines: say('s03c'), shots: [{card: C3c, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's03d', lines: say('s03d'), shots: [{card: C3d, from: 1, to: 1.04}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's04', lines: say('s04'), shots: [{img: I('r03'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}, {src: 'typing', at: 1.0, vol: 0.5}]},
	{id: 's05', lines: say('s05'), dur: LEAD + V.s05.duration + 2.4, previs: true, shots: [{view: WhiteboardView}],
		fx: [{src: 'whoosh', at: 0}, ...Object.values(WB_TIMES).filter((a, i, all) => all.indexOf(a) === i).map((a) => ({src: 'marker', at: a, vol: 0.7}))]},
	{id: 's06', dur: 75, lines: [{id: 'w1', at: 0.5}, {id: 'w2', at: 14}, {id: 'w3', at: 28}, {id: 'w4', at: 42}, {id: 'w5', at: 49.5}, {id: 'w6', at: 56}, {id: 'w7', at: 61}], shots: [{card: Walkthrough}],
		fx: [{src: 'whoosh', at: 0}, {src: 'typing', at: 3.0, vol: 0.35}, {src: 'drone', at: 0, vol: 0.25}, {src: 'alert', at: 15.0, vol: 0.5}, {src: 'typing', at: 29.5, vol: 0.35}, {src: 'buzz', at: 49.5 + wt('w5', 'blocked'), vol: 0.8}, {src: 'ding', at: 49.5 + wt('w5', 'approved'), vol: 0.8}, {src: 'buzz', at: 59.0, vol: 0.6}, {src: 'pickup', at: 61 + wt('w7', 'code'), vol: 0.9}, {src: 'drone', at: 55, vol: 0.2}]},
	{id: 's07a', dur: 0.4 + V.w8.duration + 0.4, corner: '7:02 AM', previs: true, lines: say('w8', 0.4), shots: [{view: PhoneView}],
		fx: [{src: 'birds', at: 0, vol: 0.45}, {src: 'vibrate', at: 0.6, vol: 0.9}, {src: 'vibrate', at: 1.5, vol: 0.9}, {src: 'ping', at: 1.05}, {src: 'whoosh', at: 1.0, vol: 0.5}]},
	{id: 's07b', dur: 0.3 + V.w9.duration + 0.9, lines: say('w9', 0.3), shots: [{card: ReportClip}], fx: [{src: 'whoosh', at: 0, vol: 0.6}]},
	{id: 's08', lines: say('s08'), shots: [{img: I('v08'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's09', lines: say('s09'), shots: [{img: I('r07'), from: 1.0, to: 1.02}], fx: [{src: 'whoosh', at: 0}]},
	{id: 's11', lines: say('s11'), previs: true, fictional: true, dur: V.s11.duration + LEAD + 2.5, shots: [{img: I('b11a'), from: 1.0, to: 1.06}, {img: I('b11b'), at: 6.4, from: 1.0, to: 1.06}], overlay: TeamLine, fx: [{src: 'birds', at: 0, vol: 0.7}]},
	{id: 'end', dur: 5, shots: [{card: EndCard}], fx: [{src: 'whoosh', at: 0}]},
];
const durOf = (s: Scene) => s.dur ?? LEAD + V[s.lines![0].id].duration + TAIL;
export const totalSeconds = SCENES.reduce((a, s) => a + durOf(s), 0);
export const sceneStarts = (() => {
	let a = 0;
	return Object.fromEntries(SCENES.map((s) => { const r = [s.id, a] as const; a += durOf(s); return r; }));
})();
const SFX_LEN: Record<string, number> = {night: 8, hum: 16, drone: 20, birds: 10, typing: 3, ring: 3.2, alert: 1.1, whoosh: 0.55, step: 0.25, blip: 0.12, buzz: 0.35, ding: 1, ping: 0.6, pickup: 0.8, impact: 1.4, glitch: 0.9, marker: 0.7, vibrate: 0.6};

const ShotView: React.FC<{shot: Shot; len: number}> = ({shot, len}) => {
	const t = useCurrentFrame() / FPS;
	const p = interpolate(t, [0, len], [0, 1], {...clamp, easing: Easing.inOut(Easing.quad)});
	const sc = (shot.from ?? 1) + ((shot.to ?? 1) - (shot.from ?? 1)) * (shot.walk ? t / len : p);
	const x = shot.x ? shot.x[0] + (shot.x[1] - shot.x[0]) * p : 0;
	const y = shot.y ? shot.y[0] + (shot.y[1] - shot.y[0]) * p : 0;
	const fade = interpolate(t, [0, 0.3], [0, 1], clamp);
	const Card = shot.card, View = shot.view;
	if (View) return <AbsoluteFill style={{opacity: fade}}><View t={t} len={len} /></AbsoluteFill>;
	return (
		<AbsoluteFill style={{opacity: fade, transform: `${shot.walk ? walkTransform(t) + ' ' : ''}translate(${x}px, ${y}px) scale(${sc})`}}>
			{Card ? <Card /> : <Img src={staticFile(shot.img!)} style={{width: '100%', height: '100%'}} />}
		</AbsoluteFill>
	);
};

const Captions: React.FC<{lines: Line[]}> = ({lines: ls}) => {
	const t = useCurrentFrame() / FPS;
	const lines: Word[][] = [];
	for (const l of ls) {
		let cur: Word[] = [];
		for (const w0 of V[l.id].words) {
			const w = {...w0, start: w0.start + l.at, end: w0.end + l.at};
			cur.push(w);
			const len = cur.reduce((a, b) => a + b.text.length + 1, 0);
			if (/[.!?:]$/.test(w.text) || len > 46) { lines.push(cur); cur = []; }
		}
		if (cur.length) lines.push(cur);
	}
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
		<AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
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
			{s.lines && <Captions lines={s.lines} />}
		</AbsoluteFill>
	);
};

export const Round1: React.FC = () => (
	<AbsoluteFill style={{background: '#000'}}>
		{SCENES.map((s) => {
			const len = durOf(s);
			return (
				<Sequence key={s.id} from={Math.round(sceneStarts[s.id] * FPS)} durationInFrames={Math.round(len * FPS)}>
					<SceneView s={s} len={len} />
					{(s.lines ?? []).map((l) => (
						<Sequence key={l.id} from={Math.round(l.at * FPS)}><Audio src={staticFile(`voice/${l.id}.wav`)} /></Sequence>
					))}
					{(s.fx ?? []).map((fx, i) => {
						const d = Math.min(SFX_LEN[fx.src] ?? 2, len - fx.at);
						return (
							<Sequence key={i} from={Math.round(fx.at * FPS)} durationInFrames={Math.max(1, Math.round(d * FPS))}>
								<Audio src={staticFile(`sfx/${fx.src}.wav`)} volume={(f) => (fx.vol ?? 1) * (s.lines ? 0.75 : 1) * interpolate(f, [Math.max(0, d * FPS - 12), d * FPS], [1, 0], clamp)} />
							</Sequence>
						);
					})}
				</Sequence>
			);
		})}
	</AbsoluteFill>
);
