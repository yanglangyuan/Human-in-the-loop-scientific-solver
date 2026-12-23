# Project implementation and validation

Record the current revision, environment, inputs, seeds, hardware and baseline command as applicable. Preserve user changes. Define acceptance criteria and failure conditions before tuning. Hold out independent cases by physical specimen, trajectory or other relevant group. Keep the final test separate from selection.

Implement the smallest reversible change. Run a smoke test, a known-answer or independent reference case, a stress case and a matched baseline where applicable. Isolate causes by changing one factor at a time. Report negative results and variation across repeats. Check raw outputs, units, missing values and leakage before interpreting any gain. Distinguish implementation correctness from agreement with observations.

For a VUMAT to Python bridge, measure serialization, waiting, transfers, inference and full solver time separately. Synchronize asynchronous measurements and separate warm-up. Check component order, shear conventions, units, frame, state identity under block reordering, restart behavior and graph neighborhood completeness. Compare identical paths and initial states from a material point through a single element and a representative mesh where supported. Test unloading and unfamiliar paths. Report errors in both stresses and state trajectories. Use actual solver and compiler versions. A mock bridge leaves solver integration unverified.

Preserve a concise record of hypothesis, change, command, raw result location, comparison, verdict and rollback. On failure localize the fault to data, assumption, derivation, implementation or environment before retrying.
