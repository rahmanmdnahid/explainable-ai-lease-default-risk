"""Reference audit. Pass the prepared df, survival_df, and model_24m objects."""
def run_final_audit(df, survival_df, model_24m):
    expected = {"Charge-off": 13377, "Competing closure": 32057, "Right-censored": 23183}
    assert len(df) == 68655
    assert len(survival_df) == 68617
    assert len(df) - len(survival_df) == 38
    counts = survival_df["Event_Label"].value_counts().to_dict()
    for label, n in expected.items():
        assert int(counts.get(label, 0)) == n, (label, counts.get(label, 0))
    targets = model_24m["Default_24M_Target"].value_counts().to_dict()
    assert len(model_24m) == 39076
    assert int(targets.get(0, 0)) == 29821
    assert int(targets.get(1, 0)) == 9255
    print("All final numerical consistency checks passed.")
