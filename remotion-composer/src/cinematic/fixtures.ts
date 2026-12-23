import { CinematicRendererProps } from "./types";

export const signalFromTomorrowWithMusicFixture: CinematicRendererProps = {
  titleFontSize: 78,
  titleWidth: 1320,
  signalLineCount: 18,
  music: {
    src: "audio/signal-ambient.wav",
    volume: 1,
    fadeInSeconds: 1.5,
    fadeOutSeconds: 2,
  },
  scenes: [
    {
      id: "sc1",
      kind: "title",
      startSeconds: 0,
      durationSeconds: 5,
      text: "THE SIGNAL AWAKENS",
      accent: "#89d7ff",
      intensity: 1,
    },
    {
      id: "sc2",
      kind: "title",
      startSeconds: 5,
      durationSeconds: 5,
      text: "THE SIGNAL CAME FROM EARTH.",
      accent: "#a6e6ff",
      intensity: 1.15,
    },
    {
      id: "sc3",
      kind: "title",
      startSeconds: 10,
      durationSeconds: 5,
      text: "SIGNAL FROM TOMORROW",
      accent: "#d6f1ff",
      intensity: 0.9,
    },
  ],
};
