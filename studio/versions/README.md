# Project snapshots and recovery

Use Windows PowerShell and Python 3.13+ from the selected project root. One writer manages the snapshot. The project key depends on the absolute project path. If the folder moved, locate the original history before doing anything.

## Before any edit

Check the project rules, branch and existing local changes. Never use reset, clean or a forced checkout to restore an interface. Inspect the files for suitability before passing names to the helper.

```powershell
$v = "{{STUDIO}}/versions/snapshot.py"
python -B $v status
python -B $v before -- src/App.tsx src/new.css DESIGN.md
```

Include each actual relative path once. Include future files and both sides of a rename. Before any additional edit, use `python -B $v add -- src/Header.tsx`. Check that the current bytes still match your input before each change. Stop on nonzero exit or unexpected changes.

The helper stores the exact starting bytes, including preexisting edits. Approved inputs are non-sensitive UTF-8 sources and supported assets up to 32 MiB per file. Exclude secrets, user data, logs, chat content, databases, credentials, privileged configuration, links, hidden paths and reproducible build outputs. Filters cannot establish confidentiality. Use separate verified isolation for unsupported inputs. Preserve permissions, metadata and the Git index.

## Finish a change

After the build and tests, compare the actual diff to your own changes. Hashes alone cannot identify an author. If someone else edited the same file, reconcile the changes before closing the snapshot. Run `python -B $v after` only for a verified diff. An empty change closes without creating a new restore point.

## Restore only on request

1. Stop your own writers. Run `python -B $v status` and `python -B $v restore`. Review the project, snapshot ID, affected files and exit status. The second command previews the rollback.
2. On a conflict, keep all files intact. Explain which file changed and propose a separate merge. Never override the conflict or edit the index manually.
3. For a clear restore request with a clean preview, run `python -B $v restore --apply` and then `python -B $v status`. One snapshot is restored. Files created by Studio leave the project and remain in the archive. Empty directories may remain. Rebuild generated artifacts and repeat the affected workflow.

A multi-file restore is resumable. It checks the entire set before starting and each file again during replacement. After an interruption inspect status, actual files and any .studio-*.bak or .tmp artifacts. For phase restoring, resolve conflicts and repeat the preview and apply commands. Already restored files are skipped. For phase open, verify authorship before closing with after.

To recover a copy of an archived post-edit file outside the project, use the recorded snapshot ID.

```powershell
$id = (python -B $v status | ConvertFrom-Json).lastRestored
python -B $v --id $id recover -- src/new.css
```

Local history in `{{STUDIO}}/versions/vault` uses per-project SHA-256 deduplication and zlib compression. It is unencrypted. Keep it out of prompts, commits and published files. Run `python -B "{{STUDIO}}/versions/tests.py"` to test recovery with isolated fixtures.
