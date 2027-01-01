# Finding paper fibres in X-ray scans

**Question:** if a model learns from a scan made at a synchrotron (PETRA III at DESY), does it still work on a scan from an ordinary lab microscope?

**Short answer:** in this small test, yes, but its advantage over a very simple method became much smaller on new samples.

![Results](results.png)

## Results

The score is IoU: the overlap between the model's answer and the expert labels, where 1 is a perfect match.

| Scan | Where it was made | Blur + brightness limit | U-Net (average of 3 runs) | U-Net range |
|---|---|---|---|---|
| SET3, slices 52–63 | DESY, same sample as training | 0.819 | **0.880** | 0.879–0.881 |
| SET7 | Lab microscope, new sample | 0.825 | **0.841** | 0.834–0.846 |
| SET1 | DESY, new sample | 0.722 | **0.732** | 0.730–0.734 |

## What I did

1. **Data.** I saved a small piece (64 slices, up to 512 × 512 pixels) of three scans, instead of using the full 12 GB.
2. **Simple method.** I blurred each slice slightly (sigma 1) and called every pixel brighter than 135 (out of 255) "fibre". I chose both numbers on SET3 only.
3. **U-Net.** I trained a small U-Net (about 488,000 parameters) on slices 0–43 of SET3. I skipped slices 44–51, because neighbouring slices look almost the same, and used slices 52–63 to pick the best version.
4. **Test.** I tested on SET1 and SET7, which the U-Net had never seen. I trained it three times with different random starts, to see how much the scores change by chance.

## What I learned by looking at the mistakes

White is correct, red is extra, blue is missed.

![Mistakes on SET7](mistakes_set07.png)
![Mistakes on SET1](mistakes_set01.png)

- **The U-Net fills in thick fibres.** Their middles are almost as grey as the background, so a brightness limit leaves holes. In the two slices above, the U-Net missed about half as many fibre pixels.
- **It sometimes joins fibres that lie close together,** by filling the dark gap between them.
- **Some "extra" pixels are not really mistakes.** They follow fibres that are visible in the scan but have no label, mostly in SET1. This means the scores, especially for SET1, are probably lower than the methods deserve.

## Limits

- I used one small piece of each of three scans. That is not enough to say the model works on all lab scans.
- The scans show different paper samples, so I cannot separate the effect of the machine from the effect of the sample.
- I had already scored the simple method on SET1 and SET7 before training the U-Net. I did not use those scores to change the U-Net.
- SET3 slices 52–63 come from the same sample as the training slices, and long fibres can cross the gap, so that score is probably too optimistic.
- I looked for missing labels by eye in one slice per scan. I did not measure how many are missing.

## Files

| File | What it does |
|---|---|
| `get_data.ipynb` | Saves a small piece of each scan |
| `my_baseline.ipynb` | The simple method |
| `my_unet.ipynb` | Trains and tests the U-Net |
| `make_results_graph.py` | Draws the graph |

The notebooks run in Google Colab and keep their files in a Google Drive folder called `desy_fibres`. `my_unet.ipynb` needs a GPU (the free T4 is enough).

## Data and credit

A. Kulachenko, *Manually annotated fibre segmentations of X-ray tomography images of paper*, Zenodo, 2026, [doi:10.5281/zenodo.22793534](https://doi.org/10.5281/zenodo.22793534), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The pictures here show small pieces of these scans, rescaled in brightness, with my results drawn on top.

I made this as a learning project with guidance from an AI assistant (Claude), which wrote much of the code, including the U-Net and the data loading. I ran the experiments and worked through the method step by step.

**Bisma Hashmi**, BS Information Technology, Bahauddin Zakariya University, Multan
