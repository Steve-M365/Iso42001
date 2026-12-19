# ISO/IEC 42001 Video Course — Original Study Series

For Steve Meller. Original material written for private study, structured
around the public ISO/IEC 42001 AIMS concepts and the PECB exam domains.
Not affiliated with PECB or Mindset Cyber; no third-party course content,
slides, questions or recordings are reproduced.

## Format
- 6 modules, 4 lessons each, 8–12 minutes per lesson
- Each lesson: script (.md), slides (generated PNG), narration (TTS), MP4
- Quiz per module (original questions), artefact template per module

## Modules
1. AIMS foundations — scope, context, interested parties, leadership
2. Planning — AI policy, objectives, risk & impact assessment
3. Support & operation — resources, competence, data, lifecycle controls
4. Human oversight & transparency — accountability, explainability, disclosure
5. Performance evaluation — monitoring, KRIs, internal audit, management review
6. Improvement & APRA overlay — incidents, corrective action, CPS 230/234, APP 1.7

## Production pipeline
`scripts/build_lesson.py` renders slides from a lesson script, synthesises
narration, and muxes MP4 with ffmpeg. GitHub Actions workflow renders on
push; GitHub Pages can host the lesson index. Repo is local until Steve
approves pushing to GitHub (Steve-M365).
