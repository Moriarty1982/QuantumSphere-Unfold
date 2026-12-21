#!/bin/bash
# Rattles bootstrap.sh mit dem QAM-ZFS-Speicher (qzfs) als inhaltsadressiertem Cache.
#
#   qam/examples/proofcache/qam_bootstrap.sh RATTLE_DIR STORE_DIR
#
# Gleicher Ablauf wie RATTLE_DIR/bootstrap.sh (Stufen 0 bis 5, gleiche Schritte aus bootstrap/steps.sh),
# drei Zusaetze, keine Aenderung im Rattle-Repository:
#   Stufe 0  das antt-Programm wird unter einem Schluessel K0 (Quellen von antt, Toolchain, RUSTFLAGS) abgelegt;
#            bei Treffer werden genau dieselben Bytes zurueckgelegt (gleiche Build-ID, also bleibt auch
#            antts eigener Beweis-Cache gueltig).
#   Stufe 1  jeder antt-Prozess von stage0.sh laeuft ueber memo.py (Schluessel: Inhalt des Moduls und seiner
#            Importe, Build-ID, Bibliotheks-Hash). antts Cache-Ordner wird nicht weggeworfen, sondern
#            aus dem letzten Schnappschuss zurueckgeholt (antt prueft selbst, ob ein Artefakt noch gilt).
#   Stufe 2-5 jeder Compiler-Schritt laeuft ueber memo.py als RUN_UNDER.
# Nach jedem Lauf (auch angehalten) legt qam_snapshot.py den Stand als Schnappschuss mit Merkle-Wurzel ab.

set -euo pipefail
rattle=$(realpath "$1") store=$(realpath -m "$2")
here=$(dirname "$(realpath "$0")") repo=$(realpath "$here/../../..")
cd "$rattle"
source bootstrap/steps.sh

rm -rf build/stage{1..5}
rm -f build/rattle
mkdir -p build/stage{1..5} "$store"
export ANTT_CACHE_DIR=$PWD/build/stage1/antt-cache
export QAM_STORE=$store QAM_MEMO_LOG=$store/memo-$(date +%s).jsonl PYTHONPATH=$repo${PYTHONPATH:+:$PYTHONPATH}
qzfs() { python3 -m qam.examples.proofcache.qam_snapshot "$@"; }

echo "Stage 0"
k0=$( { git -C .. ls-files -s antt rattle/bootstrap/image/for-antt rattle/bazel/rust.bzl
        (cd ../antt && rustc --version); echo "$RUSTFLAGS"; git -C .. status --porcelain antt; } | sha256sum | cut -c1-32)
if qzfs restore-latest "stage0-$k0" build/cargo/release; then
  echo "  antt aus dem Speicher (stage0-$k0)"
else
  build_antt
  qzfs save "stage0-$k0" build/cargo/release --only antt
fi
generate_sources
bootstrap/mounts/generate.sh

# Salz fuer Stufe 1: Build-ID von antt und alle Bibliotheken, die stage0.sh einbindet (das ganze Repository ohne build/,
# grob, aber vollstaendig) samt der erzeugten Mounts.
build_id=$(readelf -n build/cargo/release/antt | sed -n 's/.*Build ID: //p')
lib_hash=$( { git -C .. ls-files -s; git -C .. status --porcelain; find build/mounts build/compiler -type f -print0 | sort -z | xargs -0 sha256sum; } | sha256sum | cut -c1-32)
export QAM_SALT="$build_id:$lib_hash"
echo "  Salz $QAM_SALT"

echo "Stage 1"
qzfs restore-latest antt-cache "$ANTT_CACHE_DIR" || true
printf '#!/bin/sh\nexec python3 -m qam.examples.proofcache.memo antt "$@"\n' > build/qam-antt
printf '#!/bin/sh\nexec python3 -m qam.examples.proofcache.memo step "$@"\n' > build/qam-step
chmod +x build/qam-antt build/qam-step
export QAM_REAL_ANTT=$PWD/build/cargo/release/antt ANTT=$PWD/build/qam-antt
compile_with_antt build/stage1/bootstrap
qzfs save antt-cache "$ANTT_CACHE_DIR" || true

export RUN_UNDER=$PWD/build/qam-step
echo "Stage 2"
compile_with_prover build/stage1/bootstrap build/stage2
build_image
link build/stage1/bootstrap build/stage2 rattle --image $image

echo "Stage 3"
optimize build/stage2/rattle build/stage3
link build/stage2/rattle build/stage3 rattle --image $image

for stage in 4 5; do
  echo "Stage $stage"
  optimize build/stage$((stage - 1))/rattle build/stage$stage -O3 --profile compiler/cli/rattle/profile.txt
  link build/stage$((stage - 1))/rattle build/stage$stage rattle --image $image
done

diff --recursive --brief build/stage4 build/stage5
install build/stage5/rattle build/rattle
echo "Stages 4 and 5 are equal. The compiler is build/rattle, and no theorem covers it."
sha256sum build/rattle
