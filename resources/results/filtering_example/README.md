# OpenCLIP filtering example

`input.png`, `generated.png`, and `prompt.txt` are the author's example inputs.
The category is `pill`. `scores.json` stores the actual local inference results,
including full-precision scores, input hashes, software versions, and preprocessing.

The computation follows
https://github.com/luca037/anomaly-instruct-pix2pix/blob/main/eval/clip_filter.py
(retrieved 26 October 2026): generated image first, clean image second; anomaly
prompt first, intact prompt second. The instruction's `add ` prefix is removed
using the same replacement as the remote script. The learned logit scale is
applied before column-wise and row-wise softmax. Rejection is the conjunction
of the same three strict comparisons.

Important: the remote script selects OpenCLIP's **training** transform, including
`RandomResizedCrop`. This example preserves that choice and resets the random
seed to 12345 immediately before preprocessing the pair. It is a reproducible
standalone computation, not a replay of the RNG state of the remote full-dataset
run. Software versions and CPU versus GPU computation can also affect scores.
The third comparison is close to a tie (approximately 0.495 versus 0.505), so
the rejection should not be assumed to hold for every crop of these images.

Recompute (requires OpenCLIP/PyTorch and roughly 10 GB of cached model weights):

```sh
.venv/bin/python scripts/compute_clip_filter_example.py
```

Redraw from the saved scores, without loading the model:

```sh
.venv/bin/python scripts/plot_clip_filter_example.py
```

The output is `img/chap4/clip_filter_example.pdf`. Weights are downloaded into
the git-ignored `.cache/open_clip/` directory.
