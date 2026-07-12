# Measurement Protocol

## 1. Freeze the environment

Record device, memory capacity, accelerator, runtime, model and quantization, kernel backend, scheduler, cache policy, power mode, temperature policy, and all experiment flags. Do not include serial numbers, account identifiers, credentials, or private endpoint details.

## 2. Synchronize clocks and traces

Assign one `run_id` and one monotonic-clock origin to every job. Carry `request_id`, `agent_node_id`, and parent dependencies through kernel, cache, scheduler, and agent traces.

## 3. Warm up

Warm model weights and compile caches using a declared sequence. Warm-up measurements are retained but excluded from primary estimates.

## 4. Randomize conditions

Randomize the order of eligible configurations within blocks. Repeat conditions across blocks to reduce drift from temperature, background load, and cache history.

## 5. Measure local interfaces

Capture hardware counters or documented proxies, kernel timing and traffic, cache state transitions, scheduler queue and execution events, and agent dependency events. Proxies must be labeled as estimates.

## 6. Measure end-to-end outcome

Job completion begins at admission of the first runnable agent node and ends when the terminal node has produced its declared output. Tool wait and queue time remain part of the outcome unless explicitly analyzed as a separate intervention.

## 7. Split before fitting

Hold out complete configurations, not random trace rows. At least one context-pressure level and one system configuration should be absent from model fitting.

## 8. Evaluate

Report MAE, median absolute percentage error where valid, tail error, intervention-ranking agreement, regime-classification error, and prediction-interval coverage. Include all baselines on identical splits.

## 9. Retain negative results

If the structured graph does not outperform simpler models, publish the null result and identify which interfaces failed to add information.
