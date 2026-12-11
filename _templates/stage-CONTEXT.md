# {NN_name} - {the job in a few words}

One job: {the single thing this stage does}.

## Inputs
- Working (this run): `{previous-stage-path}/output/{file}.md`
- Reference (every run): `_shared/{rules-file}.md#{Heading}`
- Human: {a value the person supplies, if any}

Do NOT load: {what an eager agent would wrongly pull in}.

## Process
1. Stop unless `{previous-stage-path}/output/check.md` starts with `pass`.
2. {Transform, following the reference. A step that is code names its
   command, run from the workspace root: `python3 _tools/{script}.py {args}`.}
3. {Hard limits worth restating: length, count, format.}

## Outputs
- `{artifact}.md`: {what it contains}.

## Check
{One concrete act by a person, a script, or a listed self-check. Its result
goes to `output/check.md`, first line `pass` or `fail: <why>`.}
