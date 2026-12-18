import React from 'react';
import {AbsoluteFill} from 'remotion';
import {R, hand, tmono, ui, useHandFont} from './real';

/* Pencil-style storyboard frames for shots the team films. */
const P = '#3a3a3a';
const S: React.FC<{children: React.ReactNode; note: string; tag?: string}> = ({children, note, tag = 'Shot sketch: team films this'}) => {
	useHandFont();
	return (
		<AbsoluteFill style={{background: '#f4f1ea'}}>
			<svg width={1920} height={1080} style={{position: 'absolute'}} fill="none" stroke={P} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round">
				{children}
			</svg>
			<div style={{position: 'absolute', left: 40, bottom: 26, right: 40, fontFamily: hand, fontSize: 44, color: '#222', fontWeight: 700}}>{note}</div>
			<div style={{position: 'absolute', right: 30, top: 24, fontFamily: ui, fontSize: 20, color: '#fff', background: '#0008', padding: '4px 10px', borderRadius: 6}}>{tag}</div>
		</AbsoluteFill>
	);
};
const T: React.FC<{x: number; y: number; s?: number; c?: string; children: React.ReactNode; a?: 'start' | 'middle'}> = ({x, y, s = 40, c = '#222', children, a = 'start'}) => (
	<text x={x} y={y} fontFamily={hand} fontSize={s} fill={c} stroke="none" fontWeight={700} textAnchor={a}>
		{children}
	</text>
);
const Box: React.FC<{x: number; y: number; w: number; lines: string[]; red?: boolean}> = ({x, y, w, lines, red}) => (
	<g>
		<rect x={x} y={y} width={w} height={22 + lines.length * 30} rx={6} fill="#1e1e1e" stroke="none" />
		{lines.map((l, i) => (
			<text key={i} x={x + 14} y={y + 36 + i * 30} fontFamily={tmono} fontSize={22} fill={red ? '#ff6961' : '#d4d4d4'} stroke="none">
				{l}
			</text>
		))}
	</g>
);

/* 1a exterior at night */
export const N1a: React.FC = () => (
	<S note="1a · Real hospital at night, from the public sidewalk. 3 s. No name visible.">
		<rect x={0} y={0} width={1920} height={990} fill="#1c2330" stroke="none" />
		<path d="M300 900 L300 330 L1100 330 L1100 900" stroke="#8a93a3" />
		<path d="M1100 900 L1100 450 L1600 450 L1600 900" stroke="#8a93a3" />
		{Array.from({length: 5}).map((_, r) =>
			Array.from({length: 7}).map((_, c) => (
				<rect key={`${r}${c}`} x={350 + c * 105} y={380 + r * 100} width={60} height={50} fill={(r * 7 + c) % 3 ? '#e8c76a' : '#2b3446'} stroke="#8a93a3" strokeWidth={2} />
			)),
		)}
		<path d="M1180 520 h340 M1180 600 h340 M1180 680 h340" stroke="#e8c76a" strokeWidth={10} />
		<rect x={600} y={260} width={200} height={50} stroke="#ff6961" />
		<T x={700} y={296} s={36} c="#ff6961" a="middle">EMERGENCY</T>
		<path d="M0 900 L1920 900" stroke="#8a93a3" />
		<text x={80} y={110} fontFamily={tmono} fontSize={44} fill="#fff" stroke="none">3:12 AM</text>
	</S>
);

/* 1b hallway POV */
export const N1b: React.FC = () => (
	<S note="1b · Handheld walk down our hallway set. Each door = a hospital system. Boxes pop up as we pass.">
		<path d="M0 60 L760 420 L1160 420 L1920 60" />
		<path d="M0 1000 L760 640 L1160 640 L1920 1000" />
		<rect x={760} y={420} width={400} height={220} />
		<path d="M150 130 L150 930 M420 260 L420 790 M600 345 L600 705" />
		<path d="M1770 130 L1770 930 M1500 260 L1500 790 M1320 345 L1320 705" />
		<rect x={190} y={330} width={190} height={60} fill="#fff" />
		<T x={285} y={372} s={34} a="middle">RADIOLOGY</T>
		<rect x={1530} y={360} width={200} height={60} fill="#fff" />
		<T x={1630} y={402} s={34} a="middle">PHARMACY</T>
		<rect x={1340} y={430} width={150} height={44} fill="#fff" />
		<T x={1415} y={462} s={26} a="middle">RECORDS</T>
		<Box x={120} y={430} w={560} lines={['GET /imaging/worklist  200']} />
		<Box x={1180} y={500} w={560} lines={['GET /api/orders  200']} />
		<Box x={700} y={700} w={560} lines={['GET /api/patients  200', 'agent> found patient records']} red />
		<text x={80} y={110} fontFamily={tmono} fontSize={40} fill="#222" stroke="none">3:12 AM</text>
		<T x={1500} y={110} s={34} c="#b00">Dramatization</T>
	</S>
);

/* 2 nurse station downtime */
export const N2: React.FC = () => (
	<S note="2 · Nurse-station set. Screen goes gray, staff grab paper, phone: “We're on diversion.”">
		<path d="M100 720 L1820 720" />
		<path d="M100 720 L100 1000 M1820 720 L1820 1000" />
		<rect x={600} y={200} width={720} height={430} fill="#d9d9d9" />
		<rect x={640} y={240} width={640} height={350} fill="#9a9a9a" />
		<text x={960} y={390} fontFamily={ui} fontSize={36} fill="#fff" stroke="none" textAnchor="middle" fontWeight={700}>SYSTEM UNAVAILABLE</text>
		<text x={960} y={440} fontFamily={ui} fontSize={26} fill="#fff" stroke="none" textAnchor="middle">Downtime procedures in effect</text>
		<path d="M940 630 L920 720 M980 630 L1000 720" />
		<rect x={240} y={560} width={220} height={150} />
		<path d="M260 600 h180 M260 630 h150 M260 660 h170" strokeWidth={2} />
		<T x={240} y={540} s={34}>paper forms</T>
		<path d="M200 520 q40 -60 90 -20" />
		<rect x={1440} y={600} width={220} height={110} rx={16} />
		<path d="M1470 600 q80 -90 160 0" />
		<T x={1430} y={560} s={34}>phone ringing</T>
		<T x={1450} y={130} s={34} c="#b00">Dramatization</T>
		<rect x={120} y={800} width={980} height={70} fill="#fff" stroke="none" />
		<rect x={120} y={800} width={10} height={70} fill={R.red} stroke="none" />
		<text x={150} y={846} fontFamily={ui} fontSize={26} fill="#222" stroke="none">Brockton Hospital, MA, Apr 2026: ambulances diverted, chemo canceled</text>
	</S>
);

/* 3 problem in numbers */
export const N3: React.FC = () => (
	<AbsoluteFill style={{background: '#fff', fontFamily: ui, color: '#111'}}>
		<div style={{position: 'absolute', left: 120, top: 150, fontSize: 200, fontWeight: 700, letterSpacing: -6}}>697</div>
		<div style={{position: 'absolute', left: 130, top: 400, fontSize: 52, fontWeight: 600}}>major health data breaches in 2025</div>
		<div style={{position: 'absolute', left: 130, top: 480, fontSize: 52}}>
			about <b>61 million</b> people affected
		</div>
		<div style={{position: 'absolute', left: 130, top: 600, fontSize: 24, color: R.gray}}>HIPAA Journal, Dec 2025 breach report (HHS OCR portal; count may still rise)</div>
		<div style={{position: 'absolute', right: 120, top: 170, width: 520, height: 600, border: '3px dashed #999', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 30, color: R.gray, textAlign: 'center'}}>
			cut to Ethan
			<br />
			on camera
		</div>
		<div style={{position: 'absolute', left: 130, top: 760, fontSize: 30, color: '#333', lineHeight: 1.6}}>
			Next cards: AI ran 80–90% of a campaign · 17+ orgs extorted incl. healthcare · 6,100 US hospitals, 1,797 rural
		</div>
		<div style={{position: 'absolute', right: 30, bottom: 24, fontSize: 20, color: '#fff', background: '#0008', padding: '4px 10px', borderRadius: 6}}>Number card · real, cited</div>
	</AbsoluteFill>
);

/* 7 IT person at 7 AM */
export const N7: React.FC = () => (
	<S note="7 · 7 AM. Our “IT person” (a teammate) reads the report on a phone, coffee in hand.">
		<circle cx={700} cy={330} r={110} />
		<path d="M520 1000 Q520 560 700 520 Q880 560 880 1000" />
		<rect x={980} y={300} width={300} height={560} rx={36} fill="#fff" />
		<rect x={1005} y={350} width={250} height={460} fill="#f4f4f4" stroke="none" />
		<text x={1020} y={390} fontFamily={ui} fontSize={20} fill="#222" stroke="none" fontWeight={700}>Security notice</text>
		<text x={1020} y={420} fontFamily={ui} fontSize={17} fill="#444" stroke="none">AI agent in decoy, 41 min</text>
		<text x={1020} y={446} fontFamily={ui} fontSize={17} fill="#444" stroke="none">No real data reached</text>
		<text x={1020} y={472} fontFamily={ui} fontSize={17} fill={R.red} stroke="none">Action: 2-step sign-in</text>
		<path d="M820 640 Q930 600 990 560" />
		<rect x={300} y={600} width={120} height={150} rx={12} />
		<path d="M420 640 q50 20 0 70" />
		<path d="M330 570 q10 -30 0 -50 M370 570 q10 -30 0 -50" strokeWidth={3} />
		<text x={1500} y={160} fontFamily={tmono} fontSize={44} fill="#222" stroke="none">7:02 AM</text>
	</S>
);

/* 8 deployment */
export const N8: React.FC = () => (
	<S note="8 · Whiteboard: the decoy runs beside the real portal. Attackers hit the decoy." tag="Planned design · drawn on a whiteboard">
		<rect x={180} y={160} width={1100} height={640} strokeDasharray="18 12" />
		<T x={210} y={210} s={44}>Hospital network</T>
		<rect x={260} y={300} width={360} height={200} />
		<T x={440} y={390} s={48} a="middle">Real portal</T>
		<T x={440} y={440} s={34} a="middle">real patients</T>
		<rect x={800} y={300} width={360} height={200} stroke="#1a3fbf" />
		<T x={980} y={390} s={48} c="#1a3fbf" a="middle">Our decoy</T>
		<T x={980} y={440} s={34} a="middle">fake patients</T>
		<rect x={800} y={560} width={360} height={150} stroke="#1d7a33" />
		<T x={980} y={630} s={40} c="#1d7a33" a="middle">AI defender +</T>
		<T x={980} y={676} s={40} c="#1d7a33" a="middle">rule checker</T>
		<path d="M980 500 L980 560" />
		<T x={1560} y={300} s={52} c={R.red} a="middle">AI swarm</T>
		<path d="M1480 340 Q1300 360 1170 390" stroke={R.red} strokeWidth={6} />
		<path d="M1190 372 L1166 392 L1196 404" stroke={R.red} strokeWidth={6} />
		<path d="M1480 380 Q1300 470 1170 430" stroke={R.red} strokeWidth={6} />
		<path d="M1160 760 L1560 860" />
		<T x={1580} y={880} s={40}>report → IT person</T>
	</S>
);

/* 11 dawn + team */
export const N11: React.FC = () => (
	<S note="11 · Same spot as 1a, at dawn. Then all four of us at a table, one line each.">
		<rect x={0} y={0} width={960} height={990} fill="#f6d9b5" stroke="none" />
		<path d="M80 900 L80 420 L700 420 L700 900" />
		{Array.from({length: 4}).map((_, r) =>
			Array.from({length: 5}).map((_, c) => <rect key={`${r}${c}`} x={120 + c * 115} y={460 + r * 100} width={60} height={50} />),
		)}
		<circle cx={820} cy={300} r={70} stroke="#e08a2e" />
		<path d="M0 900 L960 900" />
		<path d="M960 0 L960 990" />
		<path d="M1060 760 L1840 760" />
		{[1140, 1320, 1500, 1680].map((x) => (
			<g key={x}>
				<circle cx={x + 40} cy={520} r={50} />
				<path d={`M${x - 20} 760 Q${x - 20} 600 ${x + 40} 590 Q${x + 100} 600 ${x + 100} 760`} />
				<path d={`M${x} 760 L${x + 20} 700 L${x + 90} 700 L${x + 80} 760`} strokeWidth={3} />
			</g>
		))}
		<T x={1440} y={160} s={44} a="middle">“We're [team name]…”</T>
	</S>
);
