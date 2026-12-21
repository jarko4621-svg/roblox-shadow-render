import { Composition } from "remotion";
import { Stickman10, STICK10_TOTAL } from "./stories/jarko/Stickman10";
export const RemotionRoot: React.FC = () => (
  <Composition id="Stickman10" component={Stickman10} durationInFrames={STICK10_TOTAL} fps={30} width={1080} height={1920} />
);
