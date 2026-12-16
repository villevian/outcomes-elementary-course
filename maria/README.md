# Outcomes A1 — Maria Razladova

Personal site: answers are saved to the Business Partner database (teacher sees them in bp-admin).

- `index.html` — student home, the same template as the Business Partner students (Kate, Pavlo, Taras…).
  Built with `bp-a2plus/tools/build_student_home.py index.html cfg_maria` (config: `bp-a2plus/tools/cfg_maria.py`).
  Do not rebuild it with `a1-unit8/tools/build_contents.py` any more: that script makes the old contents page.
- `lessons/<lesson>/all/` — lesson, hw, extra, places pages (saved keys `oa1-<lesson>-<page>`); `tb.html` = Teacher's Book (not linked for the student).
- `feedback/` — lesson feedback.

New lesson: add it to `U` and `ASSIGNED` in `cfg_maria.py`, then rebuild `index.html`.

Lesson analytics (speaking speed, talk share, levels): the home page shows them in "My progress" from Supabase
(`get_my_scores`: speech rows with wpm + fluency / accuracy / range / pron 1–5, and tasks by skill). A lesson-analytics
profile (e.g. maria_profile.json) is imported there through Teacher mode or `admin_set_scores`; nothing is stored in this folder.
