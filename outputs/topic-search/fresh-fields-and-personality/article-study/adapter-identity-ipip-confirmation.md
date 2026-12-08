<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Independent Sample IPIP‑50

We test transfer between Big Five forms with greater precision. All responses were obtained in a single session. Fixed according to the published codebook before analyzing the response table and viewing numerical results for Twin/HEXACO on held-out participants. We use users who consented to the research, provided all 50 responses on a 1–5 scale, with one record per network address (`IPC=1`). This filter follows the codebook recommendation and excludes some participants from shared networks. [Source and collection conditions](https://openpsychometrics.org/_rawdata/)

We randomly examine 2.5% of rows from the full archive, then shuffle the resulting set. The first 2,000 people go to training the general adapter, the next 1,600 to evaluation with three comparison variants. We use only responses and the `IPC` filter. Date, demographics, location, and technical data are absent from the model.

Target scale C, two non-overlapping histories E+A and ES+O. The sign determines the official key. Qwen3‑0.6B, SmolLM2‑135M, pooled, ridge, and ridge on histograms are run with the same settings as on Twin. The primary metric for Qwen is the centered assignment gain over shuffling. For separate confirmation, we require positive estimates in both histories and a lower bound of the 95% CI above zero. The model is also compared by absolute MSE. [IPIP Key](https://ipip.ori.org/newBigFive5broadKey.htm) · [Experiment Recipe](adapter-identity-confirmation.md)

## Second Sample

After the first IPIP and the metric transferability test, we use the next 3,600 records from the same random permutation. The training and evaluation record sets of the two runs do not overlap. The first 2,000 new records go to training, 1,600 to evaluation. We compare Qwen3‑0.6B and Qwen2.5‑1.5B‑Instruct with the same recipe and the same primary criterion. Along with the original metric, comparison of rank profiles and a paired interval of MSE difference are planned. This is a new test in the same IPIP population. On already used participants from 100NP, the larger model undergoes additional comparison with the same criterion without the status of a new replication. [Qwen2.5 Revision](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306)

The public file without a person identifier allows excluding repeated use of a row. The `IPC=1` filter limits repeats from one address, but identifying a repeated questionnaire from a different address using this file is impossible.
