# The Node Room

Small reproducible examples for Web3 community administration, using sample records and explicit expected results.

## Who owns the next step after a vote?

Before a community working group hands off its task list, check which tasks still need a volunteer. The fictional [sample export](examples/tasks.csv) has four tasks. Two have no owner.

Run this from the repository root with Python 3.9 or later. It reads the file locally and needs no packages, network connection or wallet.

```sh
python3 examples/task-owners.py examples/tasks.csv
```

Expected output

```text
G-02 | Publish vote tally, round 7
G-04 | Archive forum minutes
Missing owners: 2
```

The sample exits with status **1** because two tasks need review. In a local copy, add a name after the final comma on both G-02 and G-04. Run the command again with the path to your copy. Expect `Missing owners: 0` and status **0**.

### Input and limits

Use a UTF-8 CSV with unique headers including `task_id`, `task` and `owner`. Quote fields containing commas. Each record needs an ID and the same number of fields as the header. Unreadable files and detected input errors return **2**.

Empty and whitespace-only owners count as missing. A value like `TBD` counts as assigned. Confirm each assignment with the volunteer. Keep real contributor exports private.

### Contributing

Include a small fictional test case, the command, the expected result and the operational problem it illustrates. This example was developed with AI assistance. No separate open-source license has been granted.

[Useful Goods Co](https://usefulgoodsco.com/) · thenoderoom@usefulgoodsco.com
