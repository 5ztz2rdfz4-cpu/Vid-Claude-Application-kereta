# AMA02 videos (31 Dec 2026)
- `2026-12-31_1900-saga-pun-takde/` Salam. Needs `_kit/`. Build: `ama02/build.sh <dir> --audio`
- `bambil-tiktok/videos/2027-01-02-ama02-berapa-harga/` Bam Bil. Needs `bambil-tiktok/kit/`. Build: `BB_CTA=2.8 python3 kit/bb.py <dir> --audio && python3 ../ama02/footage.py <dir>`
- Then `npx hyperframes@0.9.103 render` and `ama02/final.sh in.mp4 out.mp4`.
- `_kit/` lives on branch `claude/epic-maxwell-23jboz`, the Bam Bil kit on `claude/admiring-bohr-un3xiv` (`bambil-tiktok/kit/`). `kit-additions/` holds what was added for these two videos: the camouflaged AMA02 cutouts, and a patch for the Bam Bil kit (BB_CTA, 2027-01-02 cover).
- `footage/` was cut from our own 27 Dec videos (source: Proton teasers, credit @protoncarsofficial on screen).
