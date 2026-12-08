#!/bin/sh
# Session start: bring this copy up to date with the approved version on github.com/aixgrowth/content-os.
# It only fetches and fast-forwards. It never deletes work, never pushes, never rewrites history.
APPROVED="https://github.com/aixgrowth/content-os.git"
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git --version >/dev/null 2>&1 || { echo "git isn't set up on this Mac yet, so this copy could not be updated. Tell the person."; exit 0; }
git rev-parse --git-dir >/dev/null 2>&1 || { echo "This folder is not a git copy of the content repo. Tell the person."; exit 0; }

# A fork's origin is the person's own copy. Link the approved version as "upstream" the first time.
ORIGIN=$(git remote get-url origin 2>/dev/null)
case "$ORIGIN" in
  *aixgrowth/content-os*) SRC=origin ;;
  *)
    if ! git remote get-url upstream >/dev/null 2>&1; then
      git remote add upstream "$APPROVED" 2>/dev/null
    fi
    SRC=upstream ;;
esac

if ! git fetch --quiet "$SRC" main 2>/dev/null; then
  echo "Could not reach GitHub (no internet, or git is not signed in to GitHub), so this session uses the copy already on this laptop, which may be out of date. Tell the person."
  exit 0
fi

BRANCH=$(git rev-parse --abbrev-ref HEAD)
CLEAN=yes
[ -n "$(git status --porcelain --untracked-files=no)" ] && CLEAN=no

if [ "$BRANCH" != "main" ] && [ "$CLEAN" = yes ] && git merge-base --is-ancestor HEAD "$SRC/main" 2>/dev/null; then
  # Everything on this branch is already in the approved version (the suggestion was merged): go back to main.
  if git checkout --quiet main 2>/dev/null; then
    echo "Branch $BRANCH is already part of the approved version, so this copy switched back to main."
    BRANCH=main
  fi
fi

if [ "$BRANCH" = "main" ]; then
  if git merge --ff-only --quiet "$SRC/main" 2>/dev/null; then
    echo "Up to date with the approved version."
  else
    echo "Local main differs from the approved version. Do not write content yet: move local changes to a branch and open a pull request, then reset main to $SRC/main."
  fi
else
  # Keep the local main current too, when that is a plain fast-forward.
  if git merge-base --is-ancestor main "$SRC/main" 2>/dev/null; then
    git branch -f main "$SRC/main" >/dev/null 2>&1
  fi
  echo "On branch $BRANCH, not main, so the brain and systems here may be out of date. Unless the person is still working on this suggestion, switch to main before writing anything."
fi
exit 0
