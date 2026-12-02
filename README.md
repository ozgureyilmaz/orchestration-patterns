# orchestration-patterns

seven ways to run coding agents together, packaged as one skill. i put this together after watching [yk sugi's walkthrough](https://www.youtube.com/watch?v=IA6tr2Vq-3s).

## use it

open this repo in codex and the skill is available. to add it to another project, run this from that project's root.

```sh
src=$(mktemp -d)
git clone --depth 1 https://github.com/ozgureyilmaz/orchestration-patterns.git "$src"
mkdir -p .agents/skills
cp -R "$src/.agents/skills/orchestration-patterns" .agents/skills/
```

then try this in codex.

> $orchestration-patterns review my current diff against the original request. use one fresh verifier and show me which checks passed.

in another agent harness, load the [skill](.agents/skills/orchestration-patterns/SKILL.md) and follow its linked recipe. the host provides the workers. the skill needs no api keys or packages of its own.

## pick a pattern

| when | use |
| --- | --- |
| someone needs to check the change from a fresh context | [builder and verifier](.agents/skills/orchestration-patterns/references/builder-verifier.md) |
| the work splits into independently testable parts | [parallel lanes](.agents/skills/orchestration-patterns/references/parallel-lanes.md) |
| a test or benchmark can rank competing solutions | [best of n](.agents/skills/orchestration-patterns/references/best-of-n.md) |
| a design choice depends on trade-offs | [council of models](.agents/skills/orchestration-patterns/references/council.md) |
| one change needs several review perspectives | [specialist reviewers](.agents/skills/orchestration-patterns/references/specialists.md) |
| a handoff needs the user's exact wording | [pass instructions verbatim](.agents/skills/orchestration-patterns/references/verbatim.md) |
| design, build and review need to repeat together | [super team loop](.agents/skills/orchestration-patterns/references/super-team.md) |

## try it without a model

```sh
python3 examples/intervals/eval.py examples/intervals/candidates/*.json
```

three schedules go in. one is rejected for overlapping jobs and the best valid schedule scores 15. the [example](examples/intervals/README.md) includes the prompt for trying it with real workers.

## notes

- [video walkthrough and chapter links](docs/video.md)
- [what the papers actually tested](docs/research.md)
- [mit license](LICENSE)
