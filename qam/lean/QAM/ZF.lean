import QAM.QamFile

/-!
# QAM over ZF: coded objects, primitive predicates, transport, closure classes

The Companion (`sources/research/parts/v470/07_qam_infrastructure.tex`, "QAM-over-ZF") codes
QAM objects as tagged tuples and reads the primitive predicates off the tag:

| tag | form                  | predicate   |
|-----|-----------------------|-------------|
| 0   | `<0,a>`               | `QState`    |
| 1   | `<1,ℓ,D>`             | `QLayer`    |
| 2   | `<2,ℓ₁,ℓ₂,G>`         | `QOp`       |
| 3   | `<3,ℓ,W,R>`           | `QReadout`  |
| 4   | `<4,b,B>`             | `QBranch`   |
| 5   | `<5,r,s,T>`           | `QShell`    |
| 6   | `<6,u>`               | `QWitness`  |
| 7   | `<7,p,q>`             | `QTensor`   |

On top of them it places the relations `QAdmTransport(o,s,t)`, `QClEq(s,t)`, `QRead(r,s,w)`,
`QBranchRef(b,s,t)`, `QShellRef(σ,s,t)` with the axioms "`QClEq` is an equivalence relation" and
"admissible transport implies `QClEq`".

This module gives

* `Code` — finite hereditarily coded objects (numbers, atoms, finite sets, tuples), the part
  of ZF the coding needs; `Obj.code` writes an object as its tagged tuple, and `Obj.decode`
  reads it back (`decode_code`), so the coding is injective (`code_injective`);
* the eight primitive predicates on codes, each exactly the tag test (`pred_code`), and
  pairwise exclusive (`tag_*`);
* a checker `zstep` for `.qam` lines of the forms
  `zf K := <...>`, `transport o s t`, `read r s w`, `refine b s t`, `same s t`.
  Objects are tied to the record checked by `QAM.QamFile.step`: a coded state is a declared
  claim, a layer holds only claims of its frame, an operator code is a declared map between
  the frames of its layers, and a transport `o` from `s` to `t` needs a record line
  `t := convert(o, s)`.  `QClEq` is the closure class the checker builds from transports and
  refinements (`Linked`), so it is an equivalence relation and contains every admissible
  transport by construction — the two Companion axioms hold as theorems
  (`transport_sound`, `refine_sound`, `same_sound`).

The tensor placeholder `QTensorAdm` and closure-compatible readouts (the factor map `J`)
are not checked here.  Generic: no reference to any physics.  Lean core only.
-/

namespace QAM.ZF

open QAM.QamFile (State)

/-! ## Codes -/

/-- Hereditarily finite codes: numbers, atoms (names), finite sets (as lists) and tuples. -/
inductive Code where
  | num (n : Nat)
  | atom (s : String)
  | set (xs : List Code)
  | tup (xs : List Code)

/-- A coded ordered pair of names. -/
def pairCode (p : String × String) : Code := .tup [.atom p.1, .atom p.2]

/-- The objects of the QAM-over-ZF layer; names refer to other objects or record keys. -/
inductive Obj where
  | state (a : String)
  | layer (l : String) (D : List String)
  | op (l₁ l₂ : String) (G : List (String × String))
  | readout (l : String) (W : List String) (R : List (String × String))
  | branch (b : String) (B : List (String × String))
  | shell (r s : String) (T : List (String × String))
  | witness (u : String)
  | tensor (p q : String)

/-- The tag of an object, as in the Companion. -/
def Obj.kind : Obj → Nat
  | .state .. => 0 | .layer .. => 1 | .op .. => 2 | .readout .. => 3
  | .branch .. => 4 | .shell .. => 5 | .witness .. => 6 | .tensor .. => 7

/-- An object as its tagged tuple. -/
def Obj.code : Obj → Code
  | .state a => .tup [.num 0, .atom a]
  | .layer l D => .tup [.num 1, .atom l, .set (D.map .atom)]
  | .op l₁ l₂ G => .tup [.num 2, .atom l₁, .atom l₂, .set (G.map pairCode)]
  | .readout l W R => .tup [.num 3, .atom l, .set (W.map .atom), .set (R.map pairCode)]
  | .branch b B => .tup [.num 4, .atom b, .set (B.map pairCode)]
  | .shell r s T => .tup [.num 5, .atom r, .atom s, .set (T.map pairCode)]
  | .witness u => .tup [.num 6, .atom u]
  | .tensor p q => .tup [.num 7, .atom p, .atom q]

/-! ### Reading a code back -/

def decAtom : Code → Option String
  | .atom s => some s
  | _ => none

def decPair : Code → Option (String × String)
  | .tup [.atom a, .atom b] => some (a, b)
  | _ => none

def decList {α : Type} (f : Code → Option α) : List Code → Option (List α)
  | [] => some []
  | c :: cs =>
    match f c, decList f cs with
    | some a, some as => some (a :: as)
    | _, _ => none

theorem decList_map {α : Type} (f : Code → Option α) (g : α → Code) (h : ∀ a, f (g a) = some a) :
    ∀ l : List α, decList f (l.map g) = some l
  | [] => rfl
  | a :: as => by simp [decList, h a, decList_map f g h as]

def decSet {α : Type} (f : Code → Option α) : Code → Option (List α)
  | .set xs => decList f xs
  | _ => none

/-- Read an object back from its code. -/
def Obj.decode : Code → Option Obj
  | .tup [.num 0, .atom a] => some (.state a)
  | .tup [.num 1, .atom l, d] => (decSet decAtom d).map (.layer l)
  | .tup [.num 2, .atom l₁, .atom l₂, g] => (decSet decPair g).map (.op l₁ l₂)
  | .tup [.num 3, .atom l, w, r] =>
      match decSet decAtom w, decSet decPair r with
      | some W, some R => some (.readout l W R)
      | _, _ => none
  | .tup [.num 4, .atom b, g] => (decSet decPair g).map (.branch b)
  | .tup [.num 5, .atom r, .atom s, g] => (decSet decPair g).map (.shell r s)
  | .tup [.num 6, .atom u] => some (.witness u)
  | .tup [.num 7, .atom p, .atom q] => some (.tensor p q)
  | _ => none

theorem decList_atom (l : List String) : decList decAtom (l.map .atom) = some l :=
  decList_map decAtom Code.atom (fun _ => rfl) l

theorem decList_pair (l : List (String × String)) : decList decPair (l.map pairCode) = some l :=
  decList_map decPair pairCode (fun _ => rfl) l

/-- Decoding inverts coding. -/
theorem decode_code (o : Obj) : Obj.decode o.code = some o := by
  cases o <;> simp [Obj.code, Obj.decode, decSet, decList_atom, decList_pair]

/-- Different objects have different codes. -/
theorem code_injective {o o' : Obj} (h : o.code = o'.code) : o = o' := by
  have h1 := decode_code o
  rw [h, decode_code o'] at h1
  exact Option.some.inj h1.symm

/-! ## The primitive predicates (Companion, "QAM-over-ZF predicate layer") -/

def QState (x : Code) : Prop := ∃ a, x = .tup [.num 0, .atom a]
def QLayer (x : Code) : Prop := ∃ l D, x = .tup [.num 1, .atom l, .set D]
def QOp (x : Code) : Prop := ∃ l₁ l₂ G, x = .tup [.num 2, .atom l₁, .atom l₂, .set G]
def QReadout (x : Code) : Prop := ∃ l W R, x = .tup [.num 3, .atom l, .set W, .set R]
def QBranch (x : Code) : Prop := ∃ b B, x = .tup [.num 4, .atom b, .set B]
def QShell (x : Code) : Prop := ∃ r s T, x = .tup [.num 5, .atom r, .atom s, .set T]
def QWitness (x : Code) : Prop := ∃ u, x = .tup [.num 6, .atom u]
def QTensor (x : Code) : Prop := ∃ p q, x = .tup [.num 7, .atom p, .atom q]

/-- The tag of a code: the leading number of a tuple. -/
def Code.tag : Code → Option Nat
  | .tup (.num k :: _) => some k
  | _ => none

theorem tag_state {x : Code} : QState x → x.tag = some 0 := by
  rintro ⟨_, rfl⟩; rfl
theorem tag_layer {x : Code} : QLayer x → x.tag = some 1 := by
  rintro ⟨_, _, rfl⟩; rfl
theorem tag_op {x : Code} : QOp x → x.tag = some 2 := by
  rintro ⟨_, _, _, rfl⟩; rfl
theorem tag_readout {x : Code} : QReadout x → x.tag = some 3 := by
  rintro ⟨_, _, _, rfl⟩; rfl
theorem tag_branch {x : Code} : QBranch x → x.tag = some 4 := by
  rintro ⟨_, _, rfl⟩; rfl
theorem tag_shell {x : Code} : QShell x → x.tag = some 5 := by
  rintro ⟨_, _, _, rfl⟩; rfl
theorem tag_witness {x : Code} : QWitness x → x.tag = some 6 := by
  rintro ⟨_, rfl⟩; rfl
theorem tag_tensor {x : Code} : QTensor x → x.tag = some 7 := by
  rintro ⟨_, _, rfl⟩; rfl

/-- The tag of an object's code is its kind. -/
theorem tag_code (o : Obj) : o.code.tag = some o.kind := by
  cases o <;> rfl

/-- Each primitive predicate holds of an object's code exactly when the object has that kind;
in particular every code of an object satisfies exactly one of the eight predicates. -/
theorem pred_code (o : Obj) :
    (QState o.code ↔ o.kind = 0) ∧ (QLayer o.code ↔ o.kind = 1) ∧
    (QOp o.code ↔ o.kind = 2) ∧ (QReadout o.code ↔ o.kind = 3) ∧
    (QBranch o.code ↔ o.kind = 4) ∧ (QShell o.code ↔ o.kind = 5) ∧
    (QWitness o.code ↔ o.kind = 6) ∧ (QTensor o.code ↔ o.kind = 7) := by
  cases o <;>
    simp [Obj.code, Obj.kind, QState, QLayer, QOp, QReadout, QBranch, QShell, QWitness, QTensor]

/-! ## Closure classes -/

/-- The closure class generated by a list of admissible links: the smallest equivalence
relation containing them. -/
inductive Linked (E : List (String × String)) : String → String → Prop where
  | refl (x : String) : Linked E x x
  | edge {x y : String} : (x, y) ∈ E → Linked E x y
  | symm {x y : String} : Linked E x y → Linked E y x
  | trans {x y z : String} : Linked E x y → Linked E y z → Linked E x z

theorem Linked.mono {E E' : List (String × String)} (hE : ∀ e ∈ E, e ∈ E') :
    ∀ {x y : String}, Linked E x y → Linked E' x y
  | _, _, .refl x => .refl x
  | _, _, .edge h => .edge (hE _ h)
  | _, _, .symm h => .symm (h.mono hE)
  | _, _, .trans h₁ h₂ => .trans (h₁.mono hE) (h₂.mono hE)

/-- `Linked` is an equivalence relation (the Companion's closure-class schema). -/
theorem linked_equivalence (E : List (String × String)) : Equivalence (Linked E) :=
  ⟨Linked.refl, Linked.symm, Linked.trans⟩

/-! ## The checker -/

/-- What the ZF layer knows: objects (newest first), a class label per coded state, the next
fresh label, and the admissible links found so far. -/
structure ZState where
  objs  : List (String × Obj) := []
  label : String → Option Nat := fun _ => none
  next  : Nat := 0
  edges : List (String × String) := []

def ZState.get (z : ZState) (k : String) : Option Obj :=
  (z.objs.find? (fun e => decide (e.1 = k))).map (·.2)

def ZState.isState (z : ZState) (k : String) : Bool :=
  match z.get k with
  | some (.state _) => true
  | _ => false

/-- One ZF line of a `.qam` file. -/
inductive ZLine where
  | obj (k : String) (o : Obj)
  | transport (o s t : String)
  | read (r s w : String)
  | refine (b s t : String)
  | same (s t : String)

/-- No first component carries two different second components. -/
def functional (G : List (String × String)) : Bool :=
  G.all (fun p => G.all (fun q => !decide (p.1 = q.1) || decide (p.2 = q.2)))

theorem functional_sound {G : List (String × String)} (h : functional G = true) :
    ∀ p ∈ G, ∀ q ∈ G, p.1 = q.1 → p.2 = q.2 := by
  intro p hp q hq he
  simp only [functional, List.all_eq_true] at h
  have := h p hp q hq
  simp [he] at this
  exact this

/-- The record frame of a claim. -/
def recFrame (st : State) (x : String) : Option String := (st.find x).map (·.frame)

def layerOk (st : State) (z : ZState) (l : String) (D : List String) : Bool :=
  D.all (fun x => z.isState x && decide (recFrame st x = some l))

def pairsStates (z : ZState) (G : List (String × String)) : Bool :=
  G.all (fun p => z.isState p.1 && z.isState p.2)

/-- Is the new object well formed relative to the record and the objects before it? -/
def objOk (st : State) (z : ZState) (k : String) : Obj → Bool
  | .state a => decide (k = a) && (st.find a).isSome
  | .layer l D => layerOk st z l D
  | .op l₁ l₂ G =>
      match z.get l₁, z.get l₂ with
      | some (.layer f₁ D₁), some (.layer f₂ D₂) =>
          decide (st.findMap k = some (f₁, f₂)) && functional G &&
          G.all (fun p => decide (p.1 ∈ D₁) && decide (p.2 ∈ D₂))
      | _, _ => false
  | .readout l W R =>
      match z.get l with
      | some (.layer _ D) =>
          functional R && R.all (fun p => decide (p.1 ∈ D) && decide (p.2 ∈ W))
      | _ => false
  | .branch _ B => pairsStates z B
  | .shell _ _ T => pairsStates z T
  | .witness u => (st.find u).isSome
  | .tensor p q => (z.get p).isSome && (z.get q).isSome

/-- Add an object; a coded state gets a fresh closure class of its own. -/
def ZState.addObj (z : ZState) (k : String) (o : Obj) : ZState :=
  match o with
  | .state _ =>
      { z with objs := (k, o) :: z.objs,
               label := fun x => if x = k then some z.next else z.label x,
               next := z.next + 1 }
  | _ => { z with objs := (k, o) :: z.objs }

/-- Join the classes of `s` and `t` (labels `a`, `b`) and record the link. -/
def ZState.merge (z : ZState) (s t : String) (a b : Nat) : ZState :=
  { z with label := fun x => if z.label x = some b then some a else z.label x,
           edges := (s, t) :: z.edges }

/-- The record holds `t := convert(o, s)`: `t` was derived from `s` alone. -/
def recLink (st : State) (s t : String) : Bool :=
  match st.find t with
  | some i => decide (i.prem = [s])
  | none => false

/-- Clauses 1–4 of `QAdmTransport(o,s,t)`, tied to the record. -/
def transportOk (st : State) (z : ZState) (o s t : String) : Bool :=
  match z.get o with
  | some (.op l₁ l₂ G) =>
    match z.get l₁, z.get l₂ with
    | some (.layer f₁ D₁), some (.layer f₂ D₂) =>
        functional G && decide (s ∈ D₁) && decide (t ∈ D₂) && decide ((s, t) ∈ G) &&
        z.isState s && z.isState t && decide (st.findMap o = some (f₁, f₂)) && recLink st s t
    | _, _ => false
  | _ => false

/-- `QRead(r,s,w)`. -/
def readOk (z : ZState) (r s w : String) : Bool :=
  match z.get r with
  | some (.readout l W R) =>
    match z.get l with
    | some (.layer _ D) => functional R && decide (s ∈ D) && decide ((s, w) ∈ R) && decide (w ∈ W)
    | _ => false
  | _ => false

/-- `QBranchRef(b,s,t)` or `QShellRef(b,s,t)`. -/
def refineOk (z : ZState) (b s t : String) : Bool :=
  match z.get b with
  | some (.branch _ B) => decide ((s, t) ∈ B) && z.isState s && z.isState t
  | some (.shell _ _ T) => decide ((s, t) ∈ T) && z.isState s && z.isState t
  | _ => false

/-- Join two classes after a successful check. -/
def ZState.link (z : ZState) (ok : Bool) (s t : String) : Option ZState :=
  match z.label s, z.label t with
  | some a, some b => if ok = true then some (z.merge s t a b) else none
  | _, _ => none

/-- Check one ZF line against the record `st` and the ZF objects before it. -/
def zstep (st : State) (z : ZState) : ZLine → Option ZState
  | .obj k o => if (z.get k).isNone && objOk st z k o then some (z.addObj k o) else none
  | .transport o s t => z.link (transportOk st z o s t) s t
  | .read r s w => if readOk z r s w then some z else none
  | .refine b s t => z.link (refineOk z b s t) s t
  | .same s t =>
      match z.label s, z.label t with
      | some a, some b => if a = b then some z else none
      | _, _ => none

def zrun (st : State) : ZState → List ZLine → Option ZState
  | z, [] => some z
  | z, l :: ls =>
      match zstep st z l with
      | some z' => zrun st z' ls
      | none => none

/-! ## The class invariant -/

/-- Labels are below `next`, and equal labels mean linked. -/
def Inv (z : ZState) : Prop :=
  (∀ x c, z.label x = some c → c < z.next) ∧
  (∀ x y c, z.label x = some c → z.label y = some c → Linked z.edges x y)

theorem inv_empty : Inv {} := by
  constructor <;> intros <;> simp_all

theorem inv_addObj {z : ZState} (hz : Inv z) (k : String) (o : Obj) : Inv (z.addObj k o) := by
  cases o with
  | state a =>
    refine ⟨?_, ?_⟩
    · intro x c hx
      simp only [ZState.addObj] at hx ⊢
      split at hx
      · cases hx; omega
      · have := hz.1 x c hx; omega
    · intro x y c hx hy
      simp only [ZState.addObj] at hx hy ⊢
      split at hx <;> split at hy
      · subst_vars; exact .refl _
      · cases hx; have := hz.1 y _ hy; omega
      · cases hy; have := hz.1 x _ hx; omega
      · exact hz.2 x y c hx hy
  | _ => exact hz

theorem inv_merge {z : ZState} (hz : Inv z) {s t : String} {a b : Nat}
    (hs : z.label s = some a) (ht : z.label t = some b) : Inv (z.merge s t a b) := by
  have mono : ∀ {x y}, Linked z.edges x y → Linked ((s, t) :: z.edges) x y :=
    Linked.mono (fun e he => List.mem_cons_of_mem _ he)
  have st' : Linked ((s, t) :: z.edges) s t := .edge (List.mem_cons_self ..)
  refine ⟨?_, ?_⟩
  · intro x c hx
    simp only [ZState.merge] at hx ⊢
    split at hx
    · cases hx; exact hz.1 s a hs
    · exact hz.1 x c hx
  · intro x y c hx hy
    simp only [ZState.merge] at hx hy ⊢
    split at hx <;> split at hy
    · rename_i h1 h2; exact mono (hz.2 x y b h1 h2)
    · rename_i h1 h2
      -- x in t's class, y in s's class
      cases hx
      have hxt := mono (hz.2 x t b h1 ht)
      have hsy := mono (hz.2 s y a hs hy)
      exact .trans hxt (.trans (.symm st') hsy)
    · rename_i h1 h2
      cases hy
      have hyt := mono (hz.2 y t b h2 ht)
      have hsx := mono (hz.2 s x a hs hx)
      exact .symm (.trans hyt (.trans (.symm st') hsx))
    · exact mono (hz.2 x y c hx hy)

theorem link_inv {z z' : ZState} {ok : Bool} {s t : String} (hz : Inv z)
    (h : z.link ok s t = some z') :
    ok = true ∧ Inv z' ∧ Linked z'.edges s t ∧ (∀ e ∈ z.edges, e ∈ z'.edges) := by
  unfold ZState.link at h
  split at h
  · rename_i a b hs ht
    split at h
    · rename_i hok
      cases h
      exact ⟨hok, inv_merge hz hs ht, .edge (List.mem_cons_self ..),
        fun e he => List.mem_cons_of_mem _ he⟩
    · cases h
  · cases h

/-- Every accepted ZF line keeps the invariant and never drops a link. -/
theorem zstep_inv {st : State} {z z' : ZState} {l : ZLine} (hz : Inv z)
    (h : zstep st z l = some z') : Inv z' ∧ ∀ e ∈ z.edges, e ∈ z'.edges := by
  cases l with
  | obj k o =>
    simp only [zstep] at h
    split at h
    · cases h
      refine ⟨inv_addObj hz k o, ?_⟩
      intro e he
      cases o <;> exact he
    · cases h
  | transport o s t =>
    have := link_inv hz h; exact ⟨this.2.1, this.2.2.2⟩
  | read r s w =>
    simp only [zstep] at h
    split at h
    · cases h; exact ⟨hz, fun _ he => he⟩
    · cases h
  | refine b s t =>
    have := link_inv hz h; exact ⟨this.2.1, this.2.2.2⟩
  | same s t =>
    simp only [zstep] at h
    split at h
    · split at h
      · cases h; exact ⟨hz, fun _ he => he⟩
      · cases h
    · cases h

theorem zrun_inv {st : State} :
    ∀ {z z' : ZState} {ls : List ZLine}, Inv z → zrun st z ls = some z' →
      Inv z' ∧ ∀ e ∈ z.edges, e ∈ z'.edges
  | _, _, [], hz, h => by cases h; exact ⟨hz, fun _ he => he⟩
  | z, _, l :: ls, hz, h => by
    simp only [zrun] at h
    split at h
    · rename_i z₁ h₁
      have a := zstep_inv hz h₁
      have b := zrun_inv a.1 h
      exact ⟨b.1, fun e he => b.2 e (a.2 e he)⟩
    · cases h

/-! ## What a successful check guarantees -/

/-- `QAdmTransport(o,s,t)`: an accepted transport line meets clauses 1–4 of the Companion
definition — `o` is a functional operator code between two layers, `s` and `t` are coded
states on the source and target layer, the graph sends `s` to `t` — `o` is a declared map
between the layers' frames, the record holds `t := convert(o, s)`, and afterwards `s` and `t`
are in one closure class (clause 5, the axiom "admissibility implies closure preservation"). -/
theorem transport_sound {st : State} {z z' : ZState} {o s t : String} (hz : Inv z)
    (h : zstep st z (.transport o s t) = some z') :
    (∃ l₁ l₂ G f₁ f₂ D₁ D₂,
      z.get o = some (.op l₁ l₂ G) ∧ z.get l₁ = some (.layer f₁ D₁) ∧
      z.get l₂ = some (.layer f₂ D₂) ∧
      (∀ p ∈ G, ∀ q ∈ G, p.1 = q.1 → p.2 = q.2) ∧
      s ∈ D₁ ∧ t ∈ D₂ ∧ (s, t) ∈ G ∧ z.isState s = true ∧ z.isState t = true ∧
      st.findMap o = some (f₁, f₂) ∧ ∃ i, st.find t = some i ∧ i.prem = [s]) ∧
    Linked z'.edges s t ∧ Inv z' := by
  have hl := link_inv hz h
  refine ⟨?_, hl.2.2.1, hl.2.1⟩
  have hok := hl.1
  unfold transportOk at hok
  split at hok
  · rename_i l₁ l₂ G ho
    split at hok
    · rename_i f₁ D₁ f₂ D₂ h₁ h₂
      simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
      obtain ⟨⟨⟨⟨⟨⟨⟨hf, hs⟩, ht⟩, hG⟩, hss⟩, hts⟩, hm⟩, hr⟩ := hok
      refine ⟨l₁, l₂, G, f₁, f₂, D₁, D₂, ho, h₁, h₂, functional_sound hf, hs, ht, hG, hss, hts,
        hm, ?_⟩
      unfold recLink at hr
      split at hr
      · rename_i i hi
        exact ⟨i, hi, of_decide_eq_true hr⟩
      · cases hr
    · cases hok
  · cases hok

/-- `QRead(r,s,w)`: `r` is a functional readout code on a layer that holds `s`, and its graph
sends `s` to the value `w` of its target. -/
theorem read_sound {st : State} {z z' : ZState} {r s w : String}
    (h : zstep st z (.read r s w) = some z') :
    z' = z ∧ ∃ l W R f D, z.get r = some (.readout l W R) ∧ z.get l = some (.layer f D) ∧
      (∀ p ∈ R, ∀ q ∈ R, p.1 = q.1 → p.2 = q.2) ∧ s ∈ D ∧ (s, w) ∈ R ∧ w ∈ W := by
  simp only [zstep] at h
  split at h
  · rename_i hok
    cases h
    refine ⟨rfl, ?_⟩
    unfold readOk at hok
    split at hok
    · rename_i l W R hr
      split at hok
      · rename_i f D hl
        simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
        obtain ⟨⟨⟨hf, hs⟩, hw⟩, hW⟩ := hok
        exact ⟨l, W, R, f, D, hr, hl, functional_sound hf, hs, hw, hW⟩
      · cases hok
    · cases hok
  · cases h

/-- `QBranchRef(b,s,t)` / `QShellRef(b,s,t)`: the branch or shell code relates `s` to `t`,
and afterwards they are in one closure class (closure-admissible refinement). -/
theorem refine_sound {st : State} {z z' : ZState} {b s t : String} (hz : Inv z)
    (h : zstep st z (.refine b s t) = some z') :
    ((∃ c B, z.get b = some (.branch c B) ∧ (s, t) ∈ B) ∨
     (∃ r q T, z.get b = some (.shell r q T) ∧ (s, t) ∈ T)) ∧
    Linked z'.edges s t ∧ Inv z' := by
  have hl := link_inv hz h
  refine ⟨?_, hl.2.2.1, hl.2.1⟩
  have hok := hl.1
  unfold refineOk at hok
  split at hok
  · rename_i c B hb
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    exact .inl ⟨c, B, hb, hok.1.1⟩
  · rename_i r q T hb
    simp only [Bool.and_eq_true, decide_eq_true_eq] at hok
    exact .inr ⟨r, q, T, hb, hok.1.1⟩
  · cases hok

/-- `QClEq(s,t)`: an accepted `same` line means `s` and `t` are linked by admissible
transports and refinements. -/
theorem same_sound {st : State} {z z' : ZState} {s t : String} (hz : Inv z)
    (h : zstep st z (.same s t) = some z') : z' = z ∧ Linked z.edges s t := by
  simp only [zstep] at h
  split at h
  · rename_i a b hs ht
    split at h
    · rename_i hab
      cases h
      subst hab
      exact ⟨rfl, hz.2 s t a hs ht⟩
    · cases h
  · cases h

/-- Every accepted `same s t`, `transport o s t` or `refine b s t` line of a run still holds
in the closure relation at the end of the run. -/
theorem zrun_linked {st : State} {s t : String} :
    ∀ {z z' : ZState} {ls : List ZLine}, Inv z → zrun st z ls = some z' →
      (.same s t ∈ ls ∨ (∃ o, .transport o s t ∈ ls) ∨ (∃ b, .refine b s t ∈ ls)) →
      Linked z'.edges s t
  | _, _, [], _, _, hm => by simp at hm
  | z, z', l :: ls, hz, h, hm => by
    simp only [zrun] at h
    split at h
    · rename_i z₁ h₁
      have a := zstep_inv hz h₁
      have b := zrun_inv a.1 h
      have here : l = .same s t ∨ (∃ o, l = .transport o s t) ∨ (∃ b, l = .refine b s t) →
          Linked z'.edges s t := by
        intro hl
        have hz₁ : Linked z₁.edges s t := by
          rcases hl with rfl | ⟨o, rfl⟩ | ⟨c, rfl⟩
          · have := same_sound hz h₁
            exact this.2.mono (fun e he => by rw [this.1]; exact he)
          · exact (transport_sound hz h₁).2.1
          · exact (refine_sound hz h₁).2.1
        exact hz₁.mono b.2
      rcases hm with hm | ⟨o, hm⟩ | ⟨c, hm⟩
      · rcases List.mem_cons.mp hm with e | e
        · exact here (.inl e.symm)
        · exact zrun_linked a.1 h (.inl e)
      · rcases List.mem_cons.mp hm with e | e
        · exact here (.inr (.inl ⟨o, e.symm⟩))
        · exact zrun_linked a.1 h (.inr (.inl ⟨o, e⟩))
      · rcases List.mem_cons.mp hm with e | e
        · exact here (.inr (.inr ⟨c, e.symm⟩))
        · exact zrun_linked a.1 h (.inr (.inr ⟨c, e⟩))
    · cases h

/-- A ZF block checked from scratch: every asserted `same s t` holds, and every admissible
transport or refinement lies in the closure relation `QClEq` of the final state. -/
theorem checked_same {st : State} {z' : ZState} {ls : List ZLine} {s t : String}
    (h : zrun st {} ls = some z') (hm : .same s t ∈ ls) : Linked z'.edges s t :=
  zrun_linked inv_empty h (.inl hm)

theorem checked_transport {st : State} {z' : ZState} {ls : List ZLine} {o s t : String}
    (h : zrun st {} ls = some z') (hm : .transport o s t ∈ ls) : Linked z'.edges s t :=
  zrun_linked inv_empty h (.inr (.inl ⟨o, hm⟩))

/-! ## Reading ZF lines (not verified; only the checker above is) -/

open QAM.QamFile (toS trimC stripPrefix stripSuffix splitOnce)

/-- Split at commas that are not inside `{}`, `()` or `<>`. -/
def splitTop (l : List Char) : List (List Char) :=
  let rec go : List Char → Nat → List Char → List (List Char) → List (List Char)
    | [], _, cur, acc => (cur.reverse :: acc).reverse
    | c :: cs, d, cur, acc =>
      if c = ',' ∧ d = 0 then go cs d [] (cur.reverse :: acc)
      else if c = '{' ∨ c = '(' ∨ c = '<' then go cs (d + 1) (c :: cur) acc
      else if c = '}' ∨ c = ')' ∨ c = '>' then go cs (d - 1) (c :: cur) acc
      else go cs d (c :: cur) acc
  go l 0 [] []

def names (l : List Char) : Except String (List String) := do
  let some r := stripPrefix "{".toList (trimC l) | throw "expected '{'"
  let some r := stripSuffix "}".toList r | throw "expected '}'"
  return ((splitTop r).map trimC).filter (fun x => !x.isEmpty) |>.map toS

def pairs (l : List Char) : Except String (List (String × String)) := do
  let some r := stripPrefix "{".toList (trimC l) | throw "expected '{'"
  let some r := stripSuffix "}".toList r | throw "expected '}'"
  ((splitTop r).map trimC).filter (fun x => !x.isEmpty) |>.mapM fun p => do
    let some q := stripPrefix "(".toList p | throw "expected '('"
    let some q := stripSuffix ")".toList q | throw "expected ')'"
    match (splitTop q).map (fun x => toS (trimC x)) with
    | [a, b] => return (a, b)
    | _ => throw "a pair needs two names"

def parseObj (body : List Char) : Except String Obj := do
  let some r := stripPrefix "<".toList (trimC body) | throw "expected '<'"
  let some r := stripSuffix ">".toList r | throw "expected '>'"
  let fs := (splitTop r).map trimC
  let nm := fun (x : List Char) => toS x
  match fs with
  | [k, a] =>
    if k = "0".toList then return .state (nm a)
    else if k = "6".toList then return .witness (nm a)
    else throw "unknown tag"
  | [k, a, b] =>
    if k = "1".toList then return .layer (nm a) (← names b)
    else if k = "4".toList then return .branch (nm a) (← pairs b)
    else if k = "7".toList then return .tensor (nm a) (nm b)
    else throw "unknown tag"
  | [k, a, b, c] =>
    if k = "2".toList then return .op (nm a) (nm b) (← pairs c)
    else if k = "3".toList then return .readout (nm a) (← names b) (← pairs c)
    else if k = "5".toList then return .shell (nm a) (nm b) (← pairs c)
    else throw "unknown tag"
  | _ => throw "wrong number of fields"

def threeNames (r : List Char) : Except String (String × String × String) :=
  match (splitOn ' ' (trimC r)) with
  | [a, b, c] => .ok (toS a, toS b, toS c)
  | _ => .error "expected three names"
where
  splitOn (d : Char) (l : List Char) : List (List Char) :=
    (QAM.QamFile.splitChar d l).filter (fun x => !x.isEmpty)

/-- Parse a ZF line; `none` if the line is not a ZF line. -/
def parseZLine (raw : List Char) : Option (Except String ZLine) :=
  let l := trimC raw
  if let some r := stripPrefix "zf ".toList l then
    some <| match splitOnce " := ".toList r with
      | some (k, body) => (parseObj body).map (.obj (toS (trimC k)))
      | none => .error "expected 'zf KEY := <...>'"
  else if let some r := stripPrefix "transport ".toList l then
    some <| (threeNames r).map fun (a, b, c) => .transport a b c
  else if let some r := stripPrefix "read ".toList l then
    some <| (threeNames r).map fun (a, b, c) => .read a b c
  else if let some r := stripPrefix "refine ".toList l then
    some <| (threeNames r).map fun (a, b, c) => .refine a b c
  else if let some r := stripPrefix "same ".toList l then
    some <| match (QAM.QamFile.splitChar ' ' (trimC r)).filter (fun x => !x.isEmpty) with
      | [a, b] => .ok (.same (toS a) (toS b))
      | _ => .error "same needs two names"
  else none

/-- A human-readable reason for a rejected ZF line (diagnostics only). -/
def zreason (st : State) (z : ZState) : ZLine → String
  | .obj k o =>
      if (z.get k).isSome then s!"zf object {k} is declared twice"
      else match o with
        | .state a => if k ≠ a then s!"coded state {k} must carry its own key, not {a}"
                      else s!"coded state {a} is not a declared claim"
        | .layer l _ => s!"layer {k}: every member must be a coded state of frame {l}"
        | .op .. => s!"operator {k}: needs a declared map {k} between the frames of two layers, a functional graph, and pairs from source to target layer"
        | .readout .. => s!"readout {k}: needs a layer, a functional graph and pairs from the layer into its values"
        | .branch .. | .shell .. => s!"{k}: every pair must relate coded states"
        | .witness u => s!"witness {k}: {u} is not a declared claim"
        | .tensor p q => s!"tensor {k}: {p} or {q} is not a zf object"
  | .transport o s t =>
      if (z.label s).isNone ∨ (z.label t).isNone then s!"{s} or {t} is not a coded state"
      else if recLink st s t = false then s!"the record has no line {t} := convert({o}, {s})"
      else s!"{o} does not transport {s} to {t} (graph, layers or map frames do not fit)"
  | .read r s w => s!"readout {r} does not send {s} to {w}"
  | .refine b s t => s!"{b} is no branch or shell code relating {s} to {t}"
  | .same s t => s!"{s} and {t} are not in one closure class (no chain of admissible transports or refinements)"

end QAM.ZF
