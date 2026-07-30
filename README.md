# plumber-ref-lambda-py

Control fixture for the Plumber end-to-end campaign: the simplest thing that
can deploy successfully through the **Serverless API** preset.

The generated workflow hardcodes `lambda_function.lambda_handler` and copies
only root-level `*.py`, so this repo is shaped to that contract exactly. There
is deliberately no `package.json` — the packager tests for it first and would
otherwise treat this as a Node app.

If a deploy of this repo fails, the fault is in Plumber.
