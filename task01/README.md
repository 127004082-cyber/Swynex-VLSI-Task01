# Task 01 – Specify Logic

## Scope
Simulated digital controller; synthetic practice data. Reference model inferred from the 16 supplied rows: output = ~reset & enable & input_a & input_b. This is a proposed logic consistent with all supplied rows, not an independently specified controller requirement.

## Assumptions
All four inputs are single-bit, binary, active high. Reset overrides enable and data; output is zero when reset=1 or enable=0. No clock is required for the combinational truth table. If implemented as a registered controller, assume rising-edge sampling and synchronous active-high reset with reset priority; output holds between edges. This registered behavior is an assumption, not verified by the CSV. Missing values and nonbinary values are rejected by the validation wrapper, not silently converted to 0. expected_output is the supplied reference, not a logic input. No physical units apply; case_id is text.

## Workflow
1. Retain original practice-data.csv and data-dictionary.csv unchanged.
2. Inspect the 16 records and infer the Boolean expression.
3. Copy the 16 input combinations and reference outputs to truth-table.csv.
4. Run the local Python reference model against all supplied records and three labeled synthetic validation cases.
5. Record results in validation-results.csv and validation-log.txt. The original validation template is retained separately.

## Setup and reproduction
Python 3, standard library only. Run `python validate.py` from this folder. It reads practice-data.csv and writes validation-results.csv and validation-log.txt. Inspect the log for all 16 comparisons and three validation cases.

## Limitations
No HDL simulation, synthesis, timing analysis or hardware test was performed. Missing and invalid inputs are validation-layer outcomes, not binary hardware outputs. The supplied data does not specify clocking or reset timing; assumptions above are proposed. All inputs are synthetic.
