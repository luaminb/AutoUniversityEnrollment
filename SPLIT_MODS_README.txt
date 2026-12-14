SEPARATED UNIVERSITY MODS

This branch builds two independent script mods for The Sims 4: Discover University.

1) AutomaticUniversityEnrollment.ts4script
- Automatically enrolls eligible unplayed NPC young adults when the world starts.
- Also enrolls eligible Sims when they age from Teen to Young Adult.
- Uses the Sim's aspiration to choose a related major where a mapping exists.
- Preserves safeguards against existing enrollment, previous courses, and completed degrees.
- Does not change class attendance, notes, work, paid leave, or mailbox behavior.

2) AutomaticUniversityTakeNotes.ts4script
- For Sims who are already enrolled, automatically selects the game's native Take Notes tone when their university class starts.
- Works for active/player Sims and unplayed NPC students.
- Does not enroll Sims or change attendance, class schedules, work, paid leave, or mailbox behavior.

Install either file or both in Documents\Electronic Arts\The Sims 4\Mods.
Enable Script Mods and restart the game. Do not keep an older combined AUE script installed alongside these split versions, because its patches would overlap.

Build:
GitHub Actions -> Build Split University Mods.
The workflow runs boundary/syntax tests and creates two Python 3.7 TS4 script archives.
The CI checks do not replace in-game testing.
