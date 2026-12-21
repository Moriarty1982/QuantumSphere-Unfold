import QAM.QamFile
import QAM.ZF

/-! `qamcheck FILE.qam` — check a QAM record exported by `qam.sty` with the verified checker
`QAM.QamFile.step` and the hash-link check `QAM.QamFile.linkStep`.  Lines of the ZF layer
(`zf K := <...>`, `transport`, `read`, `refine`, `same`) are checked with `QAM.ZF.zstep`
against the record read so far.
Exit code 0: all lines accepted; 1: a line was rejected or unreadable. -/

open QAM.QamFile
open QAM.ZF (ZState zstep zreason parseZLine)

def main (args : List String) : IO UInt32 := do
  match args with
  | [path] =>
    let txt ← IO.FS.readFile path
    let mut st : State := {}
    let mut z : ZState := {}
    let mut hs : List (String × String) := []
    let mut n := 0
    let mut count := 0
    let mut zcount := 0
    for raw in splitChar '\n' txt.toList do
      n := n + 1
      match parseZLine raw with
      | some (.error e) =>
        IO.eprintln s!"{path}:{n}: cannot read line: {e}"
        return 1
      | some (.ok zl) =>
        match zstep st z zl with
        | none =>
          IO.eprintln s!"{path}:{n}: rejected: {toS (trimC raw)}"
          IO.eprintln s!"  reason: {zreason st z zl}"
          return 1
        | some z' =>
          z := z'
          zcount := zcount + 1
      | none =>
      match parseLine raw with
      | .error e =>
        IO.eprintln s!"{path}:{n}: cannot read line: {e}"
        return 1
      | .ok none => pure ()
      | .ok (some (line, m)) =>
        match step st line with
        | none =>
          IO.eprintln s!"{path}:{n}: rejected: {toS (trimC raw)}"
          IO.eprintln s!"  reason: {reason st line}"
          return 1
        | some st' =>
          match linkStep hs line m with
          | none =>
            IO.eprintln s!"{path}:{n}: hash chain broken: {toS (trimC raw)}"
            IO.eprintln "  reason: the sources are not the recorded hashes of the premises, or the hash occurs twice"
            return 1
          | some hs' =>
            st := st'
            hs := hs'
            count := count + 1
    let zmsg := if zcount = 0 then "" else s!", {zcount} ZF lines checked"
    IO.println s!"{path}: {count} lines checked, all rules hold, hash chain intact{zmsg}"
    return 0
  | _ =>
    IO.eprintln "usage: qamcheck FILE.qam"
    return 2
