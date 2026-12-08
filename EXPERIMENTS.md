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

**Unfortunately, between the following steps I updated more than one parameter of the configuration files:**
- step 0 → step 2: `configs/reference.yaml` → `configs/resnet18.yaml` (model, image size, batch size, learning rate, backbone learning rate, weight decay)
- step 2 → step 3: `configs/resnet18.yaml` → `configs/efficientnet_v2_s.yaml` (model, learning rate)
- step 3 → step 4: `configs/efficientnet_v2_s.yaml` → `configs/convnext_tiny.yaml` (model, learning rate)

| # | change | why I expected it to help | config | fold 0 | fold 1 | fold 2 | fold 3 | out-of-fold | kept? |
|---|---|---|---|---|---|---|---|---|---|
| 0 | The reference, your own run (about 0.194) | Baseline that every later change is compared against. | `configs/reference.yaml` |0.1732 | 0.1858 | 0.2262 | 0.1820 | 0.1949 | yes |
| 1 | Changed learning rate to `1e-3` from `2e-3`. | Expected slightly worse RMSE: smaller steps may not converge in the same number of epochs. | `configs/lr1e-3.yaml` | 0.1772 | 0.1872 | 0.2309 | 0.1778 | 0.1963 | no |
| 2 | Changed model from SmallCNN to ResNet18 (ImageNet-pretrained, `freeze: none`), using the lab 6 settings: image size 768 → 512, batch size 32 → 16, lr `2e-3` → `3e-4`, new `backbone_lr: 1.0`, weight decay 0.05 → 0.01. | A deeper network pre-trained on ImageNet-1K (1M+ images) should beat a small CNN trained from scratch. | `configs/resnet18.yaml`| 0.1406 | 0.1415 | 0.1747 | 0.1411 | 0.1517 | yes |
| 3 | Changed ResNet18 to EfficientNet_v2_s, and lr from `3e-4` to `1e-3`. | Much higher ImageNet accuracy in torchvision (~84.2% vs. 69.8%) should give better features. | `configs/efficientnet_v2_s.yaml` | 0.1325 | 0.1399 | 0.1824 | 0.1252 |  0.1481 | yes | 
| 4 | Changed model EfficientNet_V2_S to Convnext_tiny, and lr back from `1e-3` to `3e-4`. | Exploratory test: ConvNeXt's modernized design often fine-tunes well despite slightly lower ImageNet accuracy. | `configs/convnext_tiny.yaml` | 0.1397 | 0.1297 | 0.1260 | 0.1255 | 0.1295 | yes
|5| Changed image size from 512 to 768 (reference) in Convnext_Tiny configuration | Higher resolution keeps fine details that are lost when the image is shrunk to 512. | `configs/convnext_tiny_imgsize768.yaml` | 0.1286 | 0.1202 | 0.1248 | 0.1084 | 0.1199 | yes | 
| 6 | Changed backbone_lr from 1.0 to 4.0e-5 | A much smaller backbone learning rate should protect the pre-trained features while the new head learns. | `configs/convnext_tiny_imgsize768_blr4e-5.yaml` | 0.1935 | 0.1961 | 0.1943 | 0.1879 | 0.1925 | no | 
| 7 | Changed bacbone_lr from 1.0 to 0.3 | Middle ground: the backbone still adapts, but gently enough not to damage the pre-trained features. | `configs/convnext_tiny_imgsize768_blr0.3.yaml` | 0.1274 | 0.1202 | 0.1184 | 0.1095 | 0.1181 | yes  |
| 8 | Freezed model trunk | Expected worse score: a control run to measure how much fine-tuning the backbone helps. | `configs/convnext_tiny_imgsize768_blr0.3_freeze_trunk.yaml`| 0.1418 | 0.1283 | 0.1271 | 0.1250 | 0.1299 | no | 
|9 | Chnaged image size from 768 to 1024 | 512 → 768 helped, so an even higher resolution should help more. | `configs/convnext_tiny_imgsize1024_blr0.3.yaml` | 0.1330 | 0.1184 | 0.1282 | 0.1074 | 0.1213 | no |
| 10 | Changed dropout value from 0.0 to 0.3 | Randomly dropping activations reduces overfitting and should improve generalization. | `configs/convnext_tiny_imgsize768_blr0.3_dropout0.3.yaml`| 0.1249 | 0.1151 | 0.1227 | 0.1076 | 0.1173 | yes | 
|11| Changed weight decay from 0.01 to 0.05 | Stronger regularization; 0.05 is also the value ConvNeXt was originally trained with. | `configs/convnext_tiny_imgsize768_blr0.3_dropout0.3_weightdecay0.05.yaml` | 0.1248 | 0.1204 |  0.1199 | 0.1021 | 0.1158 | yes |


**Selected submission:** step 11, `convnext_tiny_imgsize768_blr0.3_dropout0.3_weightdecay0.05.csv` (`https://drive.google.com/drive/folders/1ebOJ1suuwxns-PYIuT5ipY7rAnBEA4ZO?usp=drive_link`), public RMSE 0.13881,
checkpoint: `convnext_tiny_imgsize768_blr0.3_dropout0.3_weightdecay0.05` (`https://drive.google.com/drive/folders/1ebOJ1suuwxns-PYIuT5ipY7rAnBEA4ZO?usp=drive_link`)
