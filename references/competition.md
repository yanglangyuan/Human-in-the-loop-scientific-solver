# Competing explanations and revision

Give rivals stable IDs. Separate a proposed intervention from the explanation for its effect. Allow simultaneous causes. Include the current explanation and a simple null where credible. For each consequential test fill a row before seeing its result.

|Test and independent unit|Fixed inputs and intervention|Observable and uncertainty|H1 prediction|H2 prediction|Control or invalid test|Decision boundary|
|---|---|---|---|---|---|---|
|T1, synthetic trace replay|Fixed inputs, weights and update count. Vary batch size only, preserve point IDs|Synchronized wall time by stage after warm-up over repeats|Launch overhead dominates, total inference time falls|Serialization dominates, serialization time stays high and total gain is limited|Permuting rows with IDs restored changes local trajectories beyond tolerance|Use measured timing variability and predeclared accuracy budget|

The example is a plan. The two effects can coexist. Similar total times alone cannot identify the cause. Check whether batching also changes transfer volume. If so, fix it or measure it separately.

- Identify which outcome would count against each rival, where predictions overlap and whether the instrument can resolve the gap. If all predictions coincide, change the input regime or observable. Prefer the least costly feasible test that separates the leading rivals. Explain what uncertainty survives.
- Specify the independent unit, matching, negative control, tolerance source and stop rule. A placebo should leave the target invariant under the proposed mechanism. Check sensitivity to plausible nuisance choices. Preserve held-out groups and label analyses chosen after seeing data as exploratory.
- Inspect control validity first. A crash, failed control, confounded intervention or wide interval leaves the comparison inconclusive. Record the failure separately. A null result constrains effects only within measured sensitivity.
- Compare each valid outcome to its recorded prediction. Retain, narrow, contradict within scope, or defer each rival. Keep conflicting evidence visible. A surviving rival still needs its own positive test.
- When revising H1 create H1b linked to H1, name the failed assumption, state a different prediction and reserve fresh evidence. A hybrid must predict something its parents cannot explain separately. Reopen a rejected branch only when its input, assumption or evidence changes.
- Stop at the agreed criterion, budget, or when remaining tests cannot change the decision. Report remaining rivals, the strongest objection to the preferred explanation and the next observation that would reverse it. In Explore or Derive, limit iteration to available evidence and permitted checks.
