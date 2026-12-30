# Proposed new Zotero references (for owner approval)

Task 3.2 of the change `fundamentals-of-ai-tutorial` (design D6). **Not approved yet.** Nothing has been added to
Zotero; items are added with PDFs only after approval (task 3.3), through the desktop connector.

**How the library was checked (2026-11-30).** The Zotero desktop app was not running, so the Zotero MCP tools
(`zotero_search_items`, `zotero_search_by_citation_key`) refused every call ("connection refused"). The check was
therefore made on a read-only copy of `~/Zotero/zotero.sqlite` (with its WAL), by title substring over all
non-deleted items, and against `references/references.bib`. Titles, authors and years of every arXiv paper below were
read from the arXiv API (`export.arxiv.org`) on the same day, not written from memory. Re-run the key lookups with
`zotero_search_by_citation_key` once Zotero is open, before task 3.3.

**Tags** follow the library's convention: the broad tag `Artificial Intelligence` plus existing subfield tags only
(`Large Language Models`, `Deep Learning`, `Transformers`, `Diffusion Models`, `Vision Language Models`,
`Computer Vision`, `Reinforcement Learning`, `Agents`, `Optimization`, `Distributed Computing`, `Systems`,
`Natural Language Processing`, `Survey`, `Evaluation Framework`). The System Design papers used the same pattern
(for example vLLM: `Artificial Intelligence, Computer Science`; Orca: `Artificial Intelligence, Large Language
Models, Systems`).

**Collection:** every paper goes in **Publications** (`KNJQ9QU6`), where the other tutorials' papers are (for example
`lamport1978time`, `brunton2016discovering`, `kwonEfficientMemoryManagement2023`, `vaswani2017attention`). Books go in
Textbooks (`7Z4QBDRL`); none is proposed here.

**PDFs:** all arXiv papers have an open PDF at `https://arxiv.org/pdf/<id>`. Save as "Author et al. - Year -
Title.pdf". Each new paper also gets a bib entry in `references/references.bib` with `zotero` and `zoteropdf`, and a
`tutorial-reading-note` child note when its chapter is written.

## 1. D6 primary papers against the library

40 papers are named in D6. **13 are in the library** (7 with a PDF, 6 without), and **27 are missing**.

| D6 paper | In Zotero | Item key | Citation key | PDF | Bib entry | Action |
|---|---|---|---|---|---|---|
| Transformer (Vaswani et al. 2017) | yes | XV8RHDPN | `vaswani2017attention` | yes | yes | none |
| RoPE (Su et al.) | **no** | | | | | §2, item 1 |
| GQA (Ainslie et al.) | **no** | | | | | §2, item 2 |
| Mixture of Experts (Shazeer et al. 2017) | **no** | | | | | §2, item 3 |
| Mamba (Gu & Dao) | **no** | | | | | §2, item 4 |
| Kaplan scaling laws | **no** | | | | | §2, item 5 |
| Chinchilla (Hoffmann et al.) | **no** | | | | | §2, item 6 |
| FlashAttention | **no** | | | | | §2, item 7 |
| Megatron-LM | **no** | | | | | §2, item 8 |
| ZeRO | **no** | | | | | §2, item 9 |
| LLM.int8 | **no** | | | | | §2, item 10 |
| GPTQ | **no** | | | | | §2, item 11 |
| AWQ | **no** | | | | | §2, item 12 |
| SmoothQuant | **no** | | | | | §2, item 13 |
| LoRA | **no** | | | | | §2, item 14 |
| QLoRA | **no** | | | | | §2, item 15 |
| InstructGPT (Ouyang et al.) | yes | 4ZWGRZJR | `instructgpt2022` | **no** | **no** | §3 |
| DPO (Rafailov et al.) | yes | DMGIXVNP | `dpo2023` | **no** | **no** | §3 |
| GRPO (Shao et al., DeepSeekMath) | yes | WJNYSPNV | `DeepseekmathPushingLimits2024` | **no** | **no** | §3 |
| Chain of thought (Wei et al.) | **no** | | | | | §2, item 16 |
| Self-consistency (Wang et al.) | **no** | | | | | §2, item 17 |
| DDPM | **no** | | | | | §2, item 18 |
| Score SDE | **no** | | | | | §2, item 19 |
| DDIM | **no** | | | | | §2, item 20 |
| Classifier-free guidance | **no** | | | | | §2, item 21 |
| Latent diffusion | **no** | | | | | §2, item 22 |
| Flow matching | **no** | | | | | §2, item 23 |
| DiT | **no** | | | | | §2, item 24 |
| ViT | **no** | | | | | §2, item 25 |
| CLIP | **no** | | | | | §2, item 26 |
| LLaVA | **no** | | | | | §2, item 27 |
| vLLM / PagedAttention (Kwon et al.) | yes | GB6EBSTV | `kwonEfficientMemoryManagement2023` | yes | yes | none |
| Orca (Yu et al.) | yes | TBCXJC8K | `yuOrcaDistributedServing2022` | yes | yes | none |
| Speculative decoding (Leviathan et al.) | yes | U8Y7LPBR | `leviathanFastInferenceTransformers2022` | yes | yes | none |
| RAG (Lewis et al.) | yes | X7RSQIJ6 | `lewisRetrievalAugmentedGenerationKnowledgeIntensive2020` | yes | yes | none |
| HNSW (Malkov & Yashunin) | yes | N4K5TQCL | `malkovEfficientRobustApproximate2016` | yes | yes | none |
| FAISS (Johnson et al.) | yes | CS7QV4NI | `johnsonBillionscaleSimilaritySearch2017` | yes | yes | none |
| ReAct (Yao et al.) | yes | CDJN7T8X | `react2023` | **no** | yes (no `zoteropdf`) | §3 |
| Reflexion (Shinn et al.) | yes | XIFKKGRH | `reflexion2023` | **no** | yes (no `zoteropdf`) | §3 |
| Toolformer (Schick et al.) | yes | 3FJVC65X | `toolformer2023` | **no** | yes (no `zoteropdf`) | §3 |

D6 says only "Mixture of Experts"; the primary paper proposed for it is Shazeer et al. 2017, with Switch Transformers
and Mixtral as additions (A6, A7). For speculative decoding, Chen et al. 2023 (A23) is proposed beside Leviathan et
al., since both papers introduced the method at the same time.

## 2. D6 papers missing from the library (27)

Collection for all: Publications. "Section" is the coverage record's chapter and section
(`openspec/coverage/fundamentals-of-ai.md`).

| # | Work | PDF source | Tags | Collection | Section |
|---|---|---|---|---|---|
| 1 | Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu, "RoFormer: Enhanced Transformer with Rotary Position Embedding", Neurocomputing 568:127063, 2024; doi:10.1016/j.neucom.2023.127063 | arXiv:2104.09864, https://arxiv.org/pdf/2104.09864 | Artificial Intelligence, Large Language Models, Transformers | Publications | modern-architectures §3 |
| 2 | Joshua Ainslie, James Lee-Thorp, Michiel de Jong, Yury Zemlyanskiy, Federico Lebrón, Sumit Sanghai, "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints", EMNLP 2023 | arXiv:2305.13245, https://arxiv.org/pdf/2305.13245 | Artificial Intelligence, Large Language Models, Transformers | Publications | modern-architectures §4; inference-and-decoding §2 |
| 3 | Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, Jeff Dean, "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer", ICLR 2017 | arXiv:1701.06538, https://arxiv.org/pdf/1701.06538 | Artificial Intelligence, Deep Learning, Transformers | Publications | modern-architectures §5 |
| 4 | Albert Gu, Tri Dao, "Mamba: Linear-Time Sequence Modeling with Selective State Spaces", COLM 2024 (arXiv 2023) | arXiv:2312.00752, https://arxiv.org/pdf/2312.00752 | Artificial Intelligence, Deep Learning, Large Language Models | Publications | modern-architectures §6 |
| 5 | Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B. Brown, Benjamin Chess, Rewon Child, et al. (10 authors), "Scaling Laws for Neural Language Models", arXiv preprint, 2020 | arXiv:2001.08361, https://arxiv.org/pdf/2001.08361 | Artificial Intelligence, Large Language Models | Publications | pretraining-and-scaling §6; hardware-and-parallelism §2 |
| 6 | Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Rutherford, et al. (22 authors), "Training Compute-Optimal Large Language Models", NeurIPS 2022 | arXiv:2203.15556, https://arxiv.org/pdf/2203.15556 | Artificial Intelligence, Large Language Models | Publications | pretraining-and-scaling §6 |
| 7 | Tri Dao, Daniel Y. Fu, Stefano Ermon, Atri Rudra, Christopher Ré, "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", NeurIPS 2022 | arXiv:2205.14135, https://arxiv.org/pdf/2205.14135 | Artificial Intelligence, Deep Learning, Transformers, Systems | Publications | hardware-and-parallelism §3 |
| 8 | Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, Bryan Catanzaro, "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism", arXiv preprint, 2019 | arXiv:1909.08053, https://arxiv.org/pdf/1909.08053 | Artificial Intelligence, Large Language Models, Distributed Computing | Publications | hardware-and-parallelism §7 |
| 9 | Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, Yuxiong He, "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models", SC20 (International Conference for High Performance Computing, Networking, Storage and Analysis), 2020 | arXiv:1910.02054, https://arxiv.org/pdf/1910.02054 | Artificial Intelligence, Deep Learning, Distributed Computing | Publications | hardware-and-parallelism §6 |
| 10 | Tim Dettmers, Mike Lewis, Younes Belkada, Luke Zettlemoyer, "LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale", NeurIPS 2022 | arXiv:2208.07339, https://arxiv.org/pdf/2208.07339 | Artificial Intelligence, Large Language Models | Publications | quantization-and-compression §3 |
| 11 | Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh, "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers", ICLR 2023 | arXiv:2210.17323, https://arxiv.org/pdf/2210.17323 | Artificial Intelligence, Large Language Models | Publications | quantization-and-compression §4 |
| 12 | Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Wei-Ming Chen, Wei-Chen Wang, et al. (10 authors), "AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration", MLSys 2024 | arXiv:2306.00978, https://arxiv.org/pdf/2306.00978 | Artificial Intelligence, Large Language Models | Publications | quantization-and-compression §4 |
| 13 | Guangxuan Xiao, Ji Lin, Mickael Seznec, Hao Wu, Julien Demouth, Song Han, "SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models", ICML 2023 | arXiv:2211.10438, https://arxiv.org/pdf/2211.10438 | Artificial Intelligence, Large Language Models | Publications | quantization-and-compression §3 |
| 14 | Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen, "LoRA: Low-Rank Adaptation of Large Language Models", ICLR 2022 | arXiv:2106.09685, https://arxiv.org/pdf/2106.09685 | Artificial Intelligence, Large Language Models | Publications | fine-tuning §4 |
| 15 | Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, Luke Zettlemoyer, "QLoRA: Efficient Finetuning of Quantized LLMs", NeurIPS 2023 | arXiv:2305.14314, https://arxiv.org/pdf/2305.14314 | Artificial Intelligence, Large Language Models | Publications | fine-tuning §5; quantization-and-compression §1 (NF4) |
| 16 | Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, et al. (9 authors), "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", NeurIPS 2022 | arXiv:2201.11903, https://arxiv.org/pdf/2201.11903 | Artificial Intelligence, Large Language Models | Publications | reasoning-and-test-time-compute §1 |
| 17 | Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, Sharan Narang, Aakanksha Chowdhery, Denny Zhou, "Self-Consistency Improves Chain of Thought Reasoning in Language Models", ICLR 2023 | arXiv:2203.11171, https://arxiv.org/pdf/2203.11171 | Artificial Intelligence, Large Language Models | Publications | reasoning-and-test-time-compute §2 |
| 18 | Jonathan Ho, Ajay Jain, Pieter Abbeel, "Denoising Diffusion Probabilistic Models", NeurIPS 2020 | arXiv:2006.11239, https://arxiv.org/pdf/2006.11239 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §1 |
| 19 | Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma, Abhishek Kumar, Stefano Ermon, Ben Poole, "Score-Based Generative Modeling through Stochastic Differential Equations", ICLR 2021 | arXiv:2011.13456, https://arxiv.org/pdf/2011.13456 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §2 |
| 20 | Jiaming Song, Chenlin Meng, Stefano Ermon, "Denoising Diffusion Implicit Models", ICLR 2021 | arXiv:2010.02502, https://arxiv.org/pdf/2010.02502 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §3 |
| 21 | Jonathan Ho, Tim Salimans, "Classifier-Free Diffusion Guidance", NeurIPS 2021 Workshop on Deep Generative Models (arXiv 2022) | arXiv:2207.12598, https://arxiv.org/pdf/2207.12598 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §4 |
| 22 | Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, Björn Ommer, "High-Resolution Image Synthesis with Latent Diffusion Models", CVPR 2022 | arXiv:2112.10752, https://arxiv.org/pdf/2112.10752 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §5 |
| 23 | Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, Matt Le, "Flow Matching for Generative Modeling", ICLR 2023 | arXiv:2210.02747, https://arxiv.org/pdf/2210.02747 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | diffusion-and-flow-models §6 |
| 24 | William Peebles, Saining Xie, "Scalable Diffusion Models with Transformers", ICCV 2023 | arXiv:2212.09748, https://arxiv.org/pdf/2212.09748 | Artificial Intelligence, Deep Learning, Diffusion Models, Transformers | Publications | diffusion-and-flow-models §7 |
| 25 | Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, et al. (12 authors), "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale", ICLR 2021 | arXiv:2010.11929, https://arxiv.org/pdf/2010.11929 | Artificial Intelligence, Deep Learning, Computer Vision, Transformers | Publications | vision-language-models §1 |
| 26 | Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, et al. (12 authors), "Learning Transferable Visual Models From Natural Language Supervision", ICML 2021 | arXiv:2103.00020, https://arxiv.org/pdf/2103.00020 | Artificial Intelligence, Deep Learning, Computer Vision, Vision Language Models | Publications | vision-language-models §2; retrieval-and-memory §1 |
| 27 | Haotian Liu, Chunyuan Li, Qingyang Wu, Yong Jae Lee, "Visual Instruction Tuning", NeurIPS 2023 | arXiv:2304.08485, https://arxiv.org/pdf/2304.08485 | Artificial Intelligence, Vision Language Models, Large Language Models | Publications | vision-language-models §3 |

## 3. D6 papers in the library without a PDF (6)

These are in Zotero but have no PDF attachment, so no section can cite them with a page locator until one is
attached. Proposed: attach the arXiv PDF through the desktop connector, and add a bib entry (or the `zoteropdf`
field) to `references/references.bib`.

| Item key | Citation key | Paper | Open PDF | Bib change |
|---|---|---|---|---|
| 4ZWGRZJR | `instructgpt2022` | Ouyang et al., "Training language models to follow instructions with human feedback", NeurIPS 2022 | https://arxiv.org/pdf/2203.02155 | add entry |
| DMGIXVNP | `dpo2023` | Rafailov et al., "Direct Preference Optimization: Your Language Model is Secretly a Reward Model", NeurIPS 2023 | https://arxiv.org/pdf/2305.18290 | add entry |
| WJNYSPNV | `DeepseekmathPushingLimits2024` | Shao et al., "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models", arXiv 2024 (introduces GRPO) | https://arxiv.org/pdf/2402.03300 | add entry |
| CDJN7T8X | `react2023` | Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", ICLR 2023 | https://arxiv.org/pdf/2210.03629 | add `zoteropdf` |
| XIFKKGRH | `reflexion2023` | Shinn et al., "Reflexion: Language Agents with Verbal Reinforcement Learning", NeurIPS 2023 | https://arxiv.org/pdf/2303.11366 | add `zoteropdf` |
| 3FJVC65X | `toolformer2023` | Schick et al., "Toolformer: Language Models Can Teach Themselves to Use Tools", NeurIPS 2023 | https://arxiv.org/pdf/2302.04761 | add `zoteropdf` |

## 4. Additions: primary papers the coverage mapping needs that D6 does not list

**Marked as additions.** Each is the primary source of a section in the coverage record's section plans, or of a
statement that a section proves. Priority **A**: the section's main primary source, or a result to be stated and
proved. Priority **B**: a supporting source; the section can be written without it. 79 arXiv papers and 4 papers with
other open PDFs are proposed (A1-A83).

Already in the library, so not proposed again, but used by the mapping:

| Item key | Citation key | Paper | PDF | Bib entry | Used in |
|---|---|---|---|---|---|
| 332SZHL9 | `popeEfficientlyScalingTransformer2022` | Pope et al., "Efficiently Scaling Transformer Inference", MLSys 2023 | yes | yes | inference-and-decoding §1-2; hardware-and-parallelism §2 |
| QGC46HC5 | `deepseekr1` | DeepSeek-AI, "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", Nature 645, 2025 (arXiv:2501.12948) | **no** | **no** | reasoning-and-test-time-compute §5 |
| UAV5WP73 | `cobbeTrainingVerifiersSolve2021` | Cobbe et al., "Training Verifiers to Solve Math Word Problems", arXiv 2021 (arXiv:2110.14168) | **no** | **no** | reasoning-and-test-time-compute §3-4 |
| 9JHSJUS3 | `star2022` | Zelikman et al., "STaR: Bootstrapping Reasoning with Reasoning", NeurIPS 2022 | **no** | **no** | reasoning-and-test-time-compute §5 |
| MDWRLQC4 | `shojaeeIllusionThinkingUnderstanding2025` | Shojaee et al., "The Illusion of Thinking", 2025 | yes | **no** | reasoning-and-test-time-compute §6 |
| J6FBAB3J | `memgpt2023` | Packer et al., "MemGPT: Towards LLMs as Operating Systems", arXiv 2023 (arXiv:2310.08560) | **no** | **no** | retrieval-and-memory §6 |
| 6AAHJR78 | `generativeagents2023` | Park et al., "Generative Agents: Interactive Simulacra of Human Behavior", UIST 2023 (arXiv:2304.03442) | **no** | **no** | retrieval-and-memory §6; agents §4 |

Proposed: attach the open arXiv PDFs of the five items without one (as in §3) and add their bib entries.

### modern-architectures

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A1 | Noam Shazeer, "Fast Transformer Decoding: One Write-Head is All You Need", arXiv preprint, 2019 | arXiv:1911.02150, https://arxiv.org/pdf/1911.02150 | Artificial Intelligence, Large Language Models, Transformers | Publications | §4 (MQA), inference-and-decoding §2 | A |
| A2 | Ruibin Xiong, Yunchang Yang, Di He, Kai Zheng, Shuxin Zheng, Chen Xing, et al. (10 authors), "On Layer Normalization in the Transformer Architecture", ICML 2020 | arXiv:2002.04745, https://arxiv.org/pdf/2002.04745 | Artificial Intelligence, Deep Learning, Transformers | Publications | §2 (pre-LN vs post-LN) | A |
| A3 | Biao Zhang, Rico Sennrich, "Root Mean Square Layer Normalization", NeurIPS 2019 | arXiv:1910.07467, https://arxiv.org/pdf/1910.07467 | Artificial Intelligence, Deep Learning | Publications | §2 (RMSNorm) | A |
| A4 | Noam Shazeer, "GLU Variants Improve Transformer", arXiv preprint, 2020 | arXiv:2002.05202, https://arxiv.org/pdf/2002.05202 | Artificial Intelligence, Deep Learning, Transformers | Publications | §2 (SwiGLU feed-forward) | A |
| A5 | Ofir Press, Noah A. Smith, Mike Lewis, "Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation", ICLR 2022 | arXiv:2108.12409, https://arxiv.org/pdf/2108.12409 | Artificial Intelligence, Large Language Models, Transformers | Publications | §3, §7 (ALiBi, extrapolation) | A |
| A6 | William Fedus, Barret Zoph, Noam Shazeer, "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity", JMLR 23(120):1-39, 2022 | arXiv:2101.03961, https://arxiv.org/pdf/2101.03961 | Artificial Intelligence, Deep Learning, Large Language Models | Publications | §5 (top-1 routing, load-balancing loss) | A |
| A7 | Albert Q. Jiang, Alexandre Sablayrolles, Antoine Roux, Arthur Mensch, Blanche Savary, Chris Bamford, et al. (26 authors), "Mixtral of Experts", arXiv preprint, 2024 | arXiv:2401.04088, https://arxiv.org/pdf/2401.04088 | Artificial Intelligence, Large Language Models | Publications | §5 (an open sparse MoE) | B |
| A8 | Albert Gu, Karan Goel, Christopher Ré, "Efficiently Modeling Long Sequences with Structured State Spaces", ICLR 2022 | arXiv:2111.00396, https://arxiv.org/pdf/2111.00396 | Artificial Intelligence, Deep Learning | Publications | §6 (structured state spaces) | A |
| A9 | Iz Beltagy, Matthew E. Peters, Arman Cohan, "Longformer: The Long-Document Transformer", arXiv preprint, 2020 | arXiv:2004.05150, https://arxiv.org/pdf/2004.05150 | Artificial Intelligence, Large Language Models, Transformers | Publications | §4 (sliding-window attention) | B |
| A10 | Shouyuan Chen, Sherman Wong, Liangjian Chen, Yuandong Tian, "Extending Context Window of Large Language Models via Positional Interpolation", arXiv preprint, 2023 | arXiv:2306.15595, https://arxiv.org/pdf/2306.15595 | Artificial Intelligence, Large Language Models | Publications | §7 (position interpolation) | A |

### pretraining-and-scaling

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A11 | Rico Sennrich, Barry Haddow, Alexandra Birch, "Neural Machine Translation of Rare Words with Subword Units", ACL 2016; doi:10.18653/v1/P16-1162 | arXiv:1508.07909, https://arxiv.org/pdf/1508.07909 | Artificial Intelligence, Natural Language Processing | Publications | §1 (BPE) | A |
| A12 | Katherine Lee, Daphne Ippolito, Andrew Nystrom, Chiyuan Zhang, Douglas Eck, Chris Callison-Burch, Nicholas Carlini, "Deduplicating Training Data Makes Language Models Better", ACL 2022 | arXiv:2107.06499, https://arxiv.org/pdf/2107.06499 | Artificial Intelligence, Large Language Models | Publications | §2 (deduplication) | A |
| A13 | Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, et al. (31 authors), "Language Models are Few-Shot Learners", NeurIPS 2020 | arXiv:2005.14165, https://arxiv.org/pdf/2005.14165 | Artificial Intelligence, Large Language Models | Publications | §3; fine-tuning §1 (in-context learning) | A |
| A14 | Ilya Loshchilov, Frank Hutter, "Decoupled Weight Decay Regularization", ICLR 2019 | arXiv:1711.05101, https://arxiv.org/pdf/1711.05101 | Artificial Intelligence, Deep Learning, Optimization | Publications | §4 (AdamW) | A |
| A15 | Paulius Micikevicius, Sharan Narang, Jonah Alben, Gregory Diamos, Erich Elsen, David Garcia, et al. (11 authors), "Mixed Precision Training", ICLR 2018 | arXiv:1710.03740, https://arxiv.org/pdf/1710.03740 | Artificial Intelligence, Deep Learning | Publications | §5 (loss scaling, mixed precision) | A |

### hardware-and-parallelism

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A16 | Tianqi Chen, Bing Xu, Chiyuan Zhang, Carlos Guestrin, "Training Deep Nets with Sublinear Memory Cost", arXiv preprint, 2016 | arXiv:1604.06174, https://arxiv.org/pdf/1604.06174 | Artificial Intelligence, Deep Learning, Systems | Publications | §4 (activation checkpointing) | A |
| A17 | Yanping Huang, Youlong Cheng, Ankur Bapna, Orhan Firat, Mia Xu Chen, Dehao Chen, et al. (11 authors), "GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism", NeurIPS 2019 | arXiv:1811.06965, https://arxiv.org/pdf/1811.06965 | Artificial Intelligence, Deep Learning, Distributed Computing | Publications | §7 (pipeline parallelism, bubble) | A |
| A18 | Deepak Narayanan, Mohammad Shoeybi, Jared Casper, Patrick LeGresley, Mostofa Patwary, Vijay Anand Korthikanti, et al. (12 authors), "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM", SC21, 2021 | arXiv:2104.04473, https://arxiv.org/pdf/2104.04473 | Artificial Intelligence, Large Language Models, Distributed Computing | Publications | §7 (3D parallelism, interleaved schedule) | A |
| A19 | Vijay Korthikanti, Jared Casper, Sangkug Lym, Lawrence McAfee, Michael Andersch, Mohammad Shoeybi, Bryan Catanzaro, "Reducing Activation Recomputation in Large Transformer Models", MLSys 2023 | arXiv:2205.05198, https://arxiv.org/pdf/2205.05198 | Artificial Intelligence, Large Language Models, Distributed Computing | Publications | §2 (activation memory), §7 (sequence parallelism) | A |
| A20 | Yanli Zhao, Andrew Gu, Rohan Varma, Liang Luo, Chien-Chin Huang, Min Xu, et al. (18 authors), "PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel", PVLDB 16(12), 2023 | arXiv:2304.11277, https://arxiv.org/pdf/2304.11277 | Artificial Intelligence, Deep Learning, Distributed Computing | Publications | §6 (FSDP) | B |

### inference-and-decoding

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A21 | Ari Holtzman, Jan Buys, Li Du, Maxwell Forbes, Yejin Choi, "The Curious Case of Neural Text Degeneration", ICLR 2020 | arXiv:1904.09751, https://arxiv.org/pdf/1904.09751 | Artificial Intelligence, Natural Language Processing, Large Language Models | Publications | §3 (nucleus sampling) | A |
| A22 | Brandon T. Willard, Rémi Louf, "Efficient Guided Generation for Large Language Models", arXiv preprint, 2023 | arXiv:2307.09702, https://arxiv.org/pdf/2307.09702 | Artificial Intelligence, Large Language Models | Publications | §4 (FSM-guided decoding) | A |
| A23 | Charlie Chen, Sebastian Borgeaud, Geoffrey Irving, Jean-Baptiste Lespiau, Laurent Sifre, John Jumper, "Accelerating Large Language Model Decoding with Speculative Sampling", arXiv preprint, 2023 | arXiv:2302.01318, https://arxiv.org/pdf/2302.01318 | Artificial Intelligence, Large Language Models | Publications | §6 (speculative sampling, with Leviathan et al.) | A |

### quantization-and-compression

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A24 | Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, Dmitry Kalenichenko, "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference", CVPR 2018 | arXiv:1712.05877, https://arxiv.org/pdf/1712.05877 | Artificial Intelligence, Deep Learning | Publications | §2 (affine quantization), §5 (QAT) | A |
| A25 | Markus Nagel, Marios Fournarakis, Rana Ali Amjad, Yelysei Bondarenko, Mart van Baalen, Tijmen Blankevoort, "A White Paper on Neural Network Quantization", arXiv preprint, 2021 | arXiv:2106.08295, https://arxiv.org/pdf/2106.08295 | Artificial Intelligence, Deep Learning | Publications | §2, §5 (survey of PTQ and QAT) | A |
| A26 | Paulius Micikevicius, Dusan Stosic, Neil Burgess, Marius Cornea, Pradeep Dubey, Richard Grisenthwaite, et al. (15 authors), "FP8 Formats for Deep Learning", arXiv preprint, 2022 | arXiv:2209.05433, https://arxiv.org/pdf/2209.05433 | Artificial Intelligence, Deep Learning | Publications | §1 (FP8 E4M3/E5M2) | B |
| A27 | Song Han, Huizi Mao, William J. Dally, "Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding", ICLR 2016 | arXiv:1510.00149, https://arxiv.org/pdf/1510.00149 | Artificial Intelligence, Deep Learning | Publications | §6 (magnitude pruning) | A |
| A28 | Elias Frantar, Dan Alistarh, "SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot", ICML 2023 | arXiv:2301.00774, https://arxiv.org/pdf/2301.00774 | Artificial Intelligence, Large Language Models | Publications | §6 (one-shot pruning of LLMs) | B |
| A29 | Geoffrey Hinton, Oriol Vinyals, Jeff Dean, "Distilling the Knowledge in a Neural Network", NIPS 2014 Deep Learning Workshop (arXiv 2015) | arXiv:1503.02531, https://arxiv.org/pdf/1503.02531 | Artificial Intelligence, Deep Learning | Publications | §7 (distillation) | A |

### fine-tuning

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A30 | Johannes von Oswald, Eyvind Niklasson, Ettore Randazzo, João Sacramento, Alexander Mordvintsev, Andrey Zhmoginov, Max Vladymyrov, "Transformers learn in-context by gradient descent", ICML 2023 | arXiv:2212.07677, https://arxiv.org/pdf/2212.07677 | Artificial Intelligence, Large Language Models, Transformers | Publications | §1 (in-context learning as gradient descent: a statement with proof) | A |
| A31 | Shivam Garg, Dimitris Tsipras, Percy Liang, Gregory Valiant, "What Can Transformers Learn In-Context? A Case Study of Simple Function Classes", NeurIPS 2022 | arXiv:2208.01066, https://arxiv.org/pdf/2208.01066 | Artificial Intelligence, Large Language Models, Transformers | Publications | §1 (in-context learning of function classes) | B |
| A32 | James Kirkpatrick, Razvan Pascanu, Neil Rabinowitz, Joel Veness, Guillaume Desjardins, Andrei A. Rusu, et al. (14 authors), "Overcoming catastrophic forgetting in neural networks", PNAS 114(13):3521-3526, 2017; doi:10.1073/pnas.1611835114 | arXiv:1612.00796, https://arxiv.org/pdf/1612.00796 | Artificial Intelligence, Deep Learning | Publications | §2 (catastrophic forgetting, EWC) | A |
| A33 | Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna Morrone, Quentin de Laroussilhe, Andrea Gesmundo, Mona Attariyan, Sylvain Gelly, "Parameter-Efficient Transfer Learning for NLP", ICML 2019 | arXiv:1902.00751, https://arxiv.org/pdf/1902.00751 | Artificial Intelligence, Natural Language Processing, Deep Learning | Publications | §3 (adapters) | A |
| A34 | Xiang Lisa Li, Percy Liang, "Prefix-Tuning: Optimizing Continuous Prompts for Generation", ACL-IJCNLP 2021 | arXiv:2101.00190, https://arxiv.org/pdf/2101.00190 | Artificial Intelligence, Natural Language Processing, Large Language Models | Publications | §3 (prefix tuning) | A |
| A35 | Brian Lester, Rami Al-Rfou, Noah Constant, "The Power of Scale for Parameter-Efficient Prompt Tuning", EMNLP 2021 | arXiv:2104.08691, https://arxiv.org/pdf/2104.08691 | Artificial Intelligence, Natural Language Processing, Large Language Models | Publications | §3 (prompt tuning) | A |
| A36 | Shih-Yang Liu, Chien-Yi Wang, Hongxu Yin, Pavlo Molchanov, Yu-Chiang Frank Wang, Kwang-Ting Cheng, Min-Hung Chen, "DoRA: Weight-Decomposed Low-Rank Adaptation", ICML 2024 | arXiv:2402.09353, https://arxiv.org/pdf/2402.09353 | Artificial Intelligence, Large Language Models | Publications | §4 (a LoRA variant) | B |
| A37 | Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig Schmidt, Hannaneh Hajishirzi, Ali Farhadi, "Editing Models with Task Arithmetic", ICLR 2023 | arXiv:2212.04089, https://arxiv.org/pdf/2212.04089 | Artificial Intelligence, Deep Learning | Publications | §6 (task arithmetic) | A |
| A38 | Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, Mohit Bansal, "TIES-Merging: Resolving Interference When Merging Models", NeurIPS 2023 | arXiv:2306.01708, https://arxiv.org/pdf/2306.01708 | Artificial Intelligence, Deep Learning | Publications | §6 (TIES merging) | B |

### post-training-and-alignment

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A39 | Jason Wei, Maarten Bosma, Vincent Y. Zhao, Kelvin Guu, Adams Wei Yu, Brian Lester, et al. (9 authors), "Finetuned Language Models Are Zero-Shot Learners", ICLR 2022 | arXiv:2109.01652, https://arxiv.org/pdf/2109.01652 | Artificial Intelligence, Large Language Models | Publications | §1 (instruction tuning) | A |
| A40 | Paul Christiano, Jan Leike, Tom B. Brown, Miljan Martic, Shane Legg, Dario Amodei, "Deep reinforcement learning from human preferences", NeurIPS 2017 | arXiv:1706.03741, https://arxiv.org/pdf/1706.03741 | Artificial Intelligence, Reinforcement Learning | Publications | §2-§3 (learning a reward from preferences) | A |
| A41 | Nisan Stiennon, Long Ouyang, Jeff Wu, Daniel M. Ziegler, Ryan Lowe, Chelsea Voss, et al. (9 authors), "Learning to summarize from human feedback", NeurIPS 2020 | arXiv:2009.01325, https://arxiv.org/pdf/2009.01325 | Artificial Intelligence, Large Language Models, Reinforcement Learning | Publications | §2-§3 (RLHF with a KL penalty) | A |
| A42 | Leo Gao, John Schulman, Jacob Hilton, "Scaling Laws for Reward Model Overoptimization", ICML 2023 | arXiv:2210.10760, https://arxiv.org/pdf/2210.10760 | Artificial Intelligence, Large Language Models, Reinforcement Learning | Publications | §2 (reward over-optimization) | B |
| A43 | Mohammad Gheshlaghi Azar, Mark Rowland, Bilal Piot, Daniel Guo, Daniele Calandriello, Michal Valko, Rémi Munos, "A General Theoretical Paradigm to Understand Learning from Human Preferences", AISTATS 2024 | arXiv:2310.12036, https://arxiv.org/pdf/2310.12036 | Artificial Intelligence, Large Language Models | Publications | §4 (IPO, a DPO relative) | B |
| A44 | Yuntao Bai, Saurav Kadavath, Sandipan Kundu, Amanda Askell, Jackson Kernion, Andy Jones, et al. (51 authors), "Constitutional AI: Harmlessness from AI Feedback", arXiv preprint, 2022 | arXiv:2212.08073, https://arxiv.org/pdf/2212.08073 | Artificial Intelligence, Large Language Models | Publications | §5 (constitutional AI) | A |
| A45 | Harrison Lee, Samrat Phatale, Hassan Mansoor, Thomas Mesnard, Johan Ferret, Kellie Lu, et al. (11 authors), "RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback", ICML 2024 | arXiv:2309.00267, https://arxiv.org/pdf/2309.00267 | Artificial Intelligence, Large Language Models, Reinforcement Learning | Publications | §5 (RLAIF) | B |

### reasoning-and-test-time-compute

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A46 | Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, Karthik Narasimhan, "Tree of Thoughts: Deliberate Problem Solving with Large Language Models", NeurIPS 2023 | arXiv:2305.10601, https://arxiv.org/pdf/2305.10601 | Artificial Intelligence, Large Language Models | Publications | §3 (tree search over thoughts) | A |
| A47 | Jonathan Uesato, Nate Kushman, Ramana Kumar, Francis Song, Noah Siegel, Lisa Wang, et al. (9 authors), "Solving math word problems with process- and outcome-based feedback", arXiv preprint, 2022 | arXiv:2211.14275, https://arxiv.org/pdf/2211.14275 | Artificial Intelligence, Large Language Models, Reinforcement Learning | Publications | §4 (process vs outcome supervision) | A |
| A48 | Hunter Lightman, Vineet Kosaraju, Yura Burda, Harri Edwards, Bowen Baker, Teddy Lee, et al. (10 authors), "Let's Verify Step by Step", ICLR 2024 | arXiv:2305.20050, https://arxiv.org/pdf/2305.20050 | Artificial Intelligence, Large Language Models | Publications | §4 (process reward models) | A |
| A49 | Charlie Snell, Jaehoon Lee, Kelvin Xu, Aviral Kumar, "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", arXiv preprint, 2024 (ICLR 2025) | arXiv:2408.03314, https://arxiv.org/pdf/2408.03314 | Artificial Intelligence, Large Language Models | Publications | §6 (compute-optimal test-time scaling) | A |

### retrieval-and-memory

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A50 | Aaron van den Oord, Yazhe Li, Oriol Vinyals, "Representation Learning with Contrastive Predictive Coding", arXiv preprint, 2018 | arXiv:1807.03748, https://arxiv.org/pdf/1807.03748 | Artificial Intelligence, Deep Learning | Publications | §1 (InfoNCE bound) | A |
| A51 | Nils Reimers, Iryna Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks", EMNLP-IJCNLP 2019 | arXiv:1908.10084, https://arxiv.org/pdf/1908.10084 | Artificial Intelligence, Natural Language Processing | Publications | §1 (sentence embeddings; all-MiniLM lineage) | A |
| A52 | Vladimir Karpukhin, Barlas Oğuz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, Wen-tau Yih, "Dense Passage Retrieval for Open-Domain Question Answering", EMNLP 2020 | arXiv:2004.04906, https://arxiv.org/pdf/2004.04906 | Artificial Intelligence, Natural Language Processing | Publications | §1, §3 (dense retrieval, in-batch negatives) | A |
| A53 | Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, Percy Liang, "Lost in the Middle: How Language Models Use Long Contexts", TACL 12, 2024 | arXiv:2307.03172, https://arxiv.org/pdf/2307.03172 | Artificial Intelligence, Large Language Models | Publications | §5 (long context vs retrieval) | A |

### agents

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A54 | Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, et al. (22 authors), "AgentBench: Evaluating LLMs as Agents", ICLR 2024 | arXiv:2308.03688, https://arxiv.org/pdf/2308.03688 | Artificial Intelligence, Large Language Models, Agents, Evaluation Framework | Publications | §7 (evaluating agents) | A |
| A55 | Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, et al. (14 authors), "AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation", arXiv preprint, 2023 (COLM 2024) | arXiv:2308.08155, https://arxiv.org/pdf/2308.08155 | Artificial Intelligence, Large Language Models, Agents | Publications | §5 (multi-agent conversation) | B |

### vision-language-models

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A56 | Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miech, Iain Barr, Yana Hasson, et al. (27 authors), "Flamingo: a Visual Language Model for Few-Shot Learning", NeurIPS 2022 | arXiv:2204.14198, https://arxiv.org/pdf/2204.14198 | Artificial Intelligence, Vision Language Models | Publications | §3 (gated cross-attention) | A |
| A57 | Junnan Li, Dongxu Li, Silvio Savarese, Steven Hoi, "BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models", ICML 2023 | arXiv:2301.12597, https://arxiv.org/pdf/2301.12597 | Artificial Intelligence, Vision Language Models | Publications | §3 (query-based connector, Q-Former) | A |
| A58 | Andrés Marafioti, Orr Zohar, Miquel Farré, Merve Noyan, Elie Bakouch, Pedro Cuenca, et al. (17 authors), "SmolVLM: Redefining small and efficient multimodal models", arXiv preprint, 2025 | arXiv:2504.05299, https://arxiv.org/pdf/2504.05299 | Artificial Intelligence, Vision Language Models | Publications | §4 (image token budgets; the pinned SmolVLM model) | B |

### diffusion-and-flow-models

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A59 | Yang Song, Stefano Ermon, "Generative Modeling by Estimating Gradients of the Data Distribution", NeurIPS 2019 | arXiv:1907.05600, https://arxiv.org/pdf/1907.05600 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | §2 (noise-conditional score networks, annealed Langevin) | A |
| A60 | Prafulla Dhariwal, Alex Nichol, "Diffusion Models Beat GANs on Image Synthesis", NeurIPS 2021 | arXiv:2105.05233, https://arxiv.org/pdf/2105.05233 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | §4 (classifier guidance) | A |
| A61 | Xingchao Liu, Chengyue Gong, Qiang Liu, "Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow", ICLR 2023 | arXiv:2209.03003, https://arxiv.org/pdf/2209.03003 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | §6 (rectified flow) | B |
| A62 | Lvmin Zhang, Anyi Rao, Maneesh Agrawala, "Adding Conditional Control to Text-to-Image Diffusion Models", ICCV 2023 | arXiv:2302.05543, https://arxiv.org/pdf/2302.05543 | Artificial Intelligence, Diffusion Models, Computer Vision | Publications | §8 (ControlNet; section gap) | B |
| A63 | Nataniel Ruiz, Yuanzhen Li, Varun Jampani, Yael Pritch, Michael Rubinstein, Kfir Aberman, "DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation", CVPR 2023 | arXiv:2208.12242, https://arxiv.org/pdf/2208.12242 | Artificial Intelligence, Diffusion Models, Computer Vision | Publications | §8 (DreamBooth; section gap) | B |
| A64 | Jacob Austin, Daniel D. Johnson, Jonathan Ho, Daniel Tarlow, Rianne van den Berg, "Structured Denoising Diffusion Models in Discrete State-Spaces", NeurIPS 2021 | arXiv:2107.03006, https://arxiv.org/pdf/2107.03006 | Artificial Intelligence, Deep Learning, Diffusion Models | Publications | §9 (discrete diffusion; section gap) | B |

### evaluation

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A65 | Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, et al. (58 authors), "Evaluating Large Language Models Trained on Code", arXiv preprint, 2021 | arXiv:2107.03374, https://arxiv.org/pdf/2107.03374 | Artificial Intelligence, Large Language Models, Evaluation Framework | Publications | §1 (unbiased pass@k estimator) | A |
| A66 | Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, Jacob Steinhardt, "Measuring Massive Multitask Language Understanding", ICLR 2021 | arXiv:2009.03300, https://arxiv.org/pdf/2009.03300 | Artificial Intelligence, Large Language Models, Evaluation Framework | Publications | §2 (MMLU) | A |
| A67 | Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, et al. (50 authors), "Holistic Evaluation of Language Models", TMLR 2023 | arXiv:2211.09110, https://arxiv.org/pdf/2211.09110 | Artificial Intelligence, Large Language Models, Evaluation Framework | Publications | §2, §6 (holistic evaluation) | B |
| A68 | Shahriar Golchin, Mihai Surdeanu, "Time Travel in LLMs: Tracing Data Contamination in Large Language Models", ICLR 2024 | arXiv:2308.08493, https://arxiv.org/pdf/2308.08493 | Artificial Intelligence, Large Language Models, Evaluation Framework | Publications | §2 (contamination) | B |
| A69 | Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, et al. (13 authors), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 Datasets and Benchmarks | arXiv:2306.05685, https://arxiv.org/pdf/2306.05685 | Artificial Intelligence, Large Language Models, Evaluation Framework | Publications | §3 (LLM-as-judge) | A |
| A70 | Chuan Guo, Geoff Pleiss, Yu Sun, Kilian Q. Weinberger, "On Calibration of Modern Neural Networks", ICML 2017 | arXiv:1706.04599, https://arxiv.org/pdf/1706.04599 | Artificial Intelligence, Deep Learning | Publications | §4 (calibration, ECE, temperature scaling) | A |
| A71 | Saurav Kadavath, Tom Conerly, Amanda Askell, Tom Henighan, Dawn Drain, Ethan Perez, et al. (36 authors), "Language Models (Mostly) Know What They Know", arXiv preprint, 2022 | arXiv:2207.05221, https://arxiv.org/pdf/2207.05221 | Artificial Intelligence, Large Language Models | Publications | §4 (LLM calibration) | B |
| A72 | Martin Heusel, Hubert Ramsauer, Thomas Unterthiner, Bernhard Nessler, Sepp Hochreiter, "GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium", NIPS 2017 | arXiv:1706.08500, https://arxiv.org/pdf/1706.08500 | Artificial Intelligence, Deep Learning | Publications | §5 (FID) | A |

### safety-and-interpretability

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A73 | Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, et al. (13 authors), "Survey of Hallucination in Natural Language Generation", ACM Computing Surveys 55(12), 2023; doi:10.1145/3571730 | arXiv:2202.03629, https://arxiv.org/pdf/2202.03629 | Artificial Intelligence, Natural Language Processing, Survey | Publications | §1 (hallucination) | A |
| A74 | Ethan Perez, Saffron Huang, Francis Song, Trevor Cai, Roman Ring, John Aslanides, et al. (9 authors), "Red Teaming Language Models with Language Models", EMNLP 2022 | arXiv:2202.03286, https://arxiv.org/pdf/2202.03286 | Artificial Intelligence, Large Language Models | Publications | §3 (red teaming with LMs) | A |
| A75 | Andy Zou, Zifan Wang, Nicholas Carlini, Milad Nasr, J. Zico Kolter, Matt Fredrikson, "Universal and Transferable Adversarial Attacks on Aligned Language Models", arXiv preprint, 2023 | arXiv:2307.15043, https://arxiv.org/pdf/2307.15043 | Artificial Intelligence, Large Language Models | Publications | §3 (adversarial suffixes) | A |
| A76 | Guillaume Alain, Yoshua Bengio, "Understanding intermediate layers using linear classifier probes", ICLR 2017 Workshop (arXiv 2016) | arXiv:1610.01644, https://arxiv.org/pdf/1610.01644 | Artificial Intelligence, Deep Learning | Publications | §4 (linear probes) | A |
| A77 | Nora Belrose, Igor Ostrovsky, Lev McKinney, Zach Furman, Logan Smith, Danny Halawi, Stella Biderman, Jacob Steinhardt, "Eliciting Latent Predictions from Transformers with the Tuned Lens", arXiv preprint, 2023 | arXiv:2303.08112, https://arxiv.org/pdf/2303.08112 | Artificial Intelligence, Large Language Models | Publications | §4 (tuned lens / logit lens) | B |
| A78 | Catherine Olsson, Nelson Elhage, Neel Nanda, Nicholas Joseph, Nova DasSarma, Tom Henighan, et al. (26 authors), "In-context Learning and Induction Heads", Transformer Circuits Thread, 2022 (arXiv) | arXiv:2209.11895, https://arxiv.org/pdf/2209.11895 | Artificial Intelligence, Large Language Models, Transformers | Publications | §5 (induction heads) | A |
| A79 | Hoagy Cunningham, Aidan Ewart, Logan Riggs, Robert Huben, Lee Sharkey, "Sparse Autoencoders Find Highly Interpretable Features in Language Models", ICLR 2024 | arXiv:2309.08600, https://arxiv.org/pdf/2309.08600 | Artificial Intelligence, Large Language Models | Publications | §6 (sparse autoencoders) | A |

### Additions with an open PDF outside arXiv

| # | Work | PDF source | Tags | Collection | Section | Priority |
|---|---|---|---|---|---|---|
| A80 | Williams, Waterman, Patterson, "Roofline: An Insightful Visual Performance Model for Multicore Architectures", Communications of the ACM 52(4):65-76, 2009; doi:10.1145/1498765.1498785 | Technical report version UCB/EECS-2008-134: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf | Artificial Intelligence, Systems, Hardware Design | Publications | hardware-and-parallelism §1 (roofline model) | A |
| A81 | Hyvärinen, "Estimation of Non-Normalized Statistical Models by Score Matching", JMLR 6:695-709, 2005 | https://jmlr.org/papers/volume6/hyvarinen05a/hyvarinen05a.pdf | Artificial Intelligence, Machine Learning | Publications | diffusion-and-flow-models §2 (score matching, integration by parts) | A |
| A82 | Vincent, "A Connection Between Score Matching and Denoising Autoencoders", Neural Computation 23(7):1661-1674, 2011; doi:10.1162/NECO_a_00142 | Author's technical report: https://www.iro.umontreal.ca/~vincentp/Publications/smdae_techreport.pdf (the journal version is paywalled) | Artificial Intelligence, Deep Learning | Publications | diffusion-and-flow-models §2 (denoising score matching, the result DDPM's loss rests on) | A |
| A83 | Radford, Wu, Child, Luan, Amodei, Sutskever, "Language Models are Unsupervised Multitask Learners", OpenAI technical report, 2019 | https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf | Artificial Intelligence, Large Language Models | Publications | modern-architectures §1; pretraining-and-scaling §1 (GPT-2, the pinned 124M model; byte-level BPE) | B |

All four URLs returned a PDF on 2026-11-30.

### Not papers, but needed

- **Model Context Protocol specification** (agents §6). It is a web specification, not a paper:
  https://modelcontextprotocol.io/specification/2025-06-18. Proposed: a Zotero "Web Page" or "Document" item in
  Repositories (`ALTM4AEG`, where AutoGen's repository `JIKQSK84` is), with a PDF snapshot, tags `Artificial
  Intelligence, Agents`. *AI Agents in Action* (`TGH7NZCX`) ch. 3 is the book source.
- **Huyen, *AI Engineering*** (`C2DA4KIQ`, `huyenAIEngineeringBuilding2024`) is metadata only and has no bib entry.
  If the owner saves a PDF, it can be mapped as a seventh benchmark.

## 5. Summary

- D6 papers: 40. In the library: 13 (7 with PDF; 6 without, §3). Missing: 27 (§2).
- Additions: 83 proposed (A1-A83; 61 priority A, 22 priority B), plus 7 already in the library (5 without a PDF), plus
  the MCP specification.
- Bib entries missing for library items used by the tutorial: `instructgpt2022`, `dpo2023`,
  `DeepseekmathPushingLimits2024`, `deepseekr1`, `cobbeTrainingVerifiersSolve2021`, `star2022`,
  `shojaeeIllusionThinkingUnderstanding2025`, `memgpt2023`, `generativeagents2023`, and the books
  `raschkaBuildLargeLanguage2025`, `sansevieroHandsOnGenerativeAI2025`, `AIAgentsAction`, `croninDecodingLargeLanguage2024`,
  `wangDesigningDeepLearning2023`, `huyenAIEngineeringBuilding2024`.
