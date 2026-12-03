# What broke on tech/AI X — Dec 3, 2026

Video (103s, 1280x720): https://renders.heyseal.ai/deliverables/3af6dff4-961b-47d5-840c-77eaf506f998/dff9cc65-e5be-4082-9a13-fe494e493edb.mp4

## Script (v1, as voiced)
1. So the loudest thing on tech Twitter today isn't a model launch. It's the NSA.
2. This week the NSA told everyone running national security systems to speed up the move to post-quantum cryptography, now. The line that set people off: it says frontier AI companies privately told the government about new findings that affect some encryption in use today. It doesn't say which findings, or which systems.
3. Elon posted that older protocols are no longer secure. Matthew Prince from Cloudflare said we're not doomed, but this is no longer a drill. And the Kobeissi Letter posted Bitcoin down more than ten percent, under fifty-three thousand.
4. The pushback is real though. Cryptographer Nadim Kobeissi pointed out the NSA itself says this isn't an immediate, widespread threat, and that it dropped P-256 from its suite about ten years ago. Nothing published so far shows an actual break.
5. Same day, Anthropic put out a paper saying an internal Claude model built a counterexample to the invariant subspace problem for Hilbert spaces. That question's been open since the 1930s, and the answer it reports is no. There's a Lean proof attached. It's still a claim, not peer reviewed, and per the paper, Claude took inspiration from an OpenAI result on hyperinvariant subspaces from October.
6. Bernie Sanders went to the Senate floor and called AI a national emergency. He wants legislation that pauses advanced AI and bans superintelligence.
7. And the OpenAI versus Musk fight over Cursor ended quietly. OpenAI signed a new deal with SpaceX, so its models stay in Grok Build.
8. So: labs finding cracks in math and crypto, and Washington starting to treat that as policy. That's the day.

## Version notes
- v1: voice = tts-1-hd "onyx", one TTS call per paragraph (a single long call truncated at 5.5s). Stills = gpt-image-2 (4 frames: cracked padlock, chalkboard, Senate chamber, dev desk). Cut with ffmpeg on a rented VM: slow Ken Burns zoom per segment, lower-third kicker + headline overlays drawn with Pillow, 0.3s fades, concat. See build.py.
- Sources: sources.md
