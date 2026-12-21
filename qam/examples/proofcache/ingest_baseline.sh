#!/bin/bash
# Den Stand eines normalen, angehaltenen bootstrap.sh-Laufs in den QAM-Speicher uebernehmen (wie ein kalter QAM-Lauf).
#
#   qam/examples/proofcache/ingest_baseline.sh RATTLE_DIR STORE_DIR
#
# Legt ab: das antt-Programm unter stage0-K0, antts Cache-Ordner, und jeden fertigen Schritt von stage0.sh im Memo-Index.
set -euo pipefail
rattle=$(realpath "$1") store=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")") repo=$(realpath "$here/../../..")
cd "$rattle"
source bootstrap/steps.sh
source "$here/qam_keys.sh"
export QAM_STORE=$store PYTHONPATH=$repo${PYTHONPATH:+:$PYTHONPATH}
qzfs() { python3 -m qam.examples.proofcache.qam_snapshot "$@"; }
k0=$(qam_k0) salt=$(qam_salt)
echo "K0 $k0  Salz $salt"
qzfs save "stage0-$k0" build/cargo/release --only antt
qzfs save antt-cache build/stage1/antt-cache
qzfs ingest-stage1 "$PWD/build/stage1/bootstrap.work" "$salt"
