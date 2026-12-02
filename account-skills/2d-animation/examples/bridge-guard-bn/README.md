# Example: সেতুর পাহারাদার (Bangla, ~11 s test)

A short Bangla test of the engine: `lang: "bn"`, Bangla labels/stamp/counter/polaroid caption, the `bridge` set, two cast members.
The matching English version is in `../bridge-guard-en/`. Both were rendered with a silent placeholder voice and hand-written timing
(no voice needed for a look test): copy the folder, add `voice.wav` reading `script.txt`, then
`python3 -m engine align <P> && python3 -m engine all <P>`.
