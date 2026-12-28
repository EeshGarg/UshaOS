# Hourly reports

One file per UTC hour, `reports/<YYYY-MM-DD>T<HH>Z.md`, written before :50.
It has four headings, in order:

- **Done**: verified work this hour, with commits.
- **Tests**: what ran, where, and the result. A test that didn't run is
  listed as not run.
- **Blockers**: what is stopped and why, and whose decision it is ("none" if
  nothing is).
- **Next**: what runs next.

A missed hour is disclosed in the next report, never backdated. Unmeasured
values are "unknown", never zero. No credentials, personal data or private
paths. MrManager doctrine 1.1.0 (org propagation) checks this layout.
