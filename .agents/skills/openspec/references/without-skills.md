# Doing a step without its skill

Use this when the skill for a step is not installed. Each section is the CLI path for one skill. Run the commands from the project root and read their `--json` output. The user can install the skill instead with `openspec config profile`, then `openspec update`.

## openspec-explore

Exploring is a conversation, not a command. Read `openspec list --json`, the specs that matter, and the code, then think the problem through with the user. Write no code and no change files until they decide what to build.

## openspec-propose, openspec-new-change, openspec-continue-change, openspec-ff-change

1. Start the change: `openspec new change "<name>"`, using a short kebab-case name.
2. Run `openspec status --change "<name>" --json` to see which artifacts are ready.
3. For each artifact you write, run `openspec instructions <artifact-id> --change "<name>" --json` and follow its `instruction` and `template`. Write the file at its `outputPath`.
4. Repeat steps 2 and 3. Stop after one artifact for a step-by-step change; keep going until planning is complete when the user wants the whole plan.

## openspec-update-change

Read the change's files, revise the ones the user asked about, then run `openspec validate "<name>"` and fix what it reports. Change planning files only, never code.

## openspec-apply-change

Run `openspec instructions apply --change "<name>" --json`, read the files it lists under `contextFiles`, then do the unchecked tasks in order. Tick each task in `tasks.md` (`- [ ]` to `- [x]`) as soon as it is done.

## openspec-verify-change

Read the change's tasks and specs, then check the code against each: every task done, every requirement and scenario implemented. Report what is missing. Change no files.

## openspec-sync-specs

Only prepare main-spec updates after the change's artifacts and tasks are complete and the implemented change has exact-head verification, independent full-diff review, and a protected pull-request merge recorded under the repository delivery policy.
If that evidence is missing, incomplete, or names another head, stop and leave the change active.
Merge every applicable file under `openspec/changes/<name>/specs/` into the matching `openspec/specs/<capability>/spec.md`, then run `openspec validate --specs --strict`.
Treat those main-spec edits as a follow-up proposed revision until they pass their own exact-head verification, independent review, and protected merge.

## openspec-archive-change, openspec-bulk-archive-change

Read `AGENTS.md` and `.opencode/instructions/change-delivery.md` first.
Require all artifacts and tasks to be complete and require concrete evidence that the implemented change completed exact-head verification, independent full-diff review, protected pull-request merge, and applicable acceptance requirements.
Do not allow user confirmation to override incomplete work or missing evidence.
Synchronize every applicable delta into the main specs before archiving, verify that no delta remains to apply, and stop if any delta cannot be synchronized.
Before deleting a retired capability's main specification, record its full capability path, archive path, decision, accepted implementation commit, and reason in `openspec/retired-capabilities.json`.
Require the archived change to declare `retire_capabilities: true`, its capability delta to remove requirements, and its decision to contain a `Retires capability` bullet naming the full capability path.
Then run `openspec archive "<name>" --yes --skip-specs --json` for one change at a time, require JSON confirming the expected archive target, and run `openspec validate --all --strict`.
Treat the resulting spec and archive edits as a follow-up proposed revision that still requires its own exact-head verification, independent review, and protected merge before it is accepted on `master`.

## openspec-onboard

Walk the user through one small change in their own project: explore it, propose it, apply it, archive it, using the sections above.
