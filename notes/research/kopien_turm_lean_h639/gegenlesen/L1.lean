import QSFormal.Kopienturm.Ergaenzung
namespace QSFormal.Kopienturm
#print axioms kern_add_links
#print axioms kern_add_rechts
#print axioms kern_smul_links
#print axioms kern_smul_rechts
#print axioms kreuz_im
#print axioms el_add
#print axioms el_smul
#print axioms einb_add
#print axioms einb_smul
#print axioms kopien_nach_r
#print axioms iso_iff_gleiches_r
#print axioms teil3
#print axioms eintrag_kopie
#print axioms kopien_bijektion
#print axioms okt_teil
#print axioms stern_z3
#print axioms hauptsatz_voll
set_option pp.explicit false
#check @kopien_nach_r
#check @kreuz_im
-- Fin 3 und binom
#eval (List.finRange 3).map fun a => (List.finRange 3).map fun b => ((-(a+b) : Fin 3).val, (6 - a.val - b.val) % 3)
#eval (List.range 5).map fun R => (List.range 8).map fun r => binom R r
end QSFormal.Kopienturm
