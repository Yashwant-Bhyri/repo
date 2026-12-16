# Replay and scope

This package supplies synthetic scenario definitions, raw captured outputs and code for an AI-assisted research exercise; no human participant responses, private chats, user identifiers, external submissions, or model weights. The cases were authored with AI assistance, not collected from fans. Publication does not authorize a live pilot.

## Reproduce the calculation without a model

From this directory, Python 3.11+:

```sh
python -m unittest -v test_summary
python summarize.py evidence/traces.jsonl /tmp/tiger-traces --audit evidence/native-audit.json
python plot.py /tmp/tiger-traces   # optional; matplotlib
```

The chart numbers are donor-oriented: a positive raw margin change moves toward the opposite context's literal option label, whether or not its baseline decision was right. The plotted median first combines both orders and directions within each of the synthetic families. Family membership, option-order sensitivity, label margins, and every swept block can be audited in the CSV and JSON. The run packets separately record hashes and conditions where available. The lab records exact output conditions rather than assuming a room-temperature sample will be identical across runtimes.

## Checkpoint lineage

- Prior frontier experiment: [frozen inputs and paired-context result](https://github.com/Yashwant-Bhyri/repo/tree/cda66067eb855b52c2d523b3c8f316cb74e9ce9e/tiger-b/frontier).
- Mechanistic input: official [Qwen2.5 0.5B Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/main/qwen2.5-0.5b-instruct-q4_k_m.gguf), file SHA-256 `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`. Q4_K_M mixed quantization, dequantized blockwise into float32 for inspection, not training.
- Native reference: [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500), Linux x64 server SHA-256 `cf1c1bc1140d1c041810c9444b80d52450aa32fccae052e52cf8cb2786cd102d`. HTTP run connects to a CPU-only loopback server. This is native *quantized* inference, not original unquantized model equivalence.
- Fixture pin: `60306344fb4a90dbc11e1c0fd70a87346736292a8c9f780909a703e5177608c4`.

## Re-run offline inference

Use Python 3.12 with `numpy==2.3.5`, `scipy==1.17.0`, `gguf==0.17.1` for the layer engine. Provide the b6500 `llama-tokenize` and `llama-server` binaries with their release's adjacent shared libraries and the pinned model file. These commands create new outputs without altering the study record.

```sh
OPENBLAS_NUM_THREADS=6 python engine/trace.py --gguf "$QWEN_GGUF" \
  --tokenizer "$LLAMA_TOKENIZE" --fixtures fixtures/fixtures.jsonl --out /tmp/trace-fresh.jsonl
OPENBLAS_NUM_THREADS=5 python engine/continuation.py --gguf "$QWEN_GGUF" \
  --tokenizer "$LLAMA_TOKENIZE" --fixtures fixtures/fixtures.jsonl --out /tmp/continuation-fresh.jsonl
python controls/native_check.py fixtures/fixtures.jsonl "$QWEN_GGUF" "$LLAMA_SERVER" \
  /tmp/native-fresh.jsonl --fields context same placebo
```

See `benchmark/REPLAY.md`, `architecture/README.md`, and `fixtures/README.md` for model-free verification and exact native and tokenizer artifacts. For replay of the retained package, `sh verify.sh` runs all four unit-test suites, checks manifests, and compares reports to independently recomputed files; it requires no network or model.
