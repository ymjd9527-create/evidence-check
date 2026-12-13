# Evidence Check

A small, dependency-free QA helper for document Q&A. Compare three observations separately: whether the answer was correct or appropriately withheld, which source identifiers were cited, and whether the expected number of manual-review entries appeared. An honest abstention can still fail the workflow if no one receives the question.

## Try it

Python 3.9+; no API key, network connection, or third-party package is required.

```sh
python evidence_check.py examples/plan.json examples/observed.json
python -m unittest -v
```

The example is fictional and intentionally fails E03's queue check. Exit codes: 0 = all fields pass; 1 = at least one failure or unobserved field; 2 = invalid input.

Use the same case ID in the plan and observations. Record the answer category after comparing the displayed answer to your expected answer: `supported`, `abstained`, or `incorrect`. Record the exact identifiers cited as evidence and the number of new review entries for the case. Omit an observation or use null if you did not check it. Citation order does not matter. The tool compares labels; it does not evaluate prose, call a model, or verify a queue automatically.

## 中文说明

这是一个文档问答的验收小工具。人工检查回答后，把回答判断、引用条款和新增人工复核条数填入 JSON；工具逐项比对，输出 CSV。示例中的系统没有瞎答，但漏建人工复核记录，故该项故意失败。未检查的项不会被算作通过。

## Contributing

For a bug report, include the version, smallest synthetic input that reproduces it, the command, expected output, and actual output. Do not include credentials, private policies, or customer/student data. Add a regression test for behavioral changes. A useful first real-world check is whether the report makes the cause of a failed case obvious without opening the JSON.
