def compact_buffer(records: list[int]) -> None:
    """
    Compact `records` in-place so all non-zero elements stay in their
    original relative order at the front, and all 0s move to the back.
    Must use O(1) extra space and return None.
    """
    # TODO: write your slow/fast (write/read) two-pointer solution here
    read=0
    write=0
    for n in records:
        if n!=0:
            records[read],records[write]=records[write],records[read]
            write=write+1
            read=read+1
        else:
            read=read+1
    return None

print(compact_buffer([0, 101, 0, 204, 305]))

# --- Test Cases ---
if __name__ == "__main__":
    test_cases = [
        # (input_list, expected_after_compaction)
        ([0, 101, 0, 204, 305], [101, 204, 305, 0, 0]),  # standard case
        ([0, 305, 0, 101], [305, 101, 0, 0]),            # preserves order (not sorted!)
        ([0, 0, 0], [0, 0, 0]),                          # all zeros
        ([101, 204, 305], [101, 204, 305]),              # no zeros at all
        ([101, 204, 0, 0], [101, 204, 0, 0]),            # already compacted
        ([0, 0, 101, 204], [101, 204, 0, 0]),            # all zeros at the start
        ([], []),                                        # empty list
        ([0], [0]),                                      # single zero
        ([101], [101]),                                  # single non-zero
        ([-5, 0, -2, 0, 10], [-5, -2, 10, 0, 0]),        # negative record IDs
    ]

    for records, expected in test_cases:
        returned = compact_buffer(records)
        status = "PASS" if (records == expected and returned is None) else "FAIL"
        print(f"[{status}] got={records}, returned={returned} (expected={expected})")