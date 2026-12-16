# Proof-carrying English draft | an authored template can win

**Decision:** keep one fixed, reviewed bilingual template as default. An optional selector may choose from approved presentation variants, not contribute English or Mandarin prose to a deliverable draft. This offline prototype tests whether protected clauses survive the selection boundary. It does not show added utility from a model.

## What was measured

Eleven new synthetic cases, two narrowly registered workshop scopes, three exact protected slots per case: (1) permission or prohibition for an exact asset and audience, not a command, (2) a date/time with explicit UTC offset and strict “before” versus inclusive “by,” and (3) a total quantity cap, never per person; the cap explicitly does not authorize distribution or allocation. Every required clause must link to at least one authorized evidence ID. A single genuine source may support multiple clauses; it is not counted as multiple independent witnesses. A stale revision, arbitrary scope, missing slot, wrong quantity basis, or unbound proof ID gets no English or Chinese output.

| Same independently specified evidence | Ready | Hold |
|---|---:|---:|
| Fixed exact bilingual template | 4/11 | 7/11 |
| Optional approved style selector, seven assigned variants per case | 28/77 | 49/77 |

The second row repeats the **same 11 cases**. Its 28 drafts have the same protected slot/proof assignments as their fixed-template counterparts. The seven optional presentations include raw hostile English, an invalid style with a line break and action, wrong claim IDs, unknown top-level keys, and an arbitrary nested prose object. None of that text is printed, copied, hashed into a delivered proof, or used to make a meaning claim. Unsupported style selections fall back to the exact template only if the underlying evidence is independently valid. Fourteen tests include all eight legal English style combinations on the four known-ready cases, proof tampering, malformed values, canonical timestamps, and directed publishing destination versus recording purpose, an explicitly submitted asset and named destination, exact bilingual read-back on the authored catalog. A Chinese card may equal its Chinese sentence variant, which provides no evidence of improved readability.

**Functional comparison, not a usability trial.** One explicit review action is assumed for both arms when they receive the same verified data. A human opening and selecting one optional alternative adds at least one interaction in the illustrated UI; choosing alternatives for three separate fields adds three. No actual click or time was recorded. No extra collection, automatic authoring benefit, avoided edits, trust gain, injury reduction or reader comprehension was estimated. Choose the fixed template unless a permissioned study shows a gain in first unaided interpretation, without more critical errors or review burden.

## Proof contract and limitations

- The caller supplies exact current review scope, actor, revision and cut; independent retained evidence pins the entire typed packet, exact tested renderer bytes and exact scope catalog. The exact output proof binds every required protected field, proof ID, clause order and approved render style. A verifier independently given that retained input can reconstruct and require the exact rendering for the proposed approved style; appended prose, swapped IDs, missing clause, unsupported style or inconsistent language fails. A different approved style, consistently re-rendered with its matching proof, can also verify against that same evidence. The proof does not attest that this exact style is what a user previously saw or approved; live approval would also need to retain the specific rendered artifact and revision. The application cannot copy automatically or send anything.
- “Reversible” means that exact generated text can be read back through a finite preapproved phrase lookup for the given known packet. This is not a semantic parser or a validator for novel English. It does not rely on a purported regex test for prose equivalence. Passing the generated lookup cannot establish that a first-time human reader understands the authorized meaning of every template; independent bilingual review is still required. Raw optional paraphrase exists outside the protected lane and is deliberately not returned even with a warning.
- The prototype does not authenticate a signature, an issuer, the latest clock, metadata or the meaning of an archived excerpt. A coherently wrong packet that the system was told to trust will yield exactly that wrong claim, a limitation exercised by a test. Plain strings describing source IDs are not independent provenance. The upstream reviewed authority and corroboration must bind the same exact scope/revision, all supporting IDs and permission roles. Separate per-slot authorities have to be checked before combining facts; both registered examples use one defined actor. A packet unavailable or wrongly scoped cannot be rescued by choosing a more fluent string.
- A draft which someone manually copies elsewhere loses its machine-checkable proof unless the recipient has authorized access to independently retained proof and original slots. Do not silently call that copied text verified or current. No private evidence excerpts accompany the plain English copy, and public text should never include private IDs by default.
- In a production comparison the fixed template must get the identical authorized packet and independent revision gate. The optional selector gets no extra sources or rehearsal answers. Measure time to review and repair (median/p90), first blinded recipient action, incorrect inference and unsafe critical release, exact-groundable coverage, cognitive/friction cost, abandonment and comprehension of withheld evidence. Retain the source separately. If a static template matches those outcomes, do not introduce a model at this boundary.

## Replay

Python 3.11+ standard library, no model files, services, signatures or network.

```sh
python3 -B -m unittest -v
python3 -B benchmark.py | cmp - results.json
```

All examples are newly authored for this synthetic package. No active model-comparison outputs, hidden cases or user data were used.

