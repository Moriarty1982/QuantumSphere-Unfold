import Lean.Elab.Command
import QSFormal.Kopienturm.Ergaenzung
open Lean Elab Command
run_cmd do
  let env ← getEnv
  let mut ax := #[]; let mut n := 0; let mut mods := #[]
  for (c, ci) in env.constants.map₁.toList do
    if let some i := env.getModuleIdxFor? c then
      let m := env.header.moduleNames[i.toNat]!
      if (`QSFormal).isPrefixOf m then
        n := n+1
        if ci matches .axiomInfo _ then ax := ax.push c
        if m == `QSFormal.Kopienturm.Ergaenzung && ci matches .thmInfo _ then
          if !c.isInternalDetail && !isPrivateName c then mods := mods.push c
  logInfo m!"Konstanten {n}, eigene Axiome {ax}, öffentliche Sätze in Ergaenzung {mods.size}: {mods}"
