"""Stage IDs shared by the workflow and its CLI."""

STAGES = (
    "0_init", "1_parsing", "2_analyzing", "3_prd_reviewing", "4_confirming",
    "5_recalling", "6_generating", "7_self_check", "8_formatting", "9_uploading",
    "10_waiting_modify", "11_downloading", "12_analyzing_diff", "13_updating_kb",
)
APPROVAL_STAGES = {4, 13}

if __name__ == "__main__":
    print("\n".join(STAGES))
