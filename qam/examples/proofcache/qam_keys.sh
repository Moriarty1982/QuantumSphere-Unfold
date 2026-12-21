# Schluessel des QAM-Bootstraps; wird von qam_bootstrap.sh und ingest_baseline.sh im Ordner rattle/ geladen
# (nach bootstrap/steps.sh, damit RUSTFLAGS gesetzt ist).

# K0: was das antt-Programm bestimmt.
qam_k0() {
  { git -C .. ls-files -s antt rattle/bootstrap/image/for-antt rattle/bazel/rust.bzl
    (cd ../antt && rustc --version); echo "$RUSTFLAGS"; git -C .. status --porcelain antt; } | sha256sum | cut -c1-32
}

# Salz fuer Stufe 1: nur die Build-ID von antt. Die Bibliotheken gehen je Schritt einzeln in den Schluessel ein
# (memo.py, Schluessel je Bibliothek), die Rattle-Kisten stecken im Text der Schritte.
qam_salt() {
  readelf -n build/cargo/release/antt | sed -n 's/.*Build ID: //p'
}

# Salz fuer die Compiler-Schritte der Stufen 2 bis 5 (noch nicht fein gemessen): Build-ID und das ganze Repository
# ohne build/ samt der erzeugten Mounts und Quellen, grob, aber vollstaendig.
qam_step_salt() {
  local build_id lib_hash
  build_id=$(readelf -n build/cargo/release/antt | sed -n 's/.*Build ID: //p')
  lib_hash=$( { git -C .. ls-files -s; git -C .. status --porcelain;
                find build/mounts build/compiler -type f -print0 | sort -z | xargs -0 sha256sum; } | sha256sum | cut -c1-32)
  echo "$build_id:$lib_hash"
}
