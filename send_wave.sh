# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
#!/bin/bash
set -u
cd /opt/data/evident || exit 1
: > wave1.log
for f in scott.eml story.eml; do
  himalaya message send -a evez -b smtp -- "$f" >> wave1.log 2>&1
  echo "$f EXIT:$?" >> wave1.log
done
cat wave1.log
