# Experiment log

It is already at the root of your repository; fill it in as you go.

**What counts as a step.** One change to the data handling, the network, the
training or the prediction, applied on top of the previous step, with the
reason you expected it to help. Another seed, a rerun or the same change twice
is not a step. An ensemble counts once, however many models are in it.

**What counts as an improvement.** The out-of-fold RMSE of the four
`group_strict` folds (the four `*_val.csv` files pooled, `eval_ok` rows) is
lower than the step before. The leaderboard does not count here.

The signature needs at least four steps that improved, in one chain from the
reference to your selected submission. Steps that did not help stay in the
table, marked "no", and the next step builds on the last one that did.

| # | change | why I expected it to help | config | fold 0 | fold 1 | fold 2 | fold 3 | out-of-fold | kept? |
|---|---|---|---|---|---|---|---|---|---|
| 0 | The reference, your own run (about 0.194) | This is the baseline evaluation. | `configs/reference.yaml` |0.1732 | 0.1858 | 0.2262 | 0.1820 | 0.1949 | yes |
| 1 | Changed learning rate to `1e-3` from `2e-3`. | Expected higher RMSE, due to decreased learning rate. | `configs/lr1e-3.yaml` | 0.1772 | 0.1872 | 0.2309 | 0.1778 | 0.1963 | no |
| 2 | Changed model from SmallCNN to ResNet18. | I expect better score using industry standard pre-trained architecture. The weights in ResNet18 are trained on ImageNet1K that includes more than 1 million images, so fine-tune should bring improvement. | `configs/resnet18.yaml`| 0.1406 | 0.1415 | 0.1747 | 0.1411 | 0.1517 | yes |


**Selected submission:** step __, `submissions/<file>.csv`, public RMSE ____,
checkpoint `<path or link>`.
