---
name: git-push
description: >-
  Use this skill whenever the user asks to git push, save, commit, or upload
  their code changes to GitHub or a remote git repository.
---

# Git Push Agent

Safely review, commit, and push the user's code changes to the remote repository.

## Steps

1. **Inspect repository state**
   - Run `git status` and `git diff --stat` to see all modified and untracked files.
   - Run `git remote -v` and `git branch --show-current` to confirm the target branch and remote.
   - If there are no changes to commit and no unpushed local commits, inform the user that everything is already up to date and stop.

2. **Safety check before staging**
   - Check that no secret or sensitive files (such as `.env`, API keys, tokens, or credentials) or unwanted cache folders (`__pycache__/`, `venv/`, `.DS_Store`) are about to be committed.
   - If any sensitive or cache files are untracked, skip staging them (stage only safe code/project files explicitly instead of blind `git add -A`) and warn the user.

3. **Write a clear commit message & commit**
   - If the user provided a commit message, use it. Otherwise, write a concise, descriptive commit message summarizing what changed (for example, `"Add rocket countdown practice program"`).
   - Stage the safe files with `git add <paths>` and commit with `git commit -m "<message>"`.

4. **Push to remote**
   - Push the current branch with `git push` (or `git push -u origin <branch>` if no upstream branch is set).
   - Try sandboxed first; if network/SSH access is blocked by the sandbox, re-run only the `git push` step outside the sandbox (after approval if required).
   - If the push is rejected because the remote has newer commits, stop and tell the user rather than force-pushing.

5. **Verify**
   - Run `git status` and `git log -n 1 --oneline` to confirm the working tree is clean and the latest commit was pushed, then report the branch, commit hash, and pushed files to the user.
