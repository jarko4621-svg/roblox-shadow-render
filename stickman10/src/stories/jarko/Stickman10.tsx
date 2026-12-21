import type { Caption } from "@remotion/captions";
import React from "react";
import { AbsoluteFill, interpolate, Sequence, useCurrentFrame } from "remotion";
import { Dog } from "../../kit/Dog";
import { Cam, Captions, type CapLine, Hud, Vignette } from "../../kit/Overlays";
import { HALE, JUNE, MARCO, PASSENGERS, STAND, Stick, WALT, walk, YOU } from "../../kit/Stick";
import { City, Hallway, Stairwell, Svg } from "../../sets/Sets";
import { Checkout, Clipboard, Counter, FreezerAisle, PizzaBox, SF, StoreDefs } from "../../sets/Store";
import { Carriage, Case, HandPhone, T } from "../../sets/Train";
import { Corridor, ShelterHall, SteelDoor, TF, TunnelTrack } from "../../sets/Tunnel";

export const STICK10_TOTAL = 300;
const words = (text: string, durMs: number): Caption[] => {
  const ws = text.split(/\s+/);
  return ws.map((w, i) => ({
    text: (i ? " " : "") + w,
    startMs: Math.round((i / ws.length) * durMs),
    endMs: Math.round(((i + 1) / ws.length) * durMs),
    timestampMs: Math.round(((i + 0.5) / ws.length) * durMs),
    confidence: null,
  }));
};
// voice starts at frame 6 (0.2s), stretched x1/0.88
const CAPS: CapLine[] = [
  { start: 6, end: 86, words: words("At midnight, the store locked its doors.", 2470), yellow: ["MIDNIGHT", "LOCKED"] },
  { start: 94, end: 206, words: words("Then the last train stopped... but nobody got off.", 3470), yellow: ["LAST", "TRAIN", "NOBODY"] },
  { start: 216, end: 292, words: words("Someone was already inside.", 2270), yellow: ["SOMEONE", "INSIDE"] },
];

const ramp = (f: number, a: number, b: number) =>
  interpolate(f, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

/** 12 shots x 25 frames. Hero = YOU (red band) in every shot, moving from frame 1. */
const Shot: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame();
  const bob = Math.sin(f / 3) * 4;
  switch (i) {
    case 0: // store checkout, whole crew + dog (photo 1)
      return (<Cam dur={25} from={1.0} to={1.12} origin="50% 66%"><Svg><StoreDefs /><Checkout door={0} />
        <Stick x={150} floor={SF.floor} look={JUNE} pose={{ ...STAND, armF: [0.9, 1.0] }} lookAt={0.6} />
        <Counter />
        <Stick x={430 + f * 3} floor={SF.floor} look={YOU} pose={walk(f / 9, 0.8)} lookAt={0.6} holdF={<PizzaBox />} />
        <Stick x={660} floor={SF.floor} facing={-1} look={WALT} pose={{ ...STAND, headTilt: 0.08 * Math.sin(f / 5) }} lookAt={0.7} />
        <Dog x={800} floor={SF.floor} facing={-1} wag={Math.sin(f / 2.5) * 0.6} />
        <Stick x={950} floor={SF.floor} facing={-1} look={MARCO} pose={{ ...STAND, armF: [0.9, 1.3] }} lookAt={0.6} holdF={<Clipboard />} />
      </Svg></Cam>);
    case 1: // freezer aisle close
      return (<Cam dur={25} from={1.25} to={1.4} origin="48% 68%"><Svg><StoreDefs /><FreezerAisle />
        <Stick x={380 + f * 9} floor={SF.floor} look={YOU} pose={walk(f / 8, 0.95)} lookAt={0.5} holdF={<PizzaBox />} />
        <Stick x={880} floor={SF.floor} facing={-1} look={HALE} pose={{ ...STAND, armF: [0.5, 0.4], headTilt: 0.1 }} lookAt={0.8} />
      </Svg></Cam>);
    case 2: // doors lock
      return (<Cam dur={25} from={1.05} to={1.18} origin="50% 62%" shake={f > 16 && f < 20 ? 7 : 0}><Svg><StoreDefs />
        <Checkout door={1 - ramp(f, 2, 16)} />
        <Stick x={300 + f * 5} floor={SF.floor} look={YOU} pose={walk(f / 8, 0.9)} lookAt={0.8} holdF={<PizzaBox />} />
        <Stick x={820} floor={SF.floor} facing={-1} look={MARCO} pose={{ ...STAND, armF: [1.2, 0.2] }} lookAt={0.8} />
        <Dog x={640} floor={SF.floor} wag={0} bark={Math.max(0, Math.sin(f / 3))} crouch={0.5} />
      </Svg></Cam>);
    case 3: // city night, hero runs
      return (<Cam dur={25} from={1.0} to={1.1} pan={[-40, 0]}><Svg><City />
        <Stick x={220 + f * 22} floor={1660} look={YOU} pose={walk(f / 6, 1.2)} lookAt={0.7} />
      </Svg></Cam>);
    case 4: // stairwell down to metro
      return (<Cam dur={25} from={1.0} to={1.12} origin="50% 60%"><Svg><Stairwell dark floorNum="4" />
        <Stick x={180 + f * 26} floor={1780 - (180 + f * 26) * 0.62 + 60} scale={0.95} look={YOU} pose={walk(f / 6.5, 1.1)} lookAt={0.6} />
      </Svg></Cam>);
    case 5: // tunnel, train arrives
      return (<Cam dur={25} from={1.0} to={1.08} shake={f % 8 < 2 ? 4 : 0}><Svg>
        <TunnelTrack scroll={f * 30} train trainX={-500 + f * 62} />
        <Stick x={880} floor={TF.floor} facing={-1} look={YOU} pose={{ ...STAND, lean: -0.06, headTilt: 0.06 * Math.sin(f / 4) }} lookAt={0.9} />
      </Svg></Cam>);
    case 6: // carriage, passengers (photo 2)
      return (<Cam dur={25} from={1.02} to={1.14} origin="46% 66%"><Svg>
        <Carriage travel={900 - f * 36} door={0} />
        <Stick x={250} floor={T.floor} look={PASSENGERS[0]} pose={{ ...STAND, legF: [1.35, 1.5], legB: [1.2, 1.65], armF: [0.6, 0.9] }} hip={[250, 1420]} lookAt={0.3} />
        <Stick x={430} floor={T.floor} look={YOU} pose={{ ...STAND, armF: [0.7, 1.1], headTilt: 0.05 * Math.sin(f / 4) }} lookAt={0.7} holdF={<HandPhone alert={ramp(f, 8, 14)} />} />
        <Stick x={700} floor={T.floor} facing={-1} look={PASSENGERS[1]} pose={{ ...STAND, armF: [2.2, 0.6], armB: [0.4, 0.4] }} lookAt={0.6} />
        <Stick x={960} floor={T.floor} facing={-1} look={PASSENGERS[3]} pose={{ ...STAND, legF: [1.35, 1.5], legB: [1.2, 1.65], armF: [0.9, 0.2] }} hip={[960, 1420]} lookAt={0.5} holdF={<Case />} />
      </Svg></Cam>);
    case 7: // doors open, nobody gets off
      return (<Cam dur={25} from={1.15} to={1.28} origin="60% 64%"><Svg>
        <Carriage travel={0} door={ramp(f, 3, 14)} />
        <Stick x={430} floor={T.floor} look={YOU} pose={{ ...STAND, armF: [0.7, 1.1], lean: 0.05 }} lookAt={0.9} holdF={<HandPhone alert={1} />} />
        <Stick x={880} floor={T.floor} facing={-1} look={PASSENGERS[4]} pose={{ ...STAND, headTilt: 0.14 }} lookAt={0.9} />
      </Svg></Cam>);
    case 8: // corridor, hero walks, phone light
      return (<Cam dur={25} from={1.0} to={1.12} pan={[30, 0]}><Svg>
        <Corridor scroll={f * 18} phoneX={300 + f * 16} />
        <Stick x={300 + f * 16} floor={TF.floor} look={YOU} pose={walk(f / 7, 1.0)} lookAt={0.7} holdF={<HandPhone alert={0.7} />} />
      </Svg></Cam>);
    case 9: // steel door opens by itself
      return (<Cam dur={25} from={1.1} to={1.24} origin="62% 62%" shake={f > 14 && f < 18 ? 6 : 0}><Svg>
        <SteelDoor open={ramp(f, 8, 22)} />
        <Stick x={330 + f * 6} floor={TF.floor} look={YOU} pose={f < 10 ? walk(f / 7, 1.0) : { ...STAND, lean: -0.1, armF: [1.1, 0.5] }} lookAt={0.9} holdF={<HandPhone alert={1} />} />
      </Svg></Cam>);
    case 10: // shelter hall, shadow figure far
      return (<Cam dur={25} from={1.0} to={1.16} origin="55% 64%"><Svg><ShelterHall />
        <Stick x={760} floor={1660} scale={0.8} facing={-1} look={{ body: "#17181c", skin: "#26282e", blankEyes: true }} pose={{ ...STAND, headTilt: 0.3 + 0.05 * Math.sin(f / 6) }} lookAt={0.9} />
        <Stick x={300 + f * 8} floor={1660} look={YOU} pose={walk(f / 7.5, 0.95)} lookAt={0.9} holdF={<HandPhone alert={1} />} />
      </Svg></Cam>);
    default: // back in store, someone inside, loop to shot 0
      return (<Cam dur={25} from={1.18} to={1.02} origin="50% 66%"><Svg><StoreDefs /><Checkout door={0} />
        <Stick x={550} floor={SF.floor - 270} scale={0.72} look={{ body: "#17181c", skin: "#26282e", blankEyes: true }} pose={{ ...STAND, headTilt: 0.32 }} lookAt={0} />
        <Stick x={150} floor={SF.floor} look={JUNE} pose={{ ...STAND, armF: [0.9, 1.0] }} lookAt={0.9} />
        <Counter />
        <Stick x={430} floor={SF.floor + bob * 0} look={YOU} pose={{ ...STAND, armF: [1.0, 1.2], lean: -0.05 }} lookAt={0.9} holdF={<PizzaBox />} />
        <Dog x={800} floor={SF.floor} facing={-1} wag={0} bark={Math.max(0, Math.sin(f / 3))} crouch={0.6} />
        <Stick x={950} floor={SF.floor} facing={-1} look={MARCO} pose={{ ...STAND, armF: [0.9, 1.3] }} lookAt={0.9} holdF={<Clipboard />} />
      </Svg></Cam>);
  }
};

const HUDS: [string, string][] = [
  ["11:58 PM", "FRESHCO · CHECKOUT"], ["11:59 PM", "FRESHCO · FREEZER"], ["12:00 AM", "FRESHCO · DOORS"],
  ["12:01 AM", "CITY · NIGHT"], ["12:02 AM", "METRO · STAIRS"], ["12:03 AM", "LINE 4 · TUNNEL"],
  ["12:04 AM", "LINE 4 · LAST TRAIN"], ["12:04 AM", "LINE 4 · DOORS"], ["12:05 AM", "METRO · CORRIDOR"],
  ["12:06 AM", "METRO · STEEL DOOR"], ["12:07 AM", "METRO · SHELTER"], ["12:08 AM", "FRESHCO · INSIDE"],
];

export const Stickman10: React.FC = () => (
  <AbsoluteFill style={{ background: "black" }}>
    {HUDS.map(([time, place], i) => (
      <Sequence key={i} from={i * 25} durationInFrames={25}>
        <Shot i={i} />
        <Hud time={time} place={place} countdown={null} />
      </Sequence>
    ))}
    <Vignette strength={0.55} />
    <Captions lines={CAPS} />
  </AbsoluteFill>
);
