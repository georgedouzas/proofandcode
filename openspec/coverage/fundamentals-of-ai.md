# Coverage: Fundamentals of AI

Coverage record for the new Fundamentals of AI tutorial (`fundamentals-of-ai/`), written for task 3.1 of the change
`fundamentals-of-ai-tutorial` (design D6, D7). The tutorial has no pages yet, so this record maps the benchmark tables
of contents to the *proposed* chapter list rather than to written sections. The owner approves the list (task 3.4)
before any page is created.

**Status: approved by the owner on 2026-11-30.** Final list, in reading order: modern-architectures,
pretraining-and-scaling, hardware-and-parallelism, inference-and-decoding, quantization-and-compression, fine-tuning,
post-training-and-alignment, reasoning-and-test-time-compute, retrieval-and-memory, agents, vision-language-models,
diffusion-and-flow-models, evaluation, safety-and-interpretability. Changes to D7, as approved:
- **Split** chapter 13, evaluation-and-safety, into `evaluation` (13) and `safety-and-interpretability` (14). See
  "Proposed chapters".
- No chapter of D7 is proposed for removal, and no other new chapter is proposed. Prompting and in-context learning
  become a section of fine-tuning (a section gap), not a chapter.

Scope (proposal): modern architectures, pretraining and scaling, hardware and parallelism, inference and decoding,
quantization and compression, fine-tuning, post-training and alignment, reasoning, retrieval, agents,
vision-language models, diffusion models and evaluation; every code block through scikit-ai (D4a). Internals live
here; their composition into services lives in System Design chapter 13 (D3). Training or serving models of
production size, and surveys of products, vendors or leaderboards, are out of scope (design, Non-Goals).

**How the statuses are used here.** They follow the Complexity Science and System Design records:
- **mapped** (`slug` §n): the benchmark material falls in a planned section. Each chapter of the list below has a
  section plan, and §n is the proposed order of sections inside the chapter, not a final `sec-` id.
- **linked (FML)** / **linked (maths)**: the material is already stated in Fundamentals of Machine Learning or in
  Fundamentals of Mathematics for Machine Learning. The chapter recalls it by link and does not restate it (D2).
- **section gap**: the material belongs to the subject of a listed chapter but adds a section beyond D7's core
  content. The section is written into the plan below and marked "(gap)".
- **proposed chapter**: no listed chapter contains the material (M4: in scope, and at least two sections of its own
  or a whole chapter in at least two benchmarks). A split of a listed chapter is recorded as a proposal too.
- **out of scope**: the row gives the reason. "System Design" means System Design chapter 13,
  `ml-llm-and-agent-systems`, which owns composition, capacity, cost, rollout and failure (D3).

**How the tables of contents were read (2026-11-30).** The Zotero desktop app was not running, so the Zotero MCP
tools refused every call (`zotero_get_pdf_outline`, `zotero_get_item_metadata`: "connection refused"). The outlines
were read instead from the same stored PDFs, read-only, with PyMuPDF (`get_toc`, the call that
`zotero_get_pdf_outline` makes), after locating each attachment in a read-only copy of `zotero.sqlite`. Every row
below comes from those outlines (and, for Bishop's Appendix A, from the printed contents page); none is from memory.

## Benchmarks

| Key (Zotero item / citation key) | Title | Why chosen | TOC read via |
|---|---|---|---|
| LNJIQ4AH / `bishop2024deeplearning` | Bishop & Bishop, *Deep Learning: Foundations and Concepts*, Springer 2024 | The most rigorous whole-subject deep-learning text in the library, with exercises. Sets the level of statements and proofs for transformers (ch. 12) and diffusion (ch. 20), and supplies normalisation, optimisation and Langevin sampling. | PDF outline (attachment NBDEEY2I); Appendix A from the contents page (p. 20), since the outline omits it |
| IB9THHXL / `raschkaBuildLargeLanguage2025` | Raschka, *Build a Large Language Model (From Scratch)*, Manning 2025 | Builds a GPT model end to end: tokenization, attention, the GPT block, pretraining, decoding, classification and instruction fine-tuning, LoRA. Matches the tutorial's "train a tiny model in the block" examples. | PDF outline (ZEJGZVZW) |
| LJLVTKSS / `kamathLargeLanguageModels2024` | Kamath, Keenan, Somers & Sorenson, *Large Language Models: A Deep Dive*, Springer 2024 | The broadest LLM text: pretraining design, prompting, PEFT, quantization, alignment (RLHF, DPO, RLAIF), hallucination and bias, RAG, evaluation and production, multimodal LLMs, agents. Already cited by FML. | PDF outline (GB3GPKL6) |
| Y9H2QSZF / `sansevieroHandsOnGenerativeAI2025` | Sanseviero, Passos, Cuenca & Whitaker, *Hands-On Generative AI with Transformers and Diffusion Models*, O'Reilly 2025 | The diffusion and image side: autoencoders and CLIP, diffusion training and noise schedules, Stable Diffusion, fine-tuning (DreamBooth, LoRA), editing and ControlNet, audio; plus LM fine-tuning and quantization. Code-first. | PDF outline (WJ992G2L) |
| BLGJ3IP3 / `mallDeepLearningScale2024` | Mall, *Deep Learning at Scale*, O'Reilly 2024 | The only benchmark on hardware and distributed training: floating point, accelerators, single-device efficiency, collectives, data/ZeRO/model/pipeline/tensor parallelism, data-centric scaling, QLoRA. | PDF outline (R53WUVW8) |
| TN2DGBPB / `murphy2023probabilistic` | Murphy, *Probabilistic Machine Learning: Advanced Topics*, MIT Press 2023 | The graduate reference for generative models (diffusion, score matching, SDE/ODE, flow matching, discrete diffusion), representation learning, interpretability, distribution shift and adversarial examples. Most of it is probabilistic ML outside this tutorial. | PDF outline (5LLCGI8T) |
| C2DA4KIQ / `huyenAIEngineeringBuilding2024` | Huyen, *AI Engineering: Building Applications with Foundation Models*, O'Reilly 2024 | Named by D6. **Metadata only**: no attachment, no abstract, no table of contents in its record. | **Not read.** The record has title, publisher (O'Reilly Media), year 2024, ISBN 978-1-0981-6630-4 and 350 pages, and nothing about its chapters. It is not mapped below; it can be mapped if the owner saves a PDF. It also has no bib entry. |

**Section sources, not benchmarks** (outlines read the same way; used below as extra sources):
- Foster, *Generative Deep Learning*, 2nd ed., 2023 (`2UZP4YKN`, `fosterGenerativeDeepLearning2023`): VAEs, GANs,
  autoregressive models, flows, EBMs, diffusion, transformers, multimodal models. Overlaps Bishop and Sanseviero; a
  section source for diffusion-and-flow-models and an exercise source.
- *AI Agents in Action*, 2nd ed. (`TGH7NZCX`, `AIAgentsAction`): agents and prompting, MCP (ch. 3), multi-agent
  systems (4), reasoning and planning (5), memory and RAG for agents (6), evaluation and feedback (7), the agentic loop
  (9). The main book source for agents, since no benchmark has an agents chapter beyond Kamath §10.4.1.
- Cronin, *Decoding Large Language Models*, 2024 (`MTPFIGGW`, `croninDecodingLargeLanguage2024`): architecture,
  training, fine-tuning, evaluation, deployment, optimisation, vulnerabilities and bias.
- Wang & Szeto, *Designing Deep Learning Systems*, 2023 (`727MJSY2`, `wangDesigningDeepLearning2023`): dataset,
  training, HPO and serving services. Mostly System Design material; here only distributed training (ch. 4).
- Berryman & Ziegler, *Prompt Engineering for LLMs*, 2025 (`HSSCQLPC`, `berrymanPromptEngineeringLLMs2025`): prompt
  content and assembly, taming the model, conversational agency, workflows, evaluating LLM applications.
- Surveys in the library: Wang et al., LLM-based autonomous agents (`wangSurveyLargeLanguage2024`, PDF); Zhao et al.,
  a survey of LLMs (`zhaoSurveyLargeLanguage2025`, PDF, no bib entry); Durante et al., Agent AI
  (`duranteAgentAISurveying2024`, PDF); Cao et al., LLM-enhanced RL (`cao2024llmrl`, PDF).

Not chosen as benchmarks: Liu, *Practical Deep Learning at Scale with MLflow* (`CFCN4EUI`; MLOps, System Design
material) and the three other prompt-engineering books (`HAAIIMME`, `JPXDTCWK`; practitioner guides, Berryman covers
the subject).

## Boundary with Fundamentals of Machine Learning (D2)

Read from the FML sources on 2026-11-30. These are linked, not restated (task 1.1 verifies them with `harvest.py`):

| FML label | Where | What this tutorial builds on |
|---|---|---|
| `sec-sup-transformers` | `supervised-learning/sup-transformers.qmd` | `def-sup-scaled-dot-product-attention`, `def-sup-multi-head-attention`, `def-sup-sinusoidal-positional-encoding`; the transformer block and training details (modern-architectures §1-3) |
| `sec-sup-large-language-models` | `supervised-learning/sup-large-language-models.qmd` | `def-sup-language-modeling-objective` (pretraining-and-scaling §3), `def-sup-reward-model` (Bradley-Terry; post-training §2), `prp-sup-dpo-optimal-policy` (post-training §4); survey-level notes on scaling laws, FlashAttention, MQA, MoE, quantization, KV cache, speculative decoding and PagedAttention, which the chapters here state and derive |
| `sec-sup-vision-language-models` | same file, from line 320 | `def-sup-clip-loss` (vision-language-models §2), `def-sup-lora` (fine-tuning §4; its subsection sits under the VLM heading) |
| `sec-rl-imitation-llm` | `reinforcement-learning/rl-imitation-llm.qmd` | `def-rl-behavioral-cloning` (SFT as behavioural cloning, post-training §1), `sec-llm-enhanced-rl` |
| others used | `reinforcement-learning/rl-actor-critic.qmd`; `unsupervised-learning/generative-latent.qmd`; `supervised-learning/sup-convolutional-networks.qmd`, `sup-recurrent-networks.qmd` | `def-rl-ppo-clipped-objective` (post-training §3); `thm-uns-elbo`, `def-uns-autoencoder`, `def-uns-gan`, `prp-uns-change-of-variables` (diffusion-and-flow-models §1, §5, §6); CNNs and RNNs (out of scope here) |

## Coverage

### LNJIQ4AH: Bishop & Bishop, Deep Learning: Foundations and Concepts

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1 The Deep Learning Revolution | Impact, a tutorial example, history | out of scope (prerequisite) | FML | Introductory. |
| 2 Probabilities; 3 Standard Distributions | Probability, Gaussians, exponential family, information theory | linked (maths) | ML maths `mathematical-and-statistical-foundations`, `continuous-random-variables-and-exponential-families` | Prerequisite mathematics. |
| 4-5 Single-layer networks | Regression, classification, decision theory | linked (FML) | FML supervised learning | Classical ML. |
| 6 Deep Neural Networks | MLPs, error functions, mixture density networks | linked (FML) | FML supervised learning | Prerequisite. |
| 7.1-7.3.1 Error surfaces, SGD, mini-batches, initialisation, momentum | Optimisation basics | linked (maths) | ML maths `gradient-based-optimization-methods` | Prerequisite. |
| 7.3.2-7.3.3 Learning-rate schedule; RMSProp and Adam | Schedules, Adam | mapped | pretraining-and-scaling §4 | AdamW and warmup-cosine refine them. |
| 7.4.1-7.4.2 Data and batch normalisation | Normalisation | out of scope | | Not used in transformers; layer norm is. |
| 7.4.3 Layer normalisation | Layer norm | mapped | modern-architectures §2 | RMSNorm and pre-norm build on it. |
| 8 Backpropagation | Gradients, automatic differentiation | linked (maths) | ML maths `vector-calculus-and-automatic-differentiation` | Prerequisite. |
| 9.1-9.4, 9.6 Regularisation | Inductive bias, weight decay, learning curves, sharing, averaging | linked (FML) | FML | Classical. Weight decay reappears in AdamW (pretraining-and-scaling §4). |
| 9.5 Residual connections | Residual stream | mapped | modern-architectures §2 | |
| 10 Convolutional Networks | CNNs, detection, segmentation, style transfer | out of scope | FML `sec-sup-convolutional-networks` | Pre-transformer vision; ViT replaces it here (vision-language-models §1). |
| 11 Structured Distributions | Graphical models, sequence models | out of scope | FML | Probabilistic modelling, not in the spec's topics. |
| 12.1.1-12.1.7 Attention, self-attention, scaled and multi-head attention, transformer layers | The transformer block | linked (FML) | `sec-sup-transformers` | D2: recalled by link. |
| 12.1.8 Computational complexity | Cost of attention | mapped | modern-architectures §4; hardware-and-parallelism §2 | Stated as a proposition (FLOPs and memory in n and d). |
| 12.1.9 Positional encoding | Sinusoidal encoding | mapped | modern-architectures §3 | Sinusoidal is FML's; RoPE and ALiBi are new. |
| 12.2.1, 12.2.3, 12.2.5-12.2.6 Word embedding, bag of words, RNNs, BPTT | Pre-transformer NLP | linked (FML) | FML `sec-sup-recurrent-networks` | |
| 12.2.2 Tokenization | Tokenization | mapped | pretraining-and-scaling §1 | |
| 12.2.4 Autoregressive models | Next-token factorisation | linked (FML) | `def-sup-language-modeling-objective`; pretraining-and-scaling §3 | |
| 12.3.1 Decoder transformers | Decoder-only models | mapped | modern-architectures §1 | |
| 12.3.2 Sampling strategies | Greedy, beam, top-k, top-p, temperature | mapped | inference-and-decoding §3 | |
| 12.3.3-12.3.4 Encoder and sequence-to-sequence transformers | Encoder-only, encoder-decoder | mapped | modern-architectures §1 | As the contrast to decoder-only. |
| 12.3.5 Large language models | LLMs, few-shot prompting | mapped | modern-architectures §1; fine-tuning §1 | |
| 12.4.1 Vision transformers | ViT | mapped | vision-language-models §1 | |
| 12.4.2 Generative image transformers | Image tokens, autoregressive image generation | mapped | vision-language-models §4 | |
| 12.4.3-12.4.4 Audio data; text-to-speech | Audio transformers | section gap | vision-language-models §5 (gap, low priority) | |
| 12.4.5 Vision and language transformers | Image-text models | mapped | vision-language-models §2-3 | |
| 13 Graph Neural Networks | Message passing | out of scope | | Not in the spec's topics, and no other benchmark has a chapter (Murphy ch. 30 is a four-page stub). |
| 14.1-14.2 Sampling, MCMC | Monte Carlo | linked (maths) | ML maths | Prerequisite. |
| 14.3 Langevin sampling | Langevin dynamics | mapped | diffusion-and-flow-models §2 | Annealed Langevin sampling of score models. |
| 15 Discrete latent variables; 16 Continuous latent variables | K-means, GMM, EM, PCA, ELBO | linked (FML) | FML `sec-clustering`, `sec-dimensionality-reduction`, `sec-generative-latent` | |
| 17 Generative Adversarial Networks | GANs | linked (FML) | `def-uns-gan` | Used only as a contrast in diffusion-and-flow-models. |
| 18.1-18.2 Coupling and autoregressive flows | Normalising flows | linked (FML) | `prp-uns-change-of-variables` | |
| 18.3 Continuous flows | Neural ODE flows | mapped | diffusion-and-flow-models §6 | Background for flow matching. |
| 19 Autoencoders | Deterministic and variational autoencoders | linked (FML) | `def-uns-autoencoder`, `thm-uns-elbo`; diffusion-and-flow-models §5 | The VAE is the latent encoder of latent diffusion. |
| 20.1-20.2 Forward encoder; reverse decoder, ELBO, noise prediction, sampling | DDPM | mapped | diffusion-and-flow-models §1 | Main textbook source. |
| 20.3 Score matching; noise variance; SDEs | Score-based models | mapped | diffusion-and-flow-models §2 | |
| 20.4 Guided diffusion | Classifier and classifier-free guidance | mapped | diffusion-and-flow-models §4 | |
| Appendices A-C | Linear algebra, calculus of variations, Lagrange multipliers | linked (maths) | | |

### IB9THHXL: Raschka, Build a Large Language Model (From Scratch)

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1.1-1.7 Understanding LLMs | What an LLM is, stages, transformer, GPT architecture | mapped | modern-architectures §1 | Introductory; FML covers most of it. |
| 2.1 Word embeddings | Embeddings | linked (FML) | | |
| 2.2-2.5 Tokenizing, token IDs, special tokens, byte pair encoding | Tokenization | mapped | pretraining-and-scaling §1 | |
| 2.6 Data sampling with a sliding window | Building training examples | mapped | pretraining-and-scaling §3 | |
| 2.7-2.8 Token embeddings; encoding word positions | Embedding layer, absolute positions | mapped | modern-architectures §3 | Learned absolute positions as the baseline for RoPE. |
| 3.1-3.4, 3.6 Attention, self-attention, multi-head attention | Attention | linked (FML) | `sec-sup-transformers` | |
| 3.5 Causal attention | Causal mask | mapped | modern-architectures §1 | |
| 4.1, 4.5-4.6 LLM architecture, transformer block, GPT model | The GPT block, parameter count | mapped | modern-architectures §1 | |
| 4.2-4.4 Layer normalisation, GELU feed-forward, shortcut connections | Block components | mapped | modern-architectures §2 | |
| 4.7 Generating text | Greedy generation | mapped | inference-and-decoding §3 | |
| 5.1 Evaluating generative text models | Loss, perplexity | mapped | pretraining-and-scaling §3; evaluation §1 | |
| 5.2 Training an LLM | Training loop | mapped | pretraining-and-scaling §3-4 | |
| 5.3 Decoding strategies | Temperature, top-k | mapped | inference-and-decoding §3 | |
| 5.4-5.5 Loading and saving weights; loading OpenAI weights | Checkpoints | out of scope | | Tooling; scikit-ai loads models (D4a). GPT-2 is the pinned model. |
| 6.1-6.8 Fine-tuning for classification | Classification head, full fine-tuning | mapped | fine-tuning §2 | |
| 7.1-7.7, 7.9 Instruction fine-tuning | SFT data, batching, training | mapped | post-training-and-alignment §1 | |
| 7.8 Evaluating the fine-tuned LLM | Scoring with an LLM | mapped | evaluation §3 | |
| Appendix A Introduction to PyTorch | PyTorch | out of scope | | No block calls PyTorch (D4a). |
| Appendices B-C References; exercise solutions | | n/a | | Exercise source only. |
| Appendix D Warmup, cosine decay, gradient clipping | Training-loop refinements | mapped | pretraining-and-scaling §4 | |
| Appendix E Parameter-efficient fine-tuning with LoRA | LoRA | mapped | fine-tuning §4 | |

### LJLVTKSS: Kamath et al., Large Language Models: A Deep Dive

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1.1-1.5 LLMs: an introduction | History, LLMs in practice | mapped | modern-architectures §1 | Introductory context. |
| 2.1-2.3 Encoder-decoder, attention, transformer components | The transformer | linked (FML) | `sec-sup-transformers` | §2.3.4 positional encodings → modern-architectures §3; §2.3.7 layer normalisation → §2; §2.3.10 transformer variants → §1. |
| 2.4.1-2.4.3 Pretraining datasets, pre-processing, effects of data | Data | mapped | pretraining-and-scaling §2 | |
| 2.4.4 Task-specific datasets | Datasets for evaluation | mapped | evaluation §2 | |
| 2.5.1-2.5.2 Pretraining methods and tasks | Causal LM, MLM, span corruption | mapped | pretraining-and-scaling §3 | |
| 2.5.3 Architectures | Encoder, decoder, encoder-decoder, prefix LM | mapped | modern-architectures §1 | |
| 2.5.4 Pretraining tips and strategies | Stability, schedules, precision | mapped | pretraining-and-scaling §4-5 | |
| 2.6.1-2.6.3 BERT, T5, GPT | Model families | mapped | modern-architectures §1 | |
| 2.6.4 Mixtral 8x7B | Mixture of experts | mapped | modern-architectures §5 | |
| 2.7 Tutorial: understanding LLMs and pretraining | | n/a | | Exercise source. |
| 3.1-3.4 Prompt-based learning, prompt engineering, answer engineering | Prompting | section gap | fine-tuning §1 (gap) | Whole chapter here, and the whole of Berryman; one benchmark only, so a section (M4 not met for a chapter). |
| 3.5 Multi-prompt inference | Prompt ensembling | mapped | reasoning-and-test-time-compute §2 | |
| 3.6-3.7 Tutorials | | n/a | | Exercise source for fine-tuning §1. |
| 4.1-4.2 Instruction tuning: procedure, data, domain adaptation | SFT | mapped | post-training-and-alignment §1 | |
| 4.3.1 Adapters | Adapters | mapped | fine-tuning §3 | |
| 4.3.2 Reparameterization | LoRA and relatives | mapped | fine-tuning §4 | |
| 4.4 Compute-efficient fine-tuning; LLM quantization | QLoRA, quantization | mapped | fine-tuning §5; quantization-and-compression §2 | |
| 4.5.1-4.5.3 Zero-shot, few-shot prompting, prompt chaining | In-context learning | section gap | fine-tuning §1 (gap) | |
| 4.5.4-4.5.6 Chain-of-thought, self-consistency, tree-of-thoughts | Reasoning by prompting | mapped | reasoning-and-test-time-compute §1-3 | |
| 4.6 Tutorial: fine-tuning in a resource-constrained setting | | n/a | | Exercise source. |
| 5.1 Alignment tuning: helpful, honest, harmless | Alignment goals | mapped | post-training-and-alignment §1 | |
| 5.2 The RL framework | MDPs, policy gradients | linked (FML) | FML reinforcement learning | |
| 5.3-5.4 RL with human feedback and its evolution | RLHF, reward models | mapped | post-training-and-alignment §2-3 | |
| 5.5.1 Harmlessness with AI feedback | Constitutional AI, RLAIF | mapped | post-training-and-alignment §5 | |
| 5.5.2 Direct preference optimisation | DPO | mapped | post-training-and-alignment §4 | |
| 5.6 Tutorial: RLHF | | n/a | | Exercise source. |
| 6.1 Hallucination | Causes, metrics, benchmarks, mitigation | mapped | safety-and-interpretability §1 | |
| 6.2-6.4 Bias and fairness, toxicity, privacy | Harms, metrics, mitigation | section gap | safety-and-interpretability §2 (gap) | Not in D7's core list for chapter 13. |
| 6.5 Tutorial: bias | | n/a | | Exercise source. |
| 7.1-7.4 RAG: basics, optimising, enhancing | RAG | mapped | retrieval-and-memory §3 | |
| 7.5 Evaluating RAG | RAG metrics | mapped | retrieval-and-memory §4 | |
| 7.6 Tutorial: building a RAG system | | n/a | | Exercise source. |
| 8.2 LLM applications | Use cases | out of scope | | A survey of applications (Non-Goals). |
| 8.3 Evaluation metrics: perplexity, BLEU, ROUGE, BERTScore, MoverScore, G-Eval, pass@k | Metrics | mapped | evaluation §1, §3 (G-Eval) | |
| 8.4 Benchmark datasets | Benchmarks | mapped | evaluation §2 | |
| 8.5 LLM selection: quality, latency, cost, licensing | Choosing a model | out of scope | System Design | Composition and cost (D3). |
| 8.6 Tooling: frameworks, customisation, vector databases, prompt tools | Tools | out of scope | | A tool survey (Non-Goals). Index internals are retrieval-and-memory §2. |
| 8.7 Inference: hosting, performance, cost | Serving | mapped (internals) / out of scope (hosting, cost) | inference-and-decoding §1, §5; System Design | D3. |
| 8.8 LLMOps | Operations | out of scope | System Design | D3. |
| 8.9 Tutorial: preparing models for production | | out of scope | | |
| 9.1-9.3 Multimodal LLM framework: encoders, input projectors, pretraining, tuning, multimodal RLHF, output projectors | MLLM design | mapped | vision-language-models §3-4 | |
| 9.4 Benchmarks | MLLM benchmarks | mapped | evaluation §2 | |
| 9.5 Flamingo; Video-LLaMA; NExT-GPT | State-of-the-art MLLMs | mapped / section gap | vision-language-models §3 (Flamingo); §5 (gap: video and any-to-any) | |
| 9.6 Tutorial: fine-tuning image-to-text LLMs | | n/a | | Exercise source. |
| 10.2.1 Synthetic data | Synthetic training data | section gap | pretraining-and-scaling §2 (gap item) | |
| 10.2.2 Larger context windows | Long context | mapped | modern-architectures §7 | |
| 10.2.3 Training speedups | Efficient training | mapped | hardware-and-parallelism §3-4 | |
| 10.2.4 Multi-token generation | Multi-token prediction | mapped | inference-and-decoding §6 | With speculative decoding. |
| 10.2.5 Knowledge distillation | Distillation | mapped | quantization-and-compression §7 | |
| 10.2.6 Post-attention architectures | SSMs and alternatives | mapped | modern-architectures §6 | |
| 10.3.1 Small language models | SLMs | mapped | quantization-and-compression §7 | The tutorial's pinned models are SLMs. |
| 10.3.2-10.3.3 Democratisation; domain-specific models | Trends | out of scope | | Survey of trends. |
| 10.4.1 LLM agents | Agents | mapped | agents §1 | The only agents section in the benchmarks. |
| 10.4.2 LLM-enhanced search | Search | mapped | retrieval-and-memory §3 | |
| Appendix A Deep learning basics; Appendix B RL basics | | linked (FML) | | |

### Y9H2QSZF: Sanseviero et al., Hands-On Generative AI with Transformers and Diffusion Models

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1 An introduction to generative media | Overview; ethics | out of scope | | Overview. Its ethics part is covered by safety-and-interpretability §2. |
| 2 Transformers: a language model in action, the block, genealogy, pretraining | Transformers | linked (FML) / mapped | `sec-sup-transformers`; modern-architectures §1 | Its generation project is an inference-and-decoding §3 exercise. |
| 3 AutoEncoders; Variational AutoEncoders | Autoencoders, VAEs | linked (FML) | `sec-generative-latent`; diffusion-and-flow-models §5 | |
| 3 CLIP; alternatives to CLIP; semantic image search | Contrastive image-text models | mapped | vision-language-models §2; retrieval-and-memory §1 | |
| 4 Diffusion: iterative refinement, training, noise schedules | DDPM | mapped | diffusion-and-flow-models §1 | |
| 4 UNets and alternatives | Denoiser architectures | mapped | diffusion-and-flow-models §7 | |
| 4 Diffusion objectives | ε-, x₀- and v-prediction | mapped | diffusion-and-flow-models §1-2 | |
| 5 Conditional diffusion models | Conditioning, CFG | mapped | diffusion-and-flow-models §4 | |
| 5 Latent diffusion; Stable Diffusion components | Latent diffusion | mapped | diffusion-and-flow-models §5 | |
| 5 Annotated sampling loop | Samplers | mapped | diffusion-and-flow-models §3 | |
| 5 Open data, open models; Gradio demo | | out of scope | | Tooling. |
| 6 Classifying text; generating text | Full fine-tuning | mapped | fine-tuning §2 | |
| 6 Instructions | SFT | mapped | post-training-and-alignment §1 | |
| 6 A quick introduction to adapters | Adapters, LoRA | mapped | fine-tuning §3-4 | |
| 6 A light introduction to quantization | Quantization | mapped | quantization-and-compression §2 | |
| 6 Evaluation | Evaluating fine-tuned LMs | mapped | evaluation §1 | |
| 6 Project: RAG | RAG | mapped | retrieval-and-memory §3 | |
| 7 Full Stable Diffusion fine-tuning; training LoRAs | Diffusion fine-tuning | mapped | fine-tuning §4 (LoRA on an image model as an example); diffusion-and-flow-models §8 | |
| 7 DreamBooth; giving Stable Diffusion new capabilities | Subject-driven fine-tuning | section gap | diffusion-and-flow-models §8 (gap) | |
| 8 Image to image, inpainting, prompt weighting, editing via inversion, ControlNet, image prompting | Editing and control | section gap | diffusion-and-flow-models §8 (gap) | A whole chapter here, and part of ch. 7; none of D7's diffusion content. |
| 9 Generating audio: audio data, speech to text, text to speech, evaluation | Audio | section gap (speech encoders) / out of scope (audio generation) | vision-language-models §5 (gap, low priority) | Audio is not among the spec's topics, and only one benchmark has a chapter; the mechanisms (transformer encoders, diffusion) are taught elsewhere. |
| 10 Preference optimization | DPO and relatives | mapped | post-training-and-alignment §4 | |
| 10 Long contexts | Long context | mapped | modern-architectures §7 | |
| 10 Mixture of experts | MoE | mapped | modern-architectures §5 | |
| 10 Optimizations and quantizations | Quantization, FlashAttention | mapped | quantization-and-compression §3-4; hardware-and-parallelism §3 | |
| 10 Data | Data quality, synthetic data | mapped | pretraining-and-scaling §2 | |
| 10 One model to rule them all; multimodality | Unified multimodal models | mapped | vision-language-models §5 | |
| 10 Computer vision | Vision foundation models | mapped | vision-language-models §1 | |
| 10 3D computer vision; video generation | 3D, video | out of scope | | Fast-moving and far beyond a CPU run; mentioned in diffusion-and-flow-models §7 only. |
| 10 Community | | out of scope | | |
| Appendix A Open source tools | Tool survey | out of scope | | Non-Goals. |
| Appendix B LLM memory requirements | Inference and training memory | mapped | hardware-and-parallelism §2 | |
| Appendix C End-to-end RAG | RAG pipeline | mapped | retrieval-and-memory §3 | |

### BLGJ3IP3: Mall, Deep Learning at Scale

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1 Philosophy and history of scaling; scalable systems; evolution of AI | History | out of scope | | Context only; its "scale in deep learning" part opens pretraining-and-scaling §6. |
| 2 Deep learning: data flow, exercises, computation graphs | Basics | linked (FML, maths) | | |
| 2 Inference | Inference | mapped | inference-and-decoding §1 | |
| 3 Floating-point numbers; units; storage formats | Number formats | mapped | quantization-and-compression §1; pretraining-and-scaling §5 | |
| 3 Computer architecture; memory; the scaling laws of electronics | Memory hierarchy | mapped | hardware-and-parallelism §1 | |
| 3 Parallelization: threads and processes, libraries, Flynn's and Duncan's taxonomies | Parallel computing | mapped | hardware-and-parallelism §1 | |
| 3 Accelerated computing: devices, CUDA, benchmarking | Accelerators | mapped | hardware-and-parallelism §1 | |
| 4 Exercise: GPT-2 (measuring to understand limits) | Profiling a model | mapped | hardware-and-parallelism §2 | |
| 4 Exercise: vision model with convolution | | out of scope | | CNNs. |
| 4 Graph compilation in PyTorch 2.0; custom kernels with Triton | Compilation, kernels | section gap | hardware-and-parallelism §4 (gap) | |
| 4 Reduced- and mixed-precision training | Mixed precision | mapped | pretraining-and-scaling §5 | |
| 4 Memory tricks; optimizer efficiencies | Checkpointing, accumulation, optimizer memory | section gap | hardware-and-parallelism §4 (gap); §2 | |
| 4 Model input pipeline tricks | Data loading | out of scope | | Engineering, not a mechanism of models. |
| 5 Distributed systems: fallacies, CAP, scaling law, types | Distributed systems | out of scope | System Design | Owned by System Design (replication, consensus). |
| 5 Communication paradigm and patterns; technologies; MPI; rendezvous | Collectives | mapped | hardware-and-parallelism §5 | |
| 5 Scaling compute capacity: provisioning, workload management; infrastructure review | Clusters | out of scope | System Design | Composition and operations (D3). |
| 6 Centralised and decentralised distributed deep learning | Parameter servers, all-reduce, gossip | mapped | hardware-and-parallelism §6 | Asynchronous variants as context only. |
| 6 Dimensions of scaling; choosing a technique | Parallelism taxonomy | mapped | hardware-and-parallelism §6-7 | |
| 6 Measuring scale: end-to-end metrics, benchmarks | Throughput, MFU | mapped | hardware-and-parallelism §2 | |
| 7 Data partitioning; data parallel techniques; DP, DDP | Data parallelism | mapped | hardware-and-parallelism §6 | |
| 7 ZeRO-powered data parallelism; sharded DDP exercise | ZeRO | mapped | hardware-and-parallelism §6 | |
| 7 Fault-tolerant training | Failure handling | out of scope | System Design | Failure is composition (D3). |
| 7 Building efficient pipelines (formats, staging, augmentation, FFCV) | Data pipelines | out of scope | | Engineering. |
| 8 Questions before scaling vertically; theoretical foundations; operators' perspective; data flow and communications | Model, tensor, pipeline parallelism | mapped | hardware-and-parallelism §7 | |
| 8 PyTorch primitives; working with larger models | | mapped | hardware-and-parallelism §7 | Illustrative code only. |
| 8 Distributed checkpointing | Checkpoints | out of scope | System Design | |
| 9 Exercises: model, pipeline, tensor, hybrid parallel DeepFM | Practice | mapped | hardware-and-parallelism §7 | Illustrative code. |
| 9 Tools: OneFlow, FairScale, DeepSpeed, FSDP | Frameworks | mapped | hardware-and-parallelism §6 (FSDP); rest out of scope (tool survey) | |
| 10 The seven Vs; the scaling law of data | Data scaling | mapped | pretraining-and-scaling §2, §6 | |
| 10 Data quality: validity, variety, veracity, value and volume | Data quality | mapped | pretraining-and-scaling §2 | |
| 10 The data engine and continual learning | Data flywheel | out of scope | System Design | An MLOps loop; catastrophic forgetting is fine-tuning §2. |
| 11 Planning for experiments and execution | Experiment management | out of scope | | Engineering practice. |
| 11 Techniques to scale experiments: convergence, HPO, expertise, scarce supervision | Experiment techniques | out of scope / mapped | quantization-and-compression §7 (distillation exercise); modern-architectures §5 (MoE exercise); retrieval-and-memory §1 (contrastive exercise) | HPO, transfer and meta-learning are FML or practice. |
| 12 Review of fine-tuning techniques; LoRA | PEFT | mapped | fine-tuning §2-4 | |
| 12 Quantized LoRA; QLoRA exercise | QLoRA | mapped | fine-tuning §5 | |
| 13 Foundation models: definition, evolution, challenges | Foundation models | mapped | modern-architectures §1 | Context. |
| 13 Multimodal LLMs: projection, gated cross-attention, query-based encoding | MLLM connectors | mapped | vision-language-models §3 | |

### TN2DGBPB: Murphy, Probabilistic Machine Learning: Advanced Topics

Most of the book is probabilistic machine learning and is out of scope: it is neither in the spec's topics nor a
mechanism of modern models. The rows below name every chapter.

| Benchmark chapter | Topic | Status | Tutorial chapter (§) / gap target | Reason |
|---|---|---|---|---|
| 1-4 Introduction, probability, statistics, graphical models | | linked (maths) / out of scope | | |
| 5 Information theory (5.1 KL divergence) | KL | linked (maths) | ML maths `sec-information-theory` | Used by the KL penalty of post-training-and-alignment §3. |
| 6.1-6.2 Optimisation; automatic differentiation | | linked (maths) | | |
| 6.3.1-6.3.3 Stochastic optimisation | SGD | linked (maths) | | |
| 6.3.4 Score function estimator (REINFORCE) | Policy gradient | mapped | post-training-and-alignment §3 | |
| 6.3.5-6.3.7 Reparameterisation, Gumbel softmax, stochastic computation graphs | | out of scope | | |
| 6.3.8 Straight-through estimator | STE | mapped | quantization-and-compression §5 | Gradients through rounding in QAT. |
| 6.4-6.9 Natural gradient, MM, Bayesian, derivative-free, optimal transport, submodular | | out of scope | | |
| 7-13 Inference (Gaussian filtering, message passing, VI, Monte Carlo, MCMC, SMC) | Approximate inference | out of scope | | Probabilistic inference. Langevin sampling is taken from Bishop 14.3. |
| 14-15, 17-18 Predictive models, GLMs, Bayesian neural networks, Gaussian processes | | out of scope | | |
| 16.2.1-16.2.3, 16.2.6, 16.2.8-16.2.10, 16.3 Building blocks and canonical networks | | linked (FML) | | |
| 16.2.4-16.2.5 Residual connections; normalisation layers | | mapped | modern-architectures §2 | |
| 16.2.7 Attention layers | | linked (FML) | | |
| 19.1-19.6 Distribution shift: detection, robustness, adaptation, multiple distributions | | out of scope | | Not in the spec's topics. |
| 19.7.4 Catastrophic forgetting (19.7 continual learning) | Forgetting | mapped | fine-tuning §2 | |
| 19.8 Adversarial examples | Attacks and defences | mapped | safety-and-interpretability §3 | |
| 20.1-20.3, 20.5 Generative models: types, goals, objectives | Overview | mapped | diffusion-and-flow-models (chapter introduction) | |
| 20.4 Evaluating generative models | Likelihood, FID, precision and recall | mapped | evaluation §5 | |
| 21 Variational autoencoders | VAE | linked (FML) | | |
| 22.1-22.3 NADE; causal CNNs | | out of scope | | |
| 22.4-22.5 Transformers; LLMs | | linked (FML) / mapped | modern-architectures §1 | |
| 23 Normalizing flows | | linked (FML) | diffusion-and-flow-models §6 (background) | |
| 24.1-24.2, 24.4-24.5 Energy-based models: MLE, NCE | | out of scope | | |
| 24.3 Score matching | Score matching | mapped | diffusion-and-flow-models §2 | |
| 25.1-25.2 DDPMs: encoder, decoder, fitting, learning the noise schedule | DDPM | mapped | diffusion-and-flow-models §1 | |
| 25.3 Score-based generative models; equivalence to DDPM | SGMs | mapped | diffusion-and-flow-models §2 | |
| 25.4.1-25.4.6 Forward and reverse SDEs and ODEs | Continuous time | mapped | diffusion-and-flow-models §2 | |
| 25.4.7 Flow matching | Flow matching | mapped | diffusion-and-flow-models §6 | |
| 25.5.1 DDIM; 25.5.2-25.5.3 Non-Gaussian decoders, distillation | Fast sampling | mapped | diffusion-and-flow-models §3 | |
| 25.5.4 Latent space diffusion | LDM | mapped | diffusion-and-flow-models §5 | |
| 25.6 Conditional generation: classifier and classifier-free guidance, high resolution | Guidance | mapped | diffusion-and-flow-models §4-5 | |
| 25.7 Diffusion for discrete state spaces | Discrete diffusion | section gap | diffusion-and-flow-models §9 (gap, low priority) | |
| 26 Generative adversarial networks | GANs | linked (FML) | | |
| 27-28, 30-31 Discovery, latent factor models, graph learning, nonparametric Bayes | | out of scope | | |
| 29.1-29.12 HMMs, LDSs, SLDS, structural time series | | out of scope | FML `def-sup-hidden-markov-model` | |
| 29.13 Deep state-space models | Deep SSMs | mapped | modern-architectures §6 | Background for S4 and Mamba. |
| 32.1-32.2, 32.4 Representation learning: evaluation, theory | | out of scope | | |
| 32.3.1-32.3.2 Supervised and generative representation learning | | out of scope | | |
| 32.3.3-32.3.4 Self-supervised and multiview representation learning | Contrastive learning | mapped | retrieval-and-memory §1; vision-language-models §2 | |
| 33.1, 33.3, 33.5 Interpretability: introduction, properties, discussion | Framing | mapped | safety-and-interpretability (chapter introduction) | |
| 33.2 Methods: inherently interpretable, example-based, post-hoc, visualisation | Methods | mapped | safety-and-interpretability §4-6 | Post-hoc probing and visualisation; the LLM-specific methods come from papers. |
| 33.4 Evaluating interpretability | | mapped | safety-and-interpretability §4 | |
| 34 Decision making under uncertainty | | out of scope | | |
| 35 Reinforcement learning | RL | linked (FML) | FML reinforcement learning; post-training-and-alignment §3 (35.3 policy-based RL) | |
| 36 Causality | | out of scope | | |

### C2DA4KIQ: Huyen, AI Engineering

Not mapped: its table of contents could not be read (metadata only; see Benchmarks). No chapter of the plan depends on
it, and no section may cite it by page (design, Risks).

## Proposed chapter list (reading order)

D7's twelve first chapters keep their slugs. Chapter 13 is split (see "Proposed chapters"). "(gap)" marks a section
that comes from a section gap. Sources use the benchmarks' short names (Bishop, Raschka, Kamath, Sanseviero, Mall,
Murphy) and papers by first author and year; "A*n*" refers to an addition in `references-proposal.md`. Software
support uses the kinds of D4: **Run** (scikit-ai code run by the checker in `.venv-ai`), **Illustrative** (code
marked `{.code .illustrative}`, never run, still written with scikit-ai), **Py**/**D2** figures.

| # | Slug | Title | Sections (sources) | Software support |
|---|---|---|---|---|
| 1 | modern-architectures | Modern architectures | §1 From the FML transformer to the decoder-only LLM: causal masking, encoder/decoder/prefix variants, parameter count (Bishop 12.3; Raschka 1, 3.5, 4; Kamath 2.5.3, 2.6; Mall 13; Vaswani 2017; Radford 2019 A83). §2 The residual stream and normalisation: pre-norm vs post-norm, RMSNorm, SwiGLU feed-forward (Bishop 7.4.3, 9.5; Raschka 4.2-4.4; Murphy 16.2.4-5; Xiong 2020 A2; Zhang-Sennrich 2019 A3; Shazeer 2020 A4). §3 Positional encodings: learned, RoPE, ALiBi (Bishop 12.1.9; Raschka 2.8; Kamath 2.3.4; Su 2021; Press 2022 A5). §4 Attention variants and their cost: MHA, MQA, GQA, sliding window (Bishop 12.1.8; Shazeer 2019 A1; Ainslie 2023; Beltagy 2020 A9). §5 Mixture of experts: routing, load balancing, capacity (Kamath 2.6.4; Sanseviero 10; Shazeer 2017; Fedus 2022 A6; Jiang 2024 A7). §6 State-space models: S4, selective SSMs (Kamath 10.2.6; Murphy 29.1, 29.6, 8.2.3.4 (29.13 is deep Markov models, background only); Gu 2022 A8; Gu-Dao 2023). §7 Long context: extrapolation and position interpolation (Kamath 10.2.2; Sanseviero 10; Press 2022 A5; Chen 2023 A10). | Run: tiny decoder-only models trained from configurations (RoPE vs learned, MHA vs GQA, dense vs MoE); attention weights and expert routing of SmolLM2 read through scikit-ai. Py: attention maps, RoPE rotations, routing histograms. |
| 2 | pretraining-and-scaling | Pretraining and scaling | §1 Tokenization: BPE and byte-level BPE (Bishop 12.2.2; Raschka 2.2-2.5; Sennrich 2016 A11; Radford 2019 A83). §2 Data: sources, filtering, deduplication, mixtures; (gap) synthetic data (Kamath 2.4, 10.2.1; Mall 10; Sanseviero 10; Lee 2022 A12). §3 The objective at scale: next-token loss (FML), perplexity, packing and sliding windows, other pretraining tasks (Raschka 2.6, 5.1-5.2; Kamath 2.5.1-2.5.2; Brown 2020 A13). §4 Optimisation: AdamW, warmup and cosine decay, gradient clipping, stability (Bishop 7.3; Raschka App. D; Kamath 2.5.4; Loshchilov-Hutter 2019 A14). §5 Mixed-precision training: BF16, FP16 and loss scaling (Mall 3-4; Micikevicius 2018 A15). §6 Scaling laws: Kaplan's power laws, C ≈ 6ND, Chinchilla's compute-optimal allocation (Mall 1, 10; Kaplan 2020; Hoffmann 2022). | Run: training a BPE tokenizer and reading its merges; tiny-model training with loss curves; a scaling-law fit over several tiny model sizes with `GridSearchCV`-style sweeps. Py: merge growth, loss curves, fitted power law. |
| 3 | hardware-and-parallelism | Hardware and parallelism | §1 Accelerators and the memory hierarchy; the roofline model and arithmetic intensity (Mall 3; Williams 2009 A80). §2 FLOP and memory accounting: weights, optimizer state, activations, MFU (Mall 4, 6; Sanseviero App. B; Kaplan 2020 §2; Korthikanti 2023 A19; Pope 2023). §3 IO-aware attention: tiling and online softmax in FlashAttention (Dao 2022; Kamath 10.2.3). §4 (gap) Single-device efficiency: activation checkpointing, gradient accumulation, kernel fusion and compilation (Mall 4; Chen 2016 A16). §5 Collective communication: all-reduce, reduce-scatter, all-gather, ring cost (Mall 5). §6 Data parallelism, ZeRO and FSDP (Mall 6-7, 9; Rajbhandari 2020; Zhao 2023 A20). §7 Tensor, pipeline and sequence parallelism; 3D parallelism (Mall 8-9; Shoeybi 2019; Huang 2019 A17; Narayanan 2021 A18; Korthikanti 2023 A19). | Run: FLOP, memory and roofline arithmetic on model descriptions from scikit-ai; online-softmax exactness on NumPy blocks of scikit-ai attention values. Illustrative: multi-GPU data, ZeRO, tensor and pipeline parallel training. Py and D2: roofline plot, pipeline bubbles, collective diagrams. |
| 4 | inference-and-decoding | Inference and decoding | §1 Prefill and decode: arithmetic intensity, latency (Mall 2; Kamath 8.7; Pope 2023). §2 The KV cache: size formula, effect of MQA/GQA, prefix reuse (Pope 2023; Shazeer 2019 A1; Ainslie 2023). §3 Decoding: greedy, beam, temperature, top-k, top-p (Bishop 12.3.2; Raschka 4.7, 5.3; Holtzman 2020 A21). §4 Constrained decoding: logit masks from grammars and automata (Willard-Louf 2023 A22; Berryman 7). §5 Paged KV cache and continuous batching, as algorithms (Kwon 2023; Yu 2022). §6 Speculative decoding: the acceptance rule preserves the target distribution; expected speed-up (Leviathan 2023; Chen 2023 A23; Kamath 10.2.4). | Run: KV-cache size checked against the real cache; sampling distributions; constrained extraction; speculative decoding acceptance rates with GPT-2/SmolLM2 drafts. Illustrative: a paged-attention server. Py: token distributions, acceptance vs speed-up. |
| 5 | quantization-and-compression | Quantization and compression | §1 Number formats: FP32, FP16, BF16, FP8, INT8, INT4, NF4 (Mall 3; Micikevicius 2022 A26; Dettmers 2023). §2 Uniform and affine quantization; granularity; the error bound (Kamath 4.4.1; Sanseviero 6; Jacob 2018 A24; Nagel 2021 A25). §3 Outliers: LLM.int8 decomposition and SmoothQuant (Sanseviero 10; Dettmers 2022; Xiao 2023). §4 Post-training weight quantization: GPTQ, AWQ (Frantar 2023; Lin 2024). §5 Quantization-aware training and the straight-through estimator (Murphy 6.3.8; Jacob 2018 A24; Nagel 2021 A25). §6 Pruning (Han 2016 A27; Frantar-Alistarh 2023 A28). §7 Knowledge distillation and small models (Kamath 10.2.5, 10.3.1; Mall 11; Hinton 2015 A29). | Run: quantization error by bit width and group size; perplexity and memory of SmolLM2 at several precisions; pruning sparsity curves; a distilled tiny student. Py: error histograms, outlier channels. |
| 6 | fine-tuning | Fine-tuning | §1 (gap) Adaptation without weight updates: in-context learning and prompting, with the linear-attention ICL result (Kamath 3, 4.5.1-4.5.3; Bishop 12.3.5; Berryman; Brown 2020 A13; von Oswald 2023 A30; Garg 2022 A31). §2 Full fine-tuning and catastrophic forgetting (Raschka 6; Sanseviero 6; Mall 12; Murphy 19.7.4; Kirkpatrick 2017 A32). §3 Adapters, prefix tuning and prompt tuning (Kamath 4.3.1; Sanseviero 6; Houlsby 2019 A33; Li-Liang 2021 A34; Lester 2021 A35). §4 LoRA and its variants, refining FML's `def-sup-lora` (Kamath 4.3.2; Raschka App. E; Mall 12; Sanseviero 6-7; Hu 2022; Liu 2024 A36). §5 QLoRA (Kamath 4.4; Mall 12; Dettmers 2023). §6 Model merging: task arithmetic and TIES (Ilharco 2023 A37; Yadav 2023 A38). | Run: few-shot vs fine-tuned classifiers in `Pipeline` and `GridSearchCV` (rank, learning rate); LoRA parameter counts; forgetting curves; merges of two adapters. |
| 7 | post-training-and-alignment | Post-training and alignment | §1 Supervised fine-tuning on instructions; alignment goals (Raschka 7; Kamath 4.2, 5.1; Sanseviero 6; Wei 2022 A39; Ouyang 2022; FML `def-rl-behavioral-cloning`). §2 Reward models and their over-optimisation (Kamath 5.3-5.4; FML `def-sup-reward-model`; Christiano 2017 A40; Stiennon 2020 A41; Gao 2023 A42). §3 RLHF with PPO and a KL penalty (Kamath 5.2-5.4; Murphy 6.3.4, 35.3; FML `def-rl-ppo-clipped-objective`; Ouyang 2022; Stiennon 2020 A41). §4 DPO and its relatives, refining FML's `prp-sup-dpo-optimal-policy` (Kamath 5.5.2; Sanseviero 10; Rafailov 2023; Azar 2024 A43). §5 RLAIF and constitutional methods (Kamath 5.5.1; Bai 2022 A44; Lee 2024 A45). | Run: SFT of SmolLM2-135M on a small instruction set; a Bradley-Terry reward model; DPO vs SFT on a toy preference set; PPO on a toy reward. Illustrative: full-scale RLHF. |
| 8 | reasoning-and-test-time-compute | Reasoning and test-time compute | §1 Chain-of-thought prompting (Kamath 4.5.4; Wei 2022). §2 Self-consistency, best-of-n, majority vote as a function of n (Kamath 3.5, 4.5.5; Wang 2023). §3 Search over reasoning: tree of thoughts, verifier-guided search (Kamath 4.5.6; Yao 2023 A46; Cobbe 2021). §4 Outcome and process rewards (Cobbe 2021; Uesato 2022 A47; Lightman 2024 A48). §5 RL for reasoning: GRPO and verifiable rewards (Shao 2024; DeepSeek-R1 2025; Zelikman 2022). §6 Test-time scaling and its limits (Snell 2024 A49; Shojaee 2025). | Run: self-consistency curves on arithmetic with a small model and with the `dummy` backend for exact examples; best-of-n with a verifier; GRPO on a toy arithmetic reward. |
| 9 | retrieval-and-memory | Retrieval and memory | §1 Embedding models and contrastive training: InfoNCE, in-batch negatives (Murphy 32.3.3-4; Sanseviero 3; van den Oord 2018 A50; Reimers 2019 A51; Karpukhin 2020 A52). §2 Approximate nearest-neighbour search: IVF, PQ, HNSW (Kamath 8.6.3; Johnson 2017; Malkov 2016). §3 Retrieval-augmented generation (Kamath 7.1-7.4, 10.4.2; Sanseviero 6, App. C; Lewis 2020). §4 Evaluating retrieval and RAG (Kamath 7.5). §5 Long context versus retrieval (Kamath 10.2.2; Liu 2024 A53). §6 Memory for agents (AI Agents in Action 6; Packer 2023; Park 2023). | Run: `TextEmbedder`, `Retriever`, `TopK`, `TextSegmenter` with all-MiniLM-L6-v2; recall@k vs speed for exact, IVF, HNSW; contrastive fine-tuning; a small RAG pipeline. |
| 10 | agents | Agents | §1 The agent loop: ReAct (Kamath 10.4.1; AI Agents in Action 1-2, 9; Wang 2024 survey; Yao 2023). §2 Function calling and structured outputs; learning to use tools (Schick 2023; inference-and-decoding §4). §3 Planning and reflection (AI Agents in Action 5; Shinn 2023). §4 Memory (retrieval-and-memory §6; Park 2023). §5 Multi-agent patterns (AI Agents in Action 4; Wu 2023 A55). §6 Tool protocols: MCP (AI Agents in Action 3; MCP specification). §7 Evaluating agents; error compounding over steps (AI Agents in Action 7; Liu 2024 A54). | Run: a tool-using agent with the `dummy` backend for exact traces, then SmolLM2-Instruct; step budgets. D2: agent loop and multi-agent diagrams. |
| 11 | vision-language-models | Vision-language models | §1 Vision transformers: patches and patch-token counts (Bishop 12.4.1; Sanseviero 10; Dosovitskiy 2021). §2 Contrastive image-text pretraining, refining FML's `def-sup-clip-loss` (Sanseviero 3; Murphy 32.3.4; Radford 2021). §3 Connecting encoders to LLMs: projection, gated cross-attention, query-based (Mall 13; Kamath 9.3, 9.5; Liu 2023; Alayrac 2022 A56; Li 2023 A57). §4 Multimodal tokens, image token budgets, VLM instruction tuning (Bishop 12.4.2; Kamath 9.3; Marafioti 2025 A58). §5 (gap, low priority) Other modalities: speech encoders, video and any-to-any models (Bishop 12.4.3-4; Sanseviero 9-10; Kamath 9.5). | Run: CLIP similarity matrices; zero-shot classification; SmolVLM-256M captions and its image token count. |
| 12 | diffusion-and-flow-models | Diffusion and flow models | §1 DDPM: forward process, ELBO, noise prediction (Bishop 20.1-20.2; Murphy 25.2; Sanseviero 4; Ho 2020; FML `thm-uns-elbo`). §2 Score matching and the SDE view (Bishop 14.3, 20.3; Murphy 24.3, 25.3-25.4; Hyvärinen 2005 A81; Vincent 2011 A82; Song-Ermon 2019 A59; Song 2021). §3 DDIM and fast sampling (Murphy 25.5; Sanseviero 5; Song-Meng-Ermon 2021). §4 Guidance: classifier and classifier-free (Bishop 20.4; Murphy 25.6; Sanseviero 5; Dhariwal-Nichol 2021 A60; Ho-Salimans 2022). §5 Latent diffusion (Murphy 25.5.4; Sanseviero 5; Rombach 2022). §6 Flow matching and rectified flow (Bishop 18.3; Murphy 25.4.7; Lipman 2023; Liu 2023 A61). §7 Diffusion transformers (Sanseviero 4; Peebles-Xie 2023). §8 (gap) Conditioning and editing: image-to-image, inpainting, inversion, ControlNet, DreamBooth (Sanseviero 7-8; Zhang 2023 A62; Ruiz 2023 A63). §9 (gap, low priority) Discrete diffusion (Murphy 25.7; Austin 2021 A64). | Run: a tiny diffusion and a tiny flow-matching model on 2-D data, trained in the block; DDPM vs DDIM vs flow sampling; CFG strength on `google/ddpm-cifar10-32` or a small latent model. Py: trajectories, denoising steps. |
| 13 | evaluation | **split** Evaluation | §1 Metrics for generated text: perplexity, exact match, ROUGE, BERTScore, the unbiased pass@k estimator (Kamath 8.3; Raschka 5.1; Sanseviero 6; Chen 2021 A65). §2 Benchmarks and contamination (Kamath 2.4.4, 8.4, 9.4; Hendrycks 2021 A66; Liang 2023 A67; Golchin 2024 A68). §3 LLM-as-judge and its biases (Raschka 7.8; Kamath 8.3.6; Zheng 2023 A69). §4 Calibration (Guo 2017 A70; Kadavath 2022 A71). §5 Evaluating generative image models: FID and CLIP score (Murphy 20.4; Heusel 2017 A72). §6 The limits of evaluation (Liang 2023 A67; Murphy 20.4). | Run: scorers in `cross_validate`; pass@k by simulation vs formula; judge agreement; reliability diagrams; FID on embeddings from `ImageEmbedder`. |
| 14 | safety-and-interpretability | **split** Safety and interpretability | §1 Hallucination: causes, detection, mitigation (Kamath 6.1; Ji 2023 A73). §2 (gap) Bias, toxicity and privacy (Kamath 6.2-6.4; Cronin 11). §3 Red-teaming, jailbreaks and adversarial attacks (Murphy 19.8; Cronin 11; Perez 2022 A74; Zou 2023 A75). §4 Probing and the logit lens (Murphy 33.2, 33.4; Alain-Bengio 2016 A76; Belrose 2023 A77). §5 Attention heads and circuits: induction heads (Olsson 2022 A78). §6 Sparse autoencoders and features (Cunningham 2024 A79). | Run: linear probes on hidden states in a scikit-learn `Pipeline`; logit lens across GPT-2 layers; induction-head scores from attention weights; a moderation classifier; a tiny sparse autoencoder. Illustrative: gradient-based jailbreak search. |

## Proposed chapters

| Slug | Title | Position (after) | Depends on | Zotero sources | Reason (benchmarks and size) | Decision | Status |
|---|---|---|---|---|---|---|---|
| evaluation / safety-and-interpretability | Evaluation; Safety and interpretability | diffusion-and-flow-models (both, in that order) | all earlier chapters (evaluation); modern-architectures, inference-and-decoding, post-training-and-alignment (safety-and-interpretability) | Evaluation: `kamathLargeLanguageModels2024` §8.3-8.4; `raschkaBuildLargeLanguage2025` §5.1, 7.8; `murphy2023probabilistic` §20.4; papers A65-A72. Safety and interpretability: `kamathLargeLanguageModels2024` ch. 6; `murphy2023probabilistic` ch. 33, §19.8; `croninDecodingLargeLanguage2024` ch. 11; papers A73-A79 | Split of D7's "evaluation and safety". Safety is a whole chapter in Kamath (ch. 6) and interpretability a whole chapter in Murphy (ch. 33), so the second chapter meets M4 by two whole benchmark chapters. Together with evaluation (Kamath 8.3-8.4, Raschka 7.8, Murphy 20.4) one chapter would need about twelve sections, against six to seven elsewhere. The mathematics also differs: estimators, contamination and calibration on one side; probes, circuits and sparse dictionaries on the other. scikit-ai's model-internals issue (#21) makes the interpretability blocks runnable on CPU. If the owner prefers one chapter, it keeps evaluation §1-4 and safety §1, §3-4 (seven sections), and §5-6 of each become exercises. | approved 2026-11-30 | accepted |

No other chapter is proposed. Candidates judged and not proposed:

| Candidate | Classification | Reason |
|---|---|---|
| Prompting and in-context learning | section gap: fine-tuning §1 | Whole chapter in Kamath (ch. 3) and in the section source Berryman, but in only one benchmark, so M4 is not met. It is adaptation without weight updates, so it opens the fine-tuning chapter. If the owner wants it more visible, the chapter could be titled "Adaptation and fine-tuning" (slug unchanged). |
| Audio and speech models | section gap (low priority): vision-language-models §5; audio generation out of scope | One benchmark chapter (Sanseviero 9) plus Bishop 12.4.3-4; not among the spec's topics. |
| Data for training (curation, synthetic data) | inside pretraining-and-scaling §2 | Whole chapter only in Mall (ch. 10); a section in Kamath (2.4) and Sanseviero (10). |
| Generative models beyond diffusion (GANs, VAEs, flows, EBMs) | linked (FML) | FML's `sec-generative-latent` states them; Bishop 17-19 and Murphy 21-26 are background. |
| LLMs in production, LLMOps, model selection, cost | out of scope here; System Design chapter 13 | D3. |
| Distributed-systems theory, cluster operations, fault-tolerant training | out of scope here; System Design | D3; Mall 5, 7, 8 parts. |
| Graph neural networks | out of scope | One benchmark chapter (Bishop 13); not in the spec's topics. |

## Section gaps

| Chapter | Missing topic | Benchmarks | Status |
|---|---|---|---|
| pretraining-and-scaling | Synthetic data (in §2) | Kamath §10.2.1; Sanseviero 10 (Data) | open (a paper source is still to be proposed if the section needs one) |
| hardware-and-parallelism | Single-device efficiency: activation checkpointing, accumulation, compilation, kernels (§4) | Mall 4 | open |
| fine-tuning | In-context learning and prompting (§1) | Kamath 3, §4.5.1-4.5.3; Bishop §12.3.5; Berryman | open |
| vision-language-models | Speech encoders, video and any-to-any models (§5, low priority) | Bishop §12.4.3-4; Sanseviero 9-10; Kamath §9.5 | open |
| diffusion-and-flow-models | Conditioning and editing: image-to-image, inpainting, inversion, ControlNet, DreamBooth (§8) | Sanseviero 7-8 | open |
| diffusion-and-flow-models | Discrete diffusion (§9, low priority) | Murphy §25.7 | open |
| safety-and-interpretability | Bias, toxicity and privacy (§2) | Kamath §6.2-6.4; Cronin 11 | open |

## Topic check against the `ai-tutorial` chapter requirement

| Topic named in the requirement | Where |
|---|---|
| modern architectures | chapter 1, modern-architectures |
| pretraining and scaling | chapter 2, pretraining-and-scaling |
| hardware and parallelism | chapter 3, hardware-and-parallelism |
| inference and decoding | chapter 4, inference-and-decoding |
| quantization and compression | chapter 5, quantization-and-compression |
| fine-tuning | chapter 6, fine-tuning |
| post-training and alignment | chapter 7, post-training-and-alignment |
| reasoning | chapter 8, reasoning-and-test-time-compute |
| retrieval | chapter 9, retrieval-and-memory |
| agents | chapter 10, agents |
| vision-language models | chapter 11, vision-language-models |
| diffusion models | chapter 12, diffusion-and-flow-models |
| evaluation | chapter 13, evaluation (with the split; otherwise evaluation-and-safety) |

No topic is left out. If the split is approved, the requirement's list stays true as written (safety is an addition,
not a replacement), and task 3.4 records the 14-chapter list.

## Primary papers as section sources

The D6 papers, with their library status (task 3.2) and the sections they source. Paper section names are read from
each PDF when its chapter is written, after the missing PDFs are added (task 3.3). The additions (A1-A83) are mapped
in the chapter list above and in `references-proposal.md`.

| D6 paper | Citation key (Zotero) | PDF | Tutorial chapter (§) |
|---|---|---|---|
| Vaswani et al. 2017, Transformer | `vaswani2017attention` (XV8RHDPN) | yes | modern-architectures §1 (by way of FML) |
| Su et al., RoPE | missing | | modern-architectures §3 |
| Ainslie et al. 2023, GQA | missing | | modern-architectures §4; inference-and-decoding §2 |
| Shazeer et al. 2017, sparsely-gated MoE | missing | | modern-architectures §5 |
| Gu & Dao 2023, Mamba | missing | | modern-architectures §6 |
| Kaplan et al. 2020, scaling laws | missing | | pretraining-and-scaling §6; hardware-and-parallelism §2 |
| Hoffmann et al. 2022, Chinchilla | missing | | pretraining-and-scaling §6 |
| Dao et al. 2022, FlashAttention | missing | | hardware-and-parallelism §3 |
| Shoeybi et al. 2019, Megatron-LM | missing | | hardware-and-parallelism §7 |
| Rajbhandari et al. 2020, ZeRO | missing | | hardware-and-parallelism §6 |
| Dettmers et al. 2022, LLM.int8 | missing | | quantization-and-compression §3 |
| Frantar et al. 2023, GPTQ | missing | | quantization-and-compression §4 |
| Lin et al. 2024, AWQ | missing | | quantization-and-compression §4 |
| Xiao et al. 2023, SmoothQuant | missing | | quantization-and-compression §3 |
| Hu et al. 2022, LoRA | missing | | fine-tuning §4 |
| Dettmers et al. 2023, QLoRA | missing | | fine-tuning §5; quantization-and-compression §1 (NF4) |
| Ouyang et al. 2022, InstructGPT | `instructgpt2022` (4ZWGRZJR) | **no** | post-training-and-alignment §1-3 |
| Rafailov et al. 2023, DPO | `dpo2023` (DMGIXVNP) | **no** | post-training-and-alignment §4 |
| Shao et al. 2024, DeepSeekMath (GRPO) | `DeepseekmathPushingLimits2024` (WJNYSPNV) | **no** | reasoning-and-test-time-compute §5 |
| Wei et al. 2022, chain of thought | missing | | reasoning-and-test-time-compute §1 |
| Wang et al. 2023, self-consistency | missing | | reasoning-and-test-time-compute §2 |
| Ho et al. 2020, DDPM | missing | | diffusion-and-flow-models §1 |
| Song et al. 2021, score SDE | missing | | diffusion-and-flow-models §2 |
| Song, Meng & Ermon 2021, DDIM | missing | | diffusion-and-flow-models §3 |
| Ho & Salimans 2022, classifier-free guidance | missing | | diffusion-and-flow-models §4 |
| Rombach et al. 2022, latent diffusion | missing | | diffusion-and-flow-models §5 |
| Lipman et al. 2023, flow matching | missing | | diffusion-and-flow-models §6 |
| Peebles & Xie 2023, DiT | missing | | diffusion-and-flow-models §7 |
| Dosovitskiy et al. 2021, ViT | missing | | vision-language-models §1 |
| Radford et al. 2021, CLIP | missing | | vision-language-models §2; retrieval-and-memory §1 |
| Liu et al. 2023, LLaVA | missing | | vision-language-models §3 |
| Kwon et al. 2023, vLLM | `kwonEfficientMemoryManagement2023` (GB6EBSTV) | yes | inference-and-decoding §5 |
| Yu et al. 2022, Orca | `yuOrcaDistributedServing2022` (TBCXJC8K) | yes | inference-and-decoding §5 |
| Leviathan et al. 2023, speculative decoding | `leviathanFastInferenceTransformers2022` (U8Y7LPBR) | yes | inference-and-decoding §6 |
| Lewis et al. 2020, RAG | `lewisRetrievalAugmentedGenerationKnowledgeIntensive2020` (X7RSQIJ6) | yes | retrieval-and-memory §3 |
| Malkov & Yashunin, HNSW | `malkovEfficientRobustApproximate2016` (N4K5TQCL) | yes | retrieval-and-memory §2 |
| Johnson et al., FAISS | `johnsonBillionscaleSimilaritySearch2017` (CS7QV4NI) | yes | retrieval-and-memory §2 |
| Yao et al. 2023, ReAct | `react2023` (CDJN7T8X) | **no** | agents §1 |
| Shinn et al. 2023, Reflexion | `reflexion2023` (XIFKKGRH) | **no** | agents §3 |
| Schick et al. 2023, Toolformer | `toolformer2023` (3FJVC65X) | **no** | agents §2 |

Library papers used beyond D6: `popeEfficientlyScalingTransformer2022` (PDF; inference-and-decoding §1-2,
hardware-and-parallelism §2), `deepseekr1`, `cobbeTrainingVerifiersSolve2021`, `star2022` (reasoning §3-5; no PDFs),
`shojaeeIllusionThinkingUnderstanding2025` (PDF; reasoning §6), `memgpt2023`, `generativeagents2023`
(retrieval-and-memory §6, agents §4; no PDFs), `wangSurveyLargeLanguage2024` (PDF; agents §1).

## scikit-ai (task 2.4b)

Read on 2026-11-30 from `gh issue list -R georgedouzas/scikit-ai --state all` (issues #9-#32, all open) and the
0.3.0 source (`skai`, latest release, 2026-10-18). Components available in 0.3.0: `TextToTextGenerator` (with
`adaptation='examples'` few-shot prompting; `'finetune'` only on the OpenAI and dummy backends), the other
`*To*Generator` classes (including `ImageToTextGenerator`, `MultimodalToTextGenerator`, `TextToImageGenerator`,
`ImageToImageGenerator`), `TextEmbedder`, `ImageEmbedder`, `TextClassifier`, `ImageClassifier`, `TextExtractor`,
`TextSegmenter`, `skai.pipeline` (`Retriever`, `TopK`, `ForEach`, `Field`, `MediaUnion`), presets (for example
`moderator`, `question_answerer`) and recipes; backends `HFBackend` and `DummyBackend` among others.

**#9 (pinned revisions and offline runs) blocks every chapter's Run blocks**, since D5 requires pinned revisions and
`HF_HUB_OFFLINE=1`; it is not repeated per row.
Two more, found on 2026-11-30 while checking the runner, also block across chapters: **#49** (bug: `random_state`
is ignored by `TextToTextGenerator` on `HFBackend`, so recorded outputs do not reproduce) blocks every block that
generates text, and **#48** (raw-text completion for base models without a chat template) blocks every block that
generates with GPT-2 or SmolLM2-135M base.

| # | Chapter | Components it will use | Open issues its blocks wait on | Gaps with no issue yet (to file before the block is written; not filed by this task) |
|---|---|---|---|---|
| 1 | modern-architectures | `TextToTextGenerator` (GPT-2, SmolLM2-135M); a model-inspection component | #21 attention weights, hidden states, expert routing; #22 architecture summary (KV heads, norm type and position, positional encoding) and parameter counts; #25 tiny models from configurations (RoPE/ALiBi, GQA/MQA, RMSNorm, pre/post norm, sliding window, MoE) | No SSM configuration in #25 (a Mamba-style layer) for §6; no position-interpolation option for §7 |
| 2 | pretraining-and-scaling | `TextTokenizer`, `TextToTextGenerator`, `GridSearchCV` over model sizes | #20 tokenizer (BPE training, merges); #25 training (AdamW, warmup-cosine, clipping, mixed precision, `loss_curve_`); #22 FLOP accounting (C ≈ 6ND); #12 token log-probabilities (perplexity) | Deduplication and data-filtering tools for §2 (may stay in NumPy on texts) |
| 3 | hardware-and-parallelism | model description; training component; per-call metrics | #22 parameter, memory and FLOP accounting; #25 mixed precision; #18 throughput and latency | Multi-device training options (data/tensor/pipeline parallel degree, ZeRO stage, FSDP) for the illustrative blocks; attention-implementation choice (eager vs SDPA vs flash) and activation checkpointing / gradient accumulation for §3-4 |
| 4 | inference-and-decoding | `TextToTextGenerator`, `TextExtractor`, per-call metrics | #12 decoding controls, seeds, log-probs; #13 constrained generation; #18 prefill/decode timing; #21 logits; #23 KV-cache control and size; #24 speculative decoding | Batched generation with continuous batching and paged-cache reporting (§5; otherwise illustrative only) |
| 5 | quantization-and-compression | generators at several precisions; scorers | #11 reduced-precision and quantized loading, `memory_footprint_`; #26 PTQ (formats, granularity, GPTQ, AWQ, SmoothQuant, error per layer); #27 pruning and distillation; #12 perplexity; #17 scorers; #22 memory | Quantization-aware training (§5) is in neither #26 nor #27 |
| 6 | fine-tuning | `TextToTextGenerator`/`TextClassifier` with `adaptation='examples'` (available now) and `'finetune'`; `Pipeline`, `GridSearchCV` | #10 LoRA, QLoRA and full fine-tuning on HFBackend; #11 4-bit base for QLoRA; #28 merging; #17 scorers | Adapters, prefix tuning, prompt tuning and DoRA (§3-4) are not in #10 |
| 7 | post-training-and-alignment | generators; a reward-model component | #10 SFT; #19 DPO; #29 reward models, PPO, GRPO with KL; #17 LLM-as-judge (for RLAIF) | DPO relatives (IPO) as a loss option in #19 |
| 8 | reasoning-and-test-time-compute | generators (HF and `dummy`); test-time compute wrappers | #30 self-consistency, best-of-n, step-wise search; #29 GRPO and reward models; #12 seeds and sampling; #17 scorers | Process reward models scored per step (§4) beyond #29's scalar reward |
| 9 | retrieval-and-memory | `TextEmbedder`, `Retriever`, `TopK`, `TextSegmenter` (available now); a RAG component | #31 contrastive fine-tuning; #16 ANN indexes (IVF, HNSW); #15 RAG component; #17 scorers | none found; agent memory (§6) composes `Retriever` with a generator |
| 10 | agents | an agent component; `TextExtractor`; `dummy` backend (available now) | #14 tool-using agent (ReAct loop, budgets, traces, MCP tools); #13 constrained tool calls; #17 scorers | Multi-agent orchestration (§5) is not in #14 |
| 11 | vision-language-models | `ImageEmbedder`, `TextEmbedder`, `ImageToTextGenerator`/`MultimodalToTextGenerator`, `ImageClassifier` (available now) | #31 shared text-image space and similarity matrix; #21 image patch tokens; #20 tokenizer (multimodal token counts); #22 | none found |
| 12 | diffusion-and-flow-models | `TextToImageGenerator`, `ImageToImageGenerator` (available now); a trainable diffusion component | #32 schedulers, guidance scale, intermediate steps, training small diffusion and flow-matching models | VAE encode/decode of an image to its latent (§5); ControlNet conditioning (§8, gap) |
| 13 | evaluation | scorers with `cross_validate`, `GridSearchCV`; `TextClassifier.predict_proba`; `ImageEmbedder` (FID features) | #17 scorers (exact match, F1, ROUGE-L, embedding similarity, LLM-as-judge); #12 log-probabilities (perplexity, calibration) | none found |
| 14 | safety-and-interpretability | a model-inspection component; scikit-learn probes in a `Pipeline`; `moderator` preset (available now) | #21 hidden states, attention weights, logits (probing, logit lens, induction heads) | Training a sparse autoencoder on activations (§6); gradients with respect to input tokens for adversarial suffixes (§3, illustrative) |

**Filed 2026-11-30.** The fifteen gaps of the last column are now issues, all labelled `enhancement`: #33 SSM layers,
#34 RoPE scaling and context extension (modern-architectures); #35 deduplication and filtering (pretraining-and-scaling);
#36 multi-device training, #37 attention implementation, activation checkpointing and gradient accumulation
(hardware-and-parallelism); #38 batched generation, continuous batching and paged KV cache (inference-and-decoding);
#39 quantization-aware training (quantization-and-compression); #40 adapters, prefix and prompt tuning, DoRA
(fine-tuning); #41 IPO and other DPO-family losses (post-training-and-alignment); #42 process reward models
(reasoning-and-test-time-compute); #43 multi-agent orchestration (agents); #44 VAE encode and decode, #45 ControlNet
(diffusion-and-flow-models); #46 sparse autoencoders, #47 gradients with respect to input tokens
(safety-and-interpretability).

## Prerequisites from other tutorials

"FML" is Fundamentals of Machine Learning; "ML maths" is Fundamentals of Mathematics for Machine Learning.

| Chapter | Needs |
|---|---|
| modern-architectures | FML `sec-sup-transformers`, `sec-sup-large-language-models`; ML maths `matrix-factorizations-and-linear-systems` (rotations for RoPE, low rank). |
| pretraining-and-scaling | FML `def-sup-language-modeling-objective`; ML maths `gradient-based-optimization-methods`, `statistical-inference-and-limit-theorems` (fitting power laws). |
| hardware-and-parallelism | modern-architectures §1, §4 (shapes and attention cost). |
| inference-and-decoding | modern-architectures §4; ML maths probability (sampling, rejection sampling for speculative decoding). |
| quantization-and-compression | ML maths `mathematical-and-statistical-foundations` (error bounds), `matrix-factorizations-and-linear-systems` (Hessian-based GPTQ). |
| fine-tuning | FML `def-sup-lora`; ML maths `matrix-factorizations-and-linear-systems` (rank, SVD). |
| post-training-and-alignment | FML reinforcement learning (`def-rl-ppo-clipped-objective`), `def-sup-reward-model`, `prp-sup-dpo-optimal-policy`; ML maths `sec-information-theory` (KL), `constrained-optimization-and-duality`. |
| reasoning-and-test-time-compute | post-training-and-alignment §2-3; ML maths probability (majority vote, binomial tails). |
| retrieval-and-memory | ML maths `sec-information-theory` (InfoNCE); FML `def-sup-clip-loss`. |
| agents | inference-and-decoding §4; retrieval-and-memory §6; FML RL (the agent loop as an MDP, by link). |
| vision-language-models | FML `sec-sup-vision-language-models`; modern-architectures §1. |
| diffusion-and-flow-models | FML `sec-generative-latent` (`thm-uns-elbo`, `prp-uns-change-of-variables`); ML maths `continuous-random-variables-and-exponential-families` (Gaussians), stochastic processes. |
| evaluation | ML maths `statistical-inference-and-limit-theorems` (estimators, confidence intervals). |
| safety-and-interpretability | modern-architectures §1-2 (residual stream); FML linear classifiers (probes). |

## Notes for the owner

- **Decided 2026-11-30:** chapter 13 is split; 14 chapters. The 27 missing D6 papers and the additions rated A are
  approved for Zotero; the sixteen scikit-ai gaps are to be filed now.
- **Huyen's *AI Engineering*** cannot be mapped without a PDF; the record names it but no section depends on it.
- **Zotero was closed** while this record was written. The tables of contents were read from the stored PDFs with
  the library untouched; re-run `zotero_get_pdf_outline` on the six books if a check through the MCP tools is wanted.
- **Sources to approve:** 27 D6 papers missing from the library, 6 D6 papers in the library without a PDF, and 83
  additions (A1-A83), all in `openspec/changes/fundamentals-of-ai-tutorial/references-proposal.md`.
- **scikit-ai:** the fifteen gaps of the "Gaps with no issue yet" column were filed on 2026-11-30 as #33-#47 (see
  the note under the scikit-ai table).
