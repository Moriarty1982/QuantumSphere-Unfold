# Practical notes for all agents
- The shell working directory may reset between commands: start every command with `cd /tmp/leanwork/ag_<name> && ...`.
- `export PATH="/opt/lean/lean-4.35.0-linux/bin:$PATH"` in every command that calls `lean`.
- Do not start subagents. Do not use git. Your final message is your report.
- Work incrementally and keep your file compiling: prove one statement, compile, continue. After each proven
  statement the file still compiles with the remaining placeholders.
- If one statement resists after about 30 focused compile attempts, leave its placeholder, go on with the others
  and come back at the end.
- Other agents work in parallel on the other files (in their own directories). The skeleton versions of their
  statements are available to you as theorems through your private `build/` copy.
- Hints files are sketches written by the author of the statements. They were checked by hand, not by Lean:
  if a hint does not fit the exact statement, trust the statement and find your own way.
