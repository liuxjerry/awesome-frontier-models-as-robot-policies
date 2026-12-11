# Awesome Frontier Models (LLMs / VLMs) as Robot Policies [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

![entries](https://img.shields.io/badge/entries-256-blue?style=flat-square) ![newest](https://img.shields.io/badge/newest%20entry-2026--12--09-green?style=flat-square) ![license](https://img.shields.io/badge/license-CC0--1.0-lightgrey?style=flat-square)

> **Can a general-purpose frontier model (GPT, Claude, Gemini, Qwen…) *be* the robot policy, and if so, what is left for the learned System 1?**
>
> A curated, data-driven list of papers, reports, benchmarks and critiques on frontier LLMs/VLMs controlling robots directly, through code, or on top of learned low-level controllers. Every entry records **what sits below the frontier model**, **how success was judged**, and **how fast and expensive it is**.

<p align="center"><img src="assets/question-in-one-picture.jpg" width="100%" alt="The question in one picture. Left, classic dual-system VLA: System 2, an onboard VLM at about 1 to 10 Hz, passes a latent or subtask to System 1, a learned policy at 50 to 200 Hz, which drives System 0, joint and torque control. Right, frontier model as policy (2026): a cloud frontier model at about 0.05 to 0.5 Hz emits code, end-effector waypoints or skill calls to System 1, which is either a learned VLA or WAM, or nothing, above System 0: IK, tracker and reflexes."></p>

<details><summary>Text version of the figure</summary>

```text
         classic dual-system VLA                      frontier model as policy (2026)       
 +--------------------------------------+      +-------------------------------------------+
 | System 2   VLM, ~1-10 Hz, onboard    |      | Frontier model (cloud), ~0.05-0.5 Hz      |
 |    | latent / subtask                |      |    | code / EEF waypoints / skill calls   |
 | System 1   learned policy, 50-200 Hz | ---> | System 1?  learned VLA/WAM  -or-  nothing |
 |    |                                 |      |    |                                      |
 | System 0   joint / torque control    |      | System 0   IK / tracker / reflexes        |
 +--------------------------------------+      +-------------------------------------------+
```

</details>

**Scope.** In: a general-purpose model that was *not* trained for robotics acts as, or directly steers, the policy. Also in, as context: the dual-system VLAs being challenged, the benchmarks both sides are scored on, and critiques. Out: robot-specific VLAs with no frontier-model angle, and pure task planners with no closed-loop control.

<a id="latest-updates"></a>
## 📰 Latest updates

- **2026-12-11** · ➕ [silos-0](#silos-0), [Robot Daily Exam (RDE)](#robot-daily-exam), [MobileRUA](#mobilerua), [PyRUA-Dex](#pyrua-dex), [Dataset as Policy (DaP)](#dataset-as-policy), [SpecRUA](#specrua), [RoboLive / Latent2Target](#robolive), [CaP-Safe](#cap-safe), [Phycoder / SPARK](#phycoder), [EDIT](#edit-weight-space), [RoboExam](#roboexam), [RoboEscape (dual-system)](#roboescape-dual) · ✏️ [FlashRUA](#flashrua) · TabTabTab's silos-0, an off-the-shelf GPT-6.1 Sol driving analytic motion tools with no trained weights, now tops the RoboLab-120 leaderboard at 89.2% (1,070/1,200), ahead of AMP1's 86.0%. · <sub>38 candidates screened</sub>
- **2026-12-10** · ➕ [Robota-RSI](#robota-rsi), [Kinex](#kinex), [PhysGuide](#physguide), [PreFlight](#preflight), [AgentMimic](#agentmimic), [SyncWorld](#syncworld), [LoopVLN](#loopvln), [AgentHOI](#agenthoi), [Code as DAgger](#code-as-dagger), [HexaShell + VLA Monitor hybrid](#hexashell-vla-monitor), [Patch, Don't Retrain](#patch-dont-retrain), [FlashRUA](#flashrua) · Robota-RSI has a coding agent self-improve one shared robot harness with weights fixed, raising Claude Opus 5.5 from 9.1% to 49.4% on 34 RoboDojo configurations and GPT-6.2 Astra from 40.0% to 65.3% when transferred unchanged. · <sub>23 candidates screened</sub>
- **2026-12-09** · ➕ [Thinking Faster (bicycle G1)](#thinking-faster), [CARIO](#cario), [ToaSt (Touch as a State)](#toast-touch-as-state), [R²SI](#r2si), [RUAcc-3D](#ruacc-3d), [EVA (sparse planning)](#eva-sparse-planning), [RoboShadow](#roboshadow), [RoboDeliberator](#robodeliberator), [e2RUA](#e2rua), [PhysicalHarm](#physicalharm), [SHARD](#shard-jailbreak), [RoboMetriX](#robometrix) · 🏁 [Thinking Faster (bicycle G1)](#thinking-faster) (added) · Thinking Faster changes only the clock: Claude Opus 5.5 rides a simulated bicycle slalom with time frozen (5 of 9) but never in real time, while its written-and-practiced controllers beat PPO on held-out rides (122 vs 95 of 126). · <sub>33 candidates screened</sub>
- **2026-12-08** · ➕ [BennuFork (Sprout-and-Graft)](#bennufork), [Genie Master-Harness](#genie-master-harness), [Cléo (robot-dev agent)](#cleo-robot-dev), [SpecMotion](#specmotion), [RoboWild](#robowild) · BennuFork's forked coding agents write frozen RoboDojo controllers that call no model at inference and self-test at 86.4 / 81.0% (official board 80.09 / 73.38%), showing frontier compute can move from inference to development time. · <sub>19 candidates screened</sub>
- **2026-12-07** · ➕ [Ember-0 (XDOF)](#xdof-ember-0) · XDOF's Ember-0 real-robot benchmark scores ten frontier models on 16 bimanual tasks; GPT-6.2 Astra leads at 41.2% overall task success, with no VLA baseline. · <sub>12 candidates screened</sub>
- **2026-12-06** · ➕ [Agentic Policies: A Tutorial](#agentic-policies-tutorial), [When the LLM Becomes the Policy (Voxel51 primer)](#voxel51-agentic-robotics-primer) · Virginia Tech's Agentic Policies tutorial gives step-by-step code for building an off-the-shelf-model robot policy and its harness, with chapters on grounding, learning without retraining and safety. · <sub>7 candidates screened</sub>
- **2026-12-05** · ➕ [Fast-RUA](#fast-rua), [ManipISA](#manipisa), [SnowBall](#snowball), [CARE-VLA](#care-vla), [InSync](#insync), [ADLIB](#adlib), [PAT](#pat-local-agent), [Agentic Hill Climbing (Agentic TTPO)](#agentic-hill-climbing), [Agentic Data Curation](#agentic-data-curation), [Visual Attacks on Robot Agents](#visual-attacks-robot-agents), [3DWorld-Nav (World as Interface)](#world-as-interface), [HHH Robots](#hhh-robots) · ✏️ [RoboDojo](#robodojo) · Anthropic's HHH Robots finds Claude models acting as the policy of a simulated mobile manipulator fail safety scenarios they pass as text (Opus 5.5 lets a pan catch fire in 78 of 100 runs), so text-only evaluations overestimate physical-AI safety. · <sub>45 candidates screened</sub>
- <sub>Older: [data/changelog.json](data/changelog.json)</sub>

## Contents

- [📰 Latest updates](#latest-updates)
- [🏁 Milestones](#milestones)
- [📊 Leaderboards: who measured what](#leaderboards)
- [🗂️ At a glance: what sits below the frontier model?](#at-a-glance)
- [🎯 Frontier Model as Direct Policy](#direct) (17)
- [🧑‍💻 Agentic & Code-Writing Policies](#agentic) (43)
- [🎛️ Frontier Model over a Learned System 1 / System 0](#orchestrated) (35)
- [📈 Getting Better Without Weight Updates](#self-improving) (42)
- [⚡ Making It Fast & Cheap](#fast) (18)
- [🧠 The Incumbent: Dual-System VLAs](#dual-system) (18)
- [📊 Benchmarks & Evaluation Reports](#benchmarks) (51)
- [🔍 Analyses, Critiques & Reproducibility](#critiques) (12)
- [🗺️ Surveys, Essays & Perspectives](#perspectives) (15)
- [🏛️ Foundations (pre-2025)](#foundations) (5)
- [Legend](#legend) · [Maintenance](#how-this-list-is-maintained) · [Related lists](#related-lists) · [Contributing](#contributing) · [Citation](#citation)

<a id="milestones"></a>
## 🏁 Milestones

| Date | Work | Why it matters |
|---|---|---|
| 2022-09-16 | [Code as Policies](#code-as-policies) | Introduced code as the interface between an LLM and a robot. |
| 2025-02-20 | [Helix](#helix) | Popularized the 'System 1 / System 2' framing for robot foundation models. |
| 2026-01-28 | [FAEA](#faea) | Early evidence that unmodified coding-agent infrastructure transfers to manipulation. |
| 2026-03-23 | [CaP-X](#cap-x) | The shared benchmark that made agent-vs-VLA comparisons routine. |
| 2026-06-18 | [ENPIRE](#enpire) | An alternative answer: the frontier model builds System 1 instead of replacing it. |
| 2026-07-09 | [Harness VLA](#harness-vla) | The canonical 'keep System 1 for contact' design. |
| 2026-07-09 | [Claude on robotics](#anthropic-robotics) | Direct evidence that a frontier model on top of System 1 can hurt in-distribution and help out-of-distribution. |
| 2026-09-07 | [Robot-Use Agents](#isola-rua) | Named and framed the 'robot-use agent' paradigm. |
| 2026-09-21 | [LLM as Policy on RoboDojo](#robodojo-astra) | First time an LLM topped a public robot-policy leaderboard. |
| 2026-09-24 | [RACaP](#racap) | One of the first concrete distillations of a frontier-agent policy into a small on-robot model. |
| 2026-10-01 | [OpenRUA](#openrua) | Showed that bespoke harness engineering may be unnecessary: native ROS 2 is enough. |
| 2026-10-14 | [Astranomy](#astranomy) | First controlled study comparing the three roles a frontier model can take: direct, agentic, and orchestrator. |
| 2026-10-18 | [Bitter Lesson → Robotics](#bitter-lesson-robotics) | First 'scaling-trend' measurement for frontier models as robot policies. |
| 2026-11-06 | [AMP1](#amp1) | A generalist model beats specialist VLAs and WAMs by a wide margin in the real world as well as in sim. |
| 2026-11-11 | [JustRUA](#justrua) | First controlled ablation showing which harness choices actually produce robot-use-agent gains. |
| 2026-11-13 | [ATLAS](#atlas) | Clearest example of a frontier agent steering a frozen System 0 rather than replacing it. |
| 2026-11-13 | [PEAR / RURL](#pear-rurl) | Robot use as an ordinary foundation-model post-training skill, with no general-capability regression. |
| 2026-11-14 | [RoboDojo leaderboard retest](#openrua-retest) | Benchmark-integrity wake-up call for LLM-as-policy leaderboards. |
| 2026-11-17 | [InteractVLA](#interactvla) | A richer System 2 → System 1 contract: geometric steering instead of language commands. |
| 2026-11-22 | [Astra on Codex (Robocurve)](#codex-vs-inspect-robots) | The top real-world RoboDojo-RC score (97%) came from swapping the harness, not the model: the same GPT-6.2 Astra had scored 65.7% under the benchmark's own harness. |
| 2026-11-23 | [RoboLiveMem](#robolivemem) | Paused-simulator results overstated frontier robot memory: with the world running instead of paused, the same 8 Claude and GPT models fell from 97% to 50% success (Claude Opus 5.5: 100% to 44%). |
| 2026-11-27 | [COMPASS](#compass) | Taking the frontier model out of the control loop made it usable on a real robot: the same GPT-6 Astra over the same frozen policy scored 46/60 when compiled once beforehand, 0/60 when queried every chunk. |
| 2026-11-27 | [Dex-S0](#dex-s0) | First controlled evidence that multi-finger dexterity needs a learned System 0 under the frontier model: driving the same GPT-6 Astra and Claude Opus 5.5 through Dex-S0 raised precision and tool-use success from 3% to 63%. |
| 2026-12-04 | [Thinking Faster (bicycle G1)](#thinking-faster) | Speed, not grounding, blocked frontier fast motor control: Claude Opus 5.5 finished 5 of 9 simulated bike slaloms with time frozen, none in real time, and its written controllers beat PPO on held-out rides (122 vs 95 of 126). |

<a id="leaderboards"></a>
## 📊 Leaderboards: who measured what

> Numbers are quoted from the cited source. 'measured_by' = whose run produced the number; 'source' = entry id where it is reported. Rows with different settings are NOT directly comparable; read the 'setting' column.

### RoboLab-120 (simulation, zero-shot, DROID-style arm)

| System | Model | Type | Success rate | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| silos-0 | GPT-6.1 Sol (high), off-the-shelf, tool harness | frontier: direct | **89.2%** | 1070 / 1200, 10 eps/task; leaderboard Score 94.4; up to 200 model calls/episode; modified gripper physics | RoboLab leaderboard | [silos-0](#silos-0) |
| AMP1 | frontier agent (board metadata: Gemini 4 Argon, Agentic harness) | frontier: agentic | **86.0%** | 2579 / 3000, 25 eps/task; leaderboard Score 93.5 | RoboLab leaderboard | [AMP1](#amp1) |
| AMP1 | frontier agent (best config) | frontier: agentic | **85.6%** | zero-shot | Apple (AMP1) | [AMP1](#amp1) |
| SOLVE + experience | GPT-6 Astra | frontier: direct | **84.5%** | 120 tasks × 5 episodes (600), no guides; first rollout without notes 79.8% | Li et al. (SOLVE) | [SOLVE](#solve) |
| Embo-Harness | GPT-6-Astra (xhigh) + VLA refinement | frontier: direct | **83.3%** | full RoboLab-120, zero-shot; Score 89.2; episodes per task not stated | Wu et al. (Embo-Harness) | [Embo-Harness](#embo-harness) |
| Astra — Agentic | GPT-6 Astra (Codex) | frontier: agentic | **74.8%** | 5 seeds/task | NVIDIA (Astranomy) | [Astranomy](#astranomy) |
| Direct policy | GPT-6.1 Sol (medium effort) | frontier: direct | **70.7%** | same 15-task subset, 10 eps/task; + SyncWorld imagination 67.3%, + oracle previews 69.3%; not the full 120-task eval | Yang et al. (SyncWorld) | [SyncWorld](#syncworld) |
| Astra — Orchestrated | GPT-6 Astra + Cosmos3-Nano-Policy | frontier over System 1 | **66.5%** | 5 seeds/task | NVIDIA (Astranomy) | [Astranomy](#astranomy) |
| Astra — Direct (EEF) | GPT-6 Astra | frontier: direct | **66.3%** | 5 seeds/task | NVIDIA (Astranomy) | [Astranomy](#astranomy) |
| SenseNova-RoboRSI | GPT-6-Astra (per Embo-Harness) | frontier: self-improving | **57.1%** | 685 / 1200, 10 eps/task; leaderboard Score 69.9 | RoboLab leaderboard | [Embo-Harness](#embo-harness) |
| Direct policy + SyncWorld imagination | GPT-6.1 Sol (low effort) | frontier: direct | **51.3%** | 15-task subset, 10 eps/task (77/150); oracle simulator previews 62.0%; not the full 120-task eval | Yang et al. (SyncWorld) | [SyncWorld](#syncworld) |
| Lakeside | LWM | learned System 1 | **51.0%** | 1531 / 3000, 25 eps/task; leaderboard Score 65.3; best learned policy on the board | RoboLab leaderboard | [RoboLab](#robolab) |
| Fast-RUA (SFT + LIBERO RL) | Qwen3.8-27B (post-trained on GPT-6 Astra traces) | open model: post-trained agentic | **50.8%** | held-out zero-shot, 120 tasks × 2 seeds, default layouts; SFT only 42.1%; base model + harness 20.0% (5.4% without harness, per PEAR) | RobotEra (Fast-RUA) | [Fast-RUA](#fast-rua) |
| π0.5 | VLA | learned System 1 | **49.2%** | leaderboard number cited by AMP1 | RoboLab leaderboard (via AMP1) | [AMP1](#amp1) |
| FLUX 3 Action | WAM | learned System 1 | **42.9%** | leaderboard number cited by AMP1 | RoboLab leaderboard (via AMP1) | [AMP1](#amp1) |
| Direct policy | GPT-6.1 Sol (low effort) | frontier: direct | **42.0%** | 15-task subset, 10 eps/task from fixed default scenes (63/150), Astranomy direct-policy interface; not the full 120-task eval | Yang et al. (SyncWorld) | [SyncWorld](#syncworld) |
| InSync | Qwen3.5-4B (RL-trained) + frozen Cosmos3-Nano-Policy | frontier over System 1 | **40.8%** | vague instructions, 120 tasks × 3 trials; native Cosmos3 reasoner 28.6%; π0.5-trained planner transferred zero-shot 35.8% | Yu et al. (InSync) | [InSync](#insync) |
| Direct policy + SyncWorld imagination | Claude Opus 5.5 (medium effort) | frontier: direct | **39.3%** | 15-task subset, 10 eps/task (59/150); oracle simulator previews 40.7%; not the full 120-task eval | Yang et al. (SyncWorld) | [SyncWorld](#syncworld) |
| Cosmos3-Nano-Policy | WAM (DROID-finetuned) | learned System 1 | **36.8%** | 5 seeds/task | NVIDIA (Astranomy) | [Astranomy](#astranomy) |
| PAT | Qwen3.8-27B (distilled from GPT-5.5) + self-bootstrapped π0.5 | frontier over System 1 | **33.3%** | default instructions, 120 tasks × 3 episodes; frozen π0.5 under same orchestrator 26.4%; 10 eps/task 32.9% vs 26.3% | Lin et al. (PAT) | [PAT](#pat-local-agent) |
| InSync | Qwen3.5-4B (RL-trained) + frozen π0.5 | frontier over System 1 | **30.3%** | vague instructions, 120 tasks × 3 trials; planner trained on 23 tasks; zero-shot Qwen3.5-4B 13.9%; GRPO 25.6% | Yu et al. (InSync) | [InSync](#insync) |
| VoLo | Claude Opus 4.6 + π0.5 | frontier over System 1 | **29.5%** | vague instructions; official number or reimplementation as reported in InSync Table 2 | as reported by Yu et al. (InSync) | [InSync](#insync) |
| VoLo | agentic VLA (LM not named on the board; Claude Opus 4.6 + π0.5 per InSync) | frontier over System 1 | **28.2%** | 339 / 1200, 10 eps/task, default instructions, Score 44.1 (Systems track) | RoboLab leaderboard | [RoboLab](#robolab) |
| π0.5 | VLA | learned System 1 | **28.0%** | 5 seeds/task | NVIDIA (Astranomy) | [Astranomy](#astranomy) |
| π0.5 | VLA | learned System 1 | **28.0%** | 336 / 1200, 10 eps/task; leaderboard Score 43.4 | RoboLab leaderboard | [RoboLab](#robolab) |
| π0.5 | VLA | learned System 1 | **23.9%** | default instructions, 120 tasks × 3 episodes | Lin et al. (PAT) | [PAT](#pat-local-agent) |
| Cosmos3-Nano-Policy | WAM | learned System 1 | **20.6%** | vague instructions, 120 tasks × 3 trials | Yu et al. (InSync) | [InSync](#insync) |
| Direct policy | Claude Opus 5.5 (medium effort) | frontier: direct | **18.7%** | 15-task subset, 10 eps/task from fixed default scenes (28/150), Astranomy direct-policy interface; not the full 120-task eval | Yang et al. (SyncWorld) | [SyncWorld](#syncworld) |
| π0.5 | VLA | learned System 1 | **17.8%** | vague instructions, 120 tasks × 3 trials | Yu et al. (InSync) | [InSync](#insync) |

> π0.5 appears twice: 49.2% (leaderboard, cited by AMP1) vs 28.0% (Astranomy's own run). That 21-point gap on one benchmark is why every row says who measured it. Top of the board since 2026-12-11: TabTabTab's silos-0 (off-the-shelf GPT-6.1 Sol with analytic motion tools) at 89.2% (10 eps/task), ahead of AMP1 at 86.0% (25 eps/task).

### RoboDojo (simulation, 42 tasks)

| System | Model | Type | Success rate / robodojo score | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| HexaShell* | not stated on the board (README tests GPT-6.2 Astra and GPT-6 Astra) | frontier: agentic | **87.52% SR · Score 89.80** | official agent track, Avg. (w/o Open); starred for evaluation-tuned thresholds | RoboDojo leaderboard (contributed by HexaFuture) | [HexaShell](#hexashell) |
| AMP1+ (after practice) | frontier agent + memory | frontier: agentic + memory | **84.1% SR** | few-shot practice, no weight updates | Apple (AMP1) | [AMP1](#amp1) |
| KARD (RSI) | GPT-6 Astra (xhigh) | frontier: self-improving | **82.8% SR · Score 87.60** | authors' local evaluation, 54 task variants × 5 layouts (270 episodes), five-dimension mean incl. Open; predates the 14 Nov agent-track rules; median two practice episodes | KnowinAgent team (KARD) | [KARD (KnowinAgent-for-RoboDojo)](#kard) |
| BennuFork | frozen code written by coding agents (not named); 0 LLM/VLM calls at inference | frontier-developed code | **81.0% SR · Score 86.4** | authors' self-test on public seed-2 layouts with the official protocol, all 54 task variants (2,100 episodes), five-group mean incl. Open; not an official evaluation; best official entry in their 2026-11-03 table Q0-Preview 74.2 / 68.9% | Sun et al. (BennuFork) | [BennuFork (Sprout-and-Graft)](#bennufork) |
| Kinex (Code-as-Skill) | GPT-6.2 Astra (xhigh) | frontier: self-improving code | **79.76% SR** | all 42 tasks x 2 layouts (seed 0) = 84 episodes, RGB only, stepped execution, official evaluator; library evolved across RoboDojo tasks; USD 1.55 per episode | Gao et al. (Kinex) | [Kinex](#kinex) |
| Mibot-RUA* | GPT-6 Astra (per adapter PR) | frontier: self-improving | **79.33% SR · Score 83.94** | official leaderboard agent track, Avg. (w/o Open); starred: task-specific briefs, skills, experience and scene priors beyond the official Detail Description | RoboDojo leaderboard (contributed by Xiaomi Robotics) | [Mibot-RUA](#mibot-rua) |
| Kinex (Basic, raw primitives) | GPT-6.2 Astra (xhigh) | frontier: agentic | **77.38% SR** | same 84 episodes, empty library, zero-shot; USD 1.11 per episode; medium effort 47.62% | Gao et al. (Kinex) | [Kinex](#kinex) |
| GR00T 2 SFT + RL + Agent | unnamed frontier coding agent (System 2) + GR00T 2 WAM | frontier over System 1 | **75.8% SR** | layout bank 0 only, 50 held-out seeds per task; per-task default executor (ASPIRE program or GR00T 2) chosen on development seeds; SFT + Agent 72.3% | NVIDIA (GR00T 2) | [GR00T 2 (Agentic)](#gr00t-2-agentic) |
| OpenRUA (rerun) | GPT-6.2 Astra (xhigh) | frontier: agentic | **75.00% SR** | same 84 episodes, depth disabled; USD 2.72 per episode | Gao et al. (Kinex) | [Kinex](#kinex) |
| SOLVE* | not stated on the board (paper: GPT-6 Astra xhigh) | frontier: direct | **74.96125% SR · Score 79.4975** | official leaderboard agent track, Avg. (w/o Open); starred: 'Task-specific solution guides in the prompt' beyond the official Detail Description | RoboDojo leaderboard (contributed by NVIDIA) | [SOLVE](#solve) |
| SOLVE + experience | GPT-6 Astra (xhigh) | frontier: direct | **74.5% SR · Score 78.9** | official evaluation, seed 3, 2,100 episodes (50 per task); per-task rules distilled from rollouts; GPT-6.1 Sol 68.0% (2 seeds × 5 eps/task) | Li et al. (SOLVE) | [SOLVE](#solve) |
| uni-robot-agent (rerun) | GPT-6.2 Astra (xhigh) | frontier: agentic | **73.81% SR** | same 84 episodes, RGB only; USD 5.31 per episode | Gao et al. (Kinex) | [Kinex](#kinex) |
| LEAP-Harness | Claude Opus 5.5 | frontier: agentic | **73.8% SR** | 42 tasks, one seed, 10 episodes per task (420); leaderboard baselines not rerun | Fan et al. (LEAP) | [LEAP (Lean-as-Policy)](#leap-lean-as-policy) |
| BennuFork* | frozen code written by coding agents (not named); 0 LLM/VLM calls at inference | frontier-developed code | **73.38% SR · Score 80.09** | official leaderboard agent track, Avg. (w/o Open); starred: 'Instruction-routed task-specific skills, controllers, and action graphs' | RoboDojo leaderboard (contributed by RoboScience) | [BennuFork (Sprout-and-Graft)](#bennufork) |
| Boundary-Aware Policy Learning | Claude Opus 5.5 (high) + boundary-trained π0.5 | frontier over System 1 | **69.2%** | 26 Generalization/Memory/Open-vocabulary tasks only, 10 episodes per task; Harness VLA (VPP2) 40.8% under the same subset | Fang et al. (Boundary-Aware) | [Boundary-Aware Policy Learning](#boundary-aware-policy) |
| Harness² | GPT-6 Astra (xhigh) + agent-trained skills (built by Claude Opus 5.5) | frontier: self-improving | **69.0% SR** | 8 fine-grained tasks only, 165 episodes per task (seeds 0–2); best previous per-task leaderboard result 38.5%; Astra direct control 0% | Li et al. (Harness²) | [Harness²](#harness-squared) |
| Robota-Harness (direct transfer) | GPT-6.2 Astra (high); harness learned with Claude Opus 5.5 | frontier: self-improving | **65.3% SR · task score 0.717** | 34-configuration subset, not the official 42-task eval: 27 of 42 tasks kept after the authors' physics review + 7 randomized variants = 34 configurations, 10 episodes each (340); layouts seen during development; native success criteria; no Astra-specific RSI; Astra without harness 40.0% / 0.474 | NVIDIA (Robota-RSI) | [Robota-RSI](#robota-rsi) |
| Claude Fable 5.2 | Claude Fable 5.2 (Max effort) | frontier: model launch | **64.9% avg SR** | Anthropic's internal run, same harness for all models (undisclosed); highest available effort | Anthropic | [Claude Fable 5.2 (RoboDojo Sim)](#claude-fable-5-2) |
| R²SI (frozen final system) | GPT-6 Astra (high; xhigh first two decisions) + authors' RoboDojo-trained reactive policy | frontier: self-improving | **63.13% SR · Score 70.85** | authors' evaluation with the official RoboDojo client on held-out layouts, 46 non-Open variants, equal-weight Overall without Open; episodes per variant not stated; initial system 56.69; Open (8 tasks held out of revision) 69.13 / 60.00%; leaderboard WorldScape-R²SI (= R2SI-preview) 45.93 / 37.31% | Zhang et al. (R²SI) | [R²SI](#r2si) |
| X-Harness (model pool, Semi-online rescue) | Claude Opus 5.5 + GPT-6 Astra + Gemini 4 Argon over WALL-OSS-1.0-lite | frontier over System 1 | **62.2%** | Pure-RGB RoboDojo, 42 tasks × 20 layouts (seed 0), five-axis macro mean; code evolved on training layouts; WALL-OSS-1.0-lite official 35.0 | Lai et al. (X-Harness) | [X-Harness](#x-harness) |
| PhysEvo | Astra (frozen) | frontier: self-improving | **62.00% SR · Score 68.14** | held-out layouts; retained task-specific deployment versions; five-dimension weighting | Tian et al. | [PhysEvo](#physevo) |
| Next-Manip | GPT-6 Astra (medium) + Simate VLA, GPT-6 Luna allocator | frontier over System 1 | **59.58% SR · Score 67.88** | 12 representative tasks only (3 per Generalization/Precision/Long-Horizon/Memory), 20 trials per task; published standalone Astra 14.83% and Simate 38.56% on the same 12 tasks | Liu et al. (Next-Manip) | [Next-Manip](#next-manip) |
| Code as DAgger (Ours+): π0.5 trained on expert + agent-program recovery data | π0.5 (recovery programs written by GPT-6 Astra xhigh via Codex) | learned System 1 | **59.3% SR · Score 61.9** | 6 tasks only (Pour Liquid into Cup, Stack Blocks, Push T, Stack Bowls, Sort Nesting Dolls, Make Toast) × Clean/Random, seed-2 layouts, 25 episodes per task and condition (300); 60k updates; not the official 42-task evaluation | Zhou et al. (Code as DAgger) | [Code as DAgger](#code-as-dagger) |
| ReWeave | GPT-6.1 Sol (xhigh) controller + frozen π0.5 | frontier: self-improving | **58.25% SR · Score 63.43** | 42 tasks, held-out seeds 1–10, native step limits; harness optimized on seed 0 (≤10 rounds per task); seed harness H0 25.50% | Xu et al. (ReWeave) | [ReWeave](#reweave) |
| ManipISA | GPT-6 Astra (high) | frontier: agentic | **57.14% SR · Score 61.31** | full 42 tasks × 3 seeds; same no-privileged-input profile; weighted average; CPS $17.8981 | Ye et al. (ManipISA) | [ManipISA](#manipisa) |
| SnowBall | GPT-6 Astra (execution) + GPT-6.1 Sol (memory agent) | frontier: self-improving | **56.50% SR · Score 62.91** | full 42 tasks × 50 rounds (2,100 episodes), five-dimension equal-weight macro average; pooled 55.57%; calibrated RGB-D; library empty at each round start and shared across the 42 tasks; evaluator verdict withheld | Lou et al. (SnowBall) | [SnowBall](#snowball) |
| Genie Master-Harness | coding agent (Codex + GPT-5.6 Sol by default) + fine-tuned policies | frontier over System 1 | **56.42% SR · Score 61.90** | authors' evaluation summary, five-dimension equal-weight mean; task programs revised by recursive self-improvement; PyRUA-Lean 50.35% / 55.26 from the leaderboard in the same table | Song et al. (Genie Master-Harness) | [Genie Master-Harness](#genie-master-harness) |
| Agent-as-Policy* | not stated on the board | frontier: agentic | **54.88% SR · Score 62.36** | official leaderboard agent track, Avg.; starred by RoboDojo for task-specific information beyond the official Detail Description | RoboDojo leaderboard (contributed by Realworld Labs) | [AGP](#agent-as-policy) |
| UniCraft (frozen skills) | GPT-6 Astra (high effort, Codex harness) | frontier: self-improving code | **54.8% SR (115/210)** | zero-shot transfer of skills learned on other benchmarks; seed and layout 0, 42 tasks × 5 rollouts | Wang et al. (UniCraft) | [UniCraft](#unicraft) |
| ManipISA | Claude Fable 5.2 (high) | frontier: agentic | **54.76% SR · Score 61.67** | full 42 tasks × 3 seeds; CPS $11.0996 | Ye et al. (ManipISA) | [ManipISA](#manipisa) |
| Direct (EEF) | Claude Fable 5.2 (high) | frontier: direct | **53.33% SR · Score 55.67** | authors' local run, all scored episodes (seeds per task not stated); Long-Horizon 0.00%; CPS $5.0978 | Ye et al. (ManipISA) | [ManipISA](#manipisa) |
| PreFlight (over frozen pi0.5) | GPT-Astra-Medium | frontier over System 1 | **52.41%** | authors' run on all 54 configurations of the official catalog (Generalization 24 canonical/random variants, Memory 6, Precision 8, Long-Horizon 8, Open 8), 10 episodes each = 283/540 success; 50.43% (232/460) without Open; not an official leaderboard evaluation, no score reported | Meituan (PreFlight authors) | [PreFlight](#preflight) |
| AoG | GPT-6 Astra (xhigh) + frozen VPP2 WAM | frontier over System 1 | **50.57% SR · Score 57.26** | 42 tasks × 50 eps; harness frozen after 5 self-improvement rounds; world keeps running while the agent reasons | Cui et al. (AoG) | [Agent on Guard (AoG)](#agent-on-guard) |
| Robota-Harness | Claude Opus 5.5 | frontier: self-improving | **49.4% SR · task score 0.549** | 34-configuration subset, not the official 42-task eval: 27 of 42 tasks kept after the authors' physics review + 7 randomized variants = 34 configurations, 10 episodes each (340); layouts seen during development; native success criteria; pretrained harness 38.5%; Opus without harness 9.1% / 0.117 | NVIDIA (Robota-RSI) | [Robota-RSI](#robota-rsi) |
| InteractVLA | VL agent + steerable VLA | frontier over System 1 | **48.62%** | with recursive self-improvement | Zhao et al. | [InteractVLA](#interactvla) |
| SEEK (10 attempts) | GPT-6 Astra (xhigh) | frontier: self-improving | **48.0% SR · Score 54.4** | 42 tasks, 50 evaluation episodes per task after 10 evolution attempts; no carryover 19.7% SR · 27.0 | Guan et al. (SEEK) | [SEEK](#seek) |
| GR00T 2 SFT + RL (standalone) | world action model | learned System 1 | **40.8% SR** | layout bank 0, same protocol as the agentic rows; SFT alone 35.2% (official three-bank 35.5%) | NVIDIA (GR00T 2) | [GR00T 2 (Agentic)](#gr00t-2-agentic) |
| No harness (PEAR prompt, per-arm EEF actions) | GPT-6.2 Astra (high) | frontier: direct | **40.0% SR · task score 0.474** | same 34-configuration subset, 340 episodes, local reproduction | NVIDIA (Robota-RSI) | [Robota-RSI](#robota-rsi) |
| Claude Opus 5.5 | Claude Opus 5.5 (Max effort) | frontier: model launch | **39.4% avg SR** | Anthropic's internal run, same harness for all models (undisclosed); highest available effort | Anthropic | [Claude Fable 5.2 (RoboDojo Sim)](#claude-fable-5-2) |
| SCAR (failure restart) | strategy agent (model not named in sim) | frontier: agentic | **36.12% macro SR** | 54 task configurations, seeds 0–2; before failure restart 34.37% | Rao et al. (SCAR) | [SCAR](#scar) |
| Gemini 4 Argon | Gemini 4 Argon (High effort) | frontier: model launch | **34.2% avg SR** | Anthropic's internal run, same harness for all models (undisclosed); highest available effort | Anthropic | [Claude Fable 5.2 (RoboDojo Sim)](#claude-fable-5-2) |
| ManipISA | DeepSeek Flash (high) | open model: agentic | **32.65% SR · Score 39.18** | full 42 tasks × 10 seeds (438 attempts incl. 18 reruns); RGB + calibration + robot state, no depth, hidden poses or verifier feedback; weighted average; CPS $0.4592; RoboProbe direct DeepSeek Flash 1.92% | Ye et al. (ManipISA) | [ManipISA](#manipisa) |
| VPP2 (standalone) | world action model | learned System 1 | **32.26% SR · Score 39.26** | same protocol, AoG's baseline table | Cui et al. (AoG) | [Agent on Guard (AoG)](#agent-on-guard) |
| GPT-6 Astra | GPT-6 Astra (Max effort) | frontier: model launch | **29.8% avg SR** | Anthropic's internal run, same harness for all models (undisclosed); highest available effort | Anthropic | [Claude Fable 5.2 (RoboDojo Sim)](#claude-fable-5-2) |
| ORA + tool layer (RUAcc-3D) | DeepSeek-V4.1-Flash (low effort, open) | open model: agentic | **29.4% SR · Score 34.5** | authors' run, 42 tasks × 3 seeds × 2 layouts (252 cells; 4 missing cells scored zero), official leaderboard aggregation; original ORA with the same model 11.1% / 14.9 | Zhou et al. (RUAcc-3D) | [RUAcc-3D](#ruacc-3d) |
| X-Harness (Offline) | Claude Opus 5.5 over π0.5 | frontier over System 1 | **28.1%** | 42 tasks, 2D detections only, 8 evolution rounds, 0 test-time VLM calls; π0.5 official 6.9 / rerun 9.6 | Lai et al. (X-Harness) | [X-Harness](#x-harness) |
| AMP1 (zero-shot) | frontier agent | frontier: agentic | **26.4% SR** | zero-shot | Apple (AMP1) | [AMP1](#amp1) |
| π0.5 (expert demonstrations only) | π0.5 | learned System 1 | **25.7% SR · Score 28.5** | same 6-task subset × Clean/Random, seed-2 layouts, 25 episodes per task and condition; 100 expert trajectories per task and condition, 20k updates | Zhou et al. (Code as DAgger) | [Code as DAgger](#code-as-dagger) |
| ManipISA | Qwen3.8-Flash-Next (xhigh, open) | open model: agentic | **24.60% SR · Score 29.80** | full 42 tasks × 3 seeds; CPS $0.6509; uni-robot-agent with same model 25.00% (published) | Ye et al. (ManipISA) | [ManipISA](#manipisa) |
| LLM as policy | GPT-6 Astra | frontier: direct | **22.48% SR · Score 28.97** | official 50 eps/task | Zhang et al. | [LLM as Policy on RoboDojo](#robodojo-astra) |
| ORA (original) | DeepSeek-V4.1-Flash (low effort, open) | open model: agentic | **11.1% SR · Score 14.9** | same 252 cells and aggregation as the tool-layer row | Zhou et al. (RUAcc-3D) | [RUAcc-3D](#ruacc-3d) |
| pi0.5 (native, frozen checkpoint) | pi0.5 | learned System 1 | **10.00%** | authors' matched run, same 54 configurations x 10 episodes = 54/540; not an official leaderboard evaluation | Meituan (PreFlight authors) | [PreFlight](#preflight) |
| LLM as policy | DeepSeek-Flash | frontier: direct | **1.92% SR** | 10 eps/task | Zhang et al. | [LLM as Policy on RoboDojo](#robodojo-astra) |
| LLM as policy | GPT-5.5 | frontier: direct | **0.88% SR** | official 50 eps/task | Zhang et al. | [LLM as Policy on RoboDojo](#robodojo-astra) |
| JustRUA | GPT-6 Astra | frontier: agentic (lean harness) | **Score 50.3** | no learned policy / self-improvement / task tuning; official L3 harness = 29.7 | Wang et al. | [JustRUA](#justrua) |
| uni-robot-agent | Qwen3.8-Flash-Next (open) | open model: agentic | **Score 31.39** | no privileged inputs | Yuan et al. | [uni-robot-agent](#democratizing-rua) |

> On the official leaderboard's agent track, HexaFuture's HexaShell* leads at Avg. (w/o Open) 89.80 / 87.52% (added 2026-11-30), ahead of Xiaomi Robotics' Mibot-RUA* (GPT-6 Astra) at 83.94 / 79.33%; RoboDojo stars both for evaluation-tuned or task-specific information beyond the agent-track rules. The Astra direct-policy entry ranked above all 40 public policies at the time. See Critiques for leaderboard entries that did not survive retesting.

### LIBERO-PRO (perturbed LIBERO)

| System | Model | Type | Success rate | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| ASPIRE | Claude Opus 5.5 | frontier: self-improving code | **99%** | all 80 tasks; with skill learning | NVIDIA GEAR | [ASPIRE](#aspire) |
| AMP1 | frontier agent | frontier: agentic | **95.2%** | zero-shot via CaP-Gym (project page) | Apple (AMP1) | [AMP1](#amp1) |
| OpenRUA | Claude Code + Opus 5 | frontier: agentic | **87.0%** | zero-shot | Chu et al. | [OpenRUA](#openrua) |
| RACaP | GPT-5.6 ReAct | frontier: agentic | **45.0%** | zero-shot | Li et al. | [RACaP](#racap) |
| PEAR / RURL | open 27B, RL in sim | open model: direct | **57.4%** | new task in familiar scene (π0.5: 0.75%) | Tang et al. | [PEAR / RURL](#pear-rurl) |
| UniCraft | GPT-6 Astra (high effort, Codex harness) | frontier: self-improving code | **86.00%** | pooled unseen scenarios and tasks after 3 learning epochs (X-VLA 96.00 in the same table) | Wang et al. (UniCraft) | [UniCraft](#unicraft) |
| ScaleVLA | DeepSeek-V4.1-Flash 552B (frozen) + action DiT | VLA with frontier backbone | **45.1%** | mean of three perturbation settings, 500 episodes per setting; smaller backbones at most 31.3% | Yu et al. (ScaleVLA) | [ScaleVLA](#scalevla) |
| SCOPE | GLM-5.3-Flash | frontier: self-improving code | **80.66%** | 6 Object/Goal/Spatial Pos & Task settings, mean of 3 runs | Shu et al. (SCOPE) | [SCOPE](#scope-program-edits) |
| SPARK | Qwen3.8-27B (4-bit, open) | open model: agentic | **75.1%** | 6 Object/Goal/Spatial Pos & Task settings, 50 eps/task, no practice; benchmark success check read to trigger retries (67.5% without) | Grant et al. (SPARK) | [SPARK](#spark-bt) |
| Recursia (frozen stack) | coding agent (not specified for sim) | frontier: self-improving code | **28.4% Pos · 53.4% Task** | LIBERO-Pro Long only, 10 tasks × 50 seeds per axis, zero-shot transfer | Chen et al. (Recursia) | [Recursia](#recursia) |
| Real2Worlds2Real (136-skill library) | GPT-6 Astra | frontier: self-improving code | **82.2%** | LIBERO-Pro Long only, 20 tasks (10 position, 10 task perturbation) × 50 held-out initial states; 52.9% with no skills; mean over all candidate programs 69.1% | Gu et al. (Real2Worlds2Real) | [Real2Worlds2Real](#real2worlds2real) |
| X-Harness (Offline) | Claude Opus 5.5 over π0.5 | frontier over System 1 | **95.4%** | 40 tasks × 4 shifts pooled; code evolved on training initial states; π0.5 rerun 58.6 | Lai et al. (X-Harness) | [X-Harness](#x-harness) |
| RegHarness | DeepSeek-Flash (run time); skills refined by Claude Opus 5.5 | frontier: self-improving code | **87.8% (158/180)** | 60 Object/Goal/Spatial tasks × initial states 0–2; state 0 used for development; task check read during execution | Liu et al. (RegHarness) | [RegHarness](#regharness) |
| RATs (rerun) | DeepSeek-Flash | frontier: agentic | **39.4% (71/180)** | same 180 paired trials as RegHarness | Liu et al. (RegHarness) | [RegHarness](#regharness) |
| RoboEvo² (hybrid) | GPT-6 Astra coding agent + agent-trained π0.5 | frontier: self-improving | **90.5%** | all 8 settings, 100 eps each on unseen initial states, after co-evolution; standalone policy 84.1% | Liu et al. (RoboEvo²) | [RoboEvo²](#roboevo2) |
| MARGIN | Claude Opus 5.5 | frontier: self-improving code | **98.2%** | all 80 tasks, eight-category mean (six-category 99.1%); ASPIRE incumbents plus margin-refined programs; authors' ASPIRE reproduction 98.175% on 4,000 held-out episodes | Duan et al. (MARGIN) | [MARGIN](#margin) |
| ReWeave | GPT-6 Astra (low) controller + frozen π0.5; harness optimized by GPT-6.1 Sol | frontier: self-improving | **98.75%** | 80 tasks, held-out seeds 1–10; harness optimized on seed 0 (≤10 rounds per task); seed harness H0 89.00% | Xu et al. (ReWeave) | [ReWeave](#reweave) |
| Skeptic | Qwen3.8-27B (open, FP8) | frontier: self-improving | **78.3%** | all 80 tasks, held-out seeds (50 per task), mean of 2 campaigns; ASPIRE with the same model 63.4% | Sun et al. (Skeptic) | [Skeptic](#skeptic) |
| MFM-VLA | GPT-6 Astra + fine-tuned π0.5 | frontier over System 1 | **69.8%** | full LIBERO-PRO, 8,000 episodes (50 inits per task); base π0.5 54.9%; with Code Policy extension 84.4%; zero-shot GPT-6 Astra 3.5% | Zheng et al. (MFM-VLA) | [MFM-VLA](#mfm-vla) |
| PCW | Qwen3.8-Flash (open) | open model: self-improving code | **89.4%** | 80 tasks, 50 held-out seeds per task, with self-improvement; ASPIRE with the same model 63.8% (authors' run) | Wang et al. (PCW) | [Predictive Code Worlds (PCW)](#predictive-code-worlds) |
| LEAP (one replan) | Claude Opus 5.5 | frontier: agentic | **95.0%** | 200 instances: 4 swap suites × 10 tasks × seeds 0–4; same model acting directly 48.0% | Fan et al. (LEAP) | [LEAP (Lean-as-Policy)](#leap-lean-as-policy) |
| STAGE | GPT-6 Astra (low) + frozen RLinf π0.5 + CaP | frontier over System 1 | **80.00%** | Long Task + Long Swap only, 10 tasks × 5 seeds each; reproduced RPent-Hybrid with the same VLM and VLA 54.00% | Sun et al. (STAGE) | [STAGE](#stage-vla-cap) |
| CaAP | DeepSeek-V4.1-Flash-1017 | frontier: self-improving code | **73.1%** | 60 tasks × 50 seeds, ever-success; frozen program after 15 online adaptation trials (~34 rollouts/task); zero-shot 53.9% ever / 49.6% final | Huang et al. (CaAP) | [CaAP](#caap) |
| ASPIRE (reproduction) | DeepSeek-V4.1-Flash-1017 | frontier: self-improving code | **45.2%** | same 60 tasks, ever-success, ~34-rollout cap | Huang et al. (CaAP) | [CaAP](#caap) |
| CARE-VLA | GPT-5.5 (Codex CLI, medium) + frozen π_RLinf | frontier over System 1 | **80.3%** | all 8 suites × 10 tasks × 10 seeds (800 episodes); read-only step-level bank from 80 reference episodes on non-evaluation seeds | Wang et al. (CARE-VLA) | [CARE-VLA](#care-vla) |
| Harness VLA (Codex) | Codex planner (GPT-5.5, medium per CARE-VLA) + frozen π_RLinf | frontier over System 1 | **72.1%** | all 8 suites, 10 tasks × 10 seeds; published number cited by CARE-VLA | Zhang et al. (Harness VLA), cited by CARE-VLA | [CARE-VLA](#care-vla) |
| Harness VLA (Claude Code) | Claude Code planner (model not stated) + frozen π_RLinf | frontier over System 1 | **82.4%** | all 8 suites, 10 tasks × 10 seeds; published number cited by CARE-VLA | Zhang et al. (Harness VLA), cited by CARE-VLA | [CARE-VLA](#care-vla) |
| π_RLinf (standalone) | VLA | learned System 1 | **50.0%** | all 8 suites; published number cited by CARE-VLA | Zhang et al. (Harness VLA), cited by CARE-VLA | [CARE-VLA](#care-vla) |
| InSync | Qwen3.5-4B (RL-trained on RoboLab) + frozen LIBERO π0.5 | frontier over System 1 | **27.9%** | Task + Position perturbations, 80 tasks × 10 initial states, zero-shot transfer from RoboLab; π0.5 alone 25.4% | Yu et al. (InSync) | [InSync](#insync) |
| π0.5 | VLA (LIBERO fine-tuned) | learned System 1 | **25.4%** | Task + Position perturbations, 80 tasks × 10 initial states | Yu et al. (InSync) | [InSync](#insync) |
| Genie Master-Harness | Codex + GPT-5.6 Sol + guidance-conditioned policy | frontier over System 1 | **60.38%** | 8 conditions (Spatial, Object, Goal, LIBERO-10 × position-swap and task perturbations), ten trials per task and condition; policy fine-tuned on LIBERO-40 only (base policy 10.75%) | Song et al. (Genie Master-Harness) | [Genie Master-Harness](#genie-master-harness) |
| SpecMotion (PMS) | claude-haiku-5-5 | frontier: agentic | **90.0%** | 5 hand-picked LIBERO-PRO tasks only, 50 trials per task, zero-shot; FSM interface with the same model 45.6% | Zhang et al. (SpecMotion) | [SpecMotion](#specmotion) |
| ORA + tool layer (RUAcc-3D) | DeepSeek-V4.1-Flash (low effort, open) | open model: agentic | **85.3% (682/800)** | 8 suites (spatial/object/goal/10 × task and swap) × 10 tasks × seeds 0–9; original ORA with the same model 83.0% (664/800) | Zhou et al. (RUAcc-3D) | [RUAcc-3D](#ruacc-3d) |
| EVA | Claude Opus 5.5 | frontier: direct | **83.2% (2,496/3,000)** | Object/Goal/Spatial × position and task perturbations, 500 shared scenes each (50 trials per task); standard control-step limits (280/300/220); success if goal predicate holds at any step | Wang et al. (EVA) | [EVA (sparse planning)](#eva-sparse-planning) |
| Guava (rerun) | Claude Opus 5.5 | frontier: agentic | **64.4% (1,931/3,000)** | same 3,000 paired scenes under Guava's native cap of 25 action decisions (mean 1,154 control steps); 0.1% within the standard control-step limits | Wang et al. (EVA) | [EVA (sparse planning)](#eva-sparse-planning) |
| EVA | Qwen3.5-4B (open) | open model: direct | **52.4% Pos · 56.7% Task** | same Object/Goal/Spatial position and task conditions, standard control-step limits, 50 trials per task | Wang et al. (EVA) | [EVA (sparse planning)](#eva-sparse-planning) |
| SpecRUA (ORA harness + drafter) | DeepSeek-V4.1-Flash (target) + Qwen3.6-35B-A3B (drafter) | frontier: agentic | **87.9%** | 240 cases (80 tasks x 3 seeds), 30 from each of the eight Swap and Task suites (Spatial, Object, Goal, 10); low reasoning effort; budgets 80 robot decisions / 400 model calls / 3,600 s per episode; sequential ReAct loop; simulator pacing not stated (latency estimated from traces with physics-engine motion durations) | SpecRUA authors (Nanjing University / UCSD) | [SpecRUA](#specrua) |
| ORA (preview harness) | DeepSeek-V4.1-Flash | frontier: agentic | **82.1%** | same 240 cases and seeds as SpecRUA row | SpecRUA authors (Nanjing University / UCSD) | [SpecRUA](#specrua) |
| RoboLive | Qwen3.8-Flash-Next | frontier: direct | **84.1%** | 500 s budget; 300 episodes over 15 suites (Spatial/Object/Goal x base + language/object/swap/task perturbations), unseen reset seeds, simulator running at 20 Hz against the wall clock and never paused; mean of three runs | RoboLive authors (UIUC) | [RoboLive / Latent2Target](#robolive) |
| OpenRUA | Gemini 4 Hydrogen | frontier: agentic | **59.0%** | 500 s budget; same 300 episodes, unpaused simulator; 0.0% within 100 s | RoboLive authors (UIUC) | [RoboLive / Latent2Target](#robolive) |
| Phycoder (from zero) | Phycoder (RL-trained Qwen3.8-27B) | RL-trained open model: direct | **62.4%** | zero-shot macro success, pure-URDF interface; 3.08 mean rounds per win; trial counts not reported | Phycoder authors (Tsinghua / Manifold AI) | [Phycoder / SPARK](#phycoder) |

> Papers use different LIBERO-PRO conditions and subsets. Treat as indicative, not a single leaderboard.

### AA-Robotics (real 6-axis arm, 8 tasks, human-graded)

| System | Model | Type | Score / 100 | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| Codex | GPT-6 Astra | frontier: agentic | **69.4** | high effort | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| Codex | GPT-6.1 Sol | frontier: agentic | **64.6** | high effort | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| Antigravity + Robotics plugin | Gemini 4 Hydrogen | frontier: agentic | **58** | not stated | Google (launch post; not yet on AA's own page) | [Gemini 4 Hydrogen](#gemini-4-hydrogen) |
| Antigravity | Gemini 4 Argon | frontier: agentic | **55.3** | high effort | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| Claude Code | Claude Opus 5.5 | frontier: agentic | **48.8** | high effort | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| Claude Code | Claude Fable 5.1 | frontier: agentic | **46.3** | high effort | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| not stated | GPT-6.2 Astra | frontier: agentic | **79** | not stated (AA's 2026-11-17 article; not yet on the AA-Robotics page) | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| not stated | GPT-6.2 Sol | frontier: agentic | **78** | not stated (AA's 2026-11-17 article; not yet on the AA-Robotics page) | Artificial Analysis | [AA-Robotics](#aa-robotics) |
| not stated | Claude Fable 5.2 | frontier: agentic | **75** | not stated (AA's 2026-11-17 article; not yet on the AA-Robotics page) | Artificial Analysis | [AA-Robotics](#aa-robotics) |

> Independent third party, but no VLA baseline. AA's 2026-11-17 article puts GPT-6.2 Astra (79) on top, ahead of GPT-6.2 Sol (78) and Claude Fable 5.2 (75); those three scores give no harness or effort and are not yet on the AA-Robotics page.

### RoboDojo-RC Tier 1 (real bimanual YAM, 6 tasks × 20 trials, human-graded)

| System | Model | Type | Mean progress score | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| Codex | GPT-6.2 Astra (ultrafast) | frontier: agentic | **97.3%** | Codex harness (self-written tools, several moves per turn), no call cap, 20-min limit · $9.46 (estimate) · 5.6 min | Robocurve | [Astra on Codex (Robocurve)](#codex-vs-inspect-robots) |
| Antigravity | Gemini 4 Neon (high) | frontier: agentic | **89.7%** | coding agent, no call cap, 60-min limit · $5.46 (estimate) · 37.5 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Claude Code | Claude Fable 5.2 (high, fast) | frontier: agentic | **89.0%** | coding agent, no call cap, 20-min limit · $12.08 (recorded) · 9.7 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Waddle-1 | undisclosed cloud LLMs + local policies | frontier over System 1 | **81.4%** | full system, no call cap, 10-min limit · $2.46 · 7.4 min | Robocurve | [Waddle-1](#waddle-1) |
| Inspect Robots agent | GPT-6.2 Astra (high, ultrafast) | frontier: direct | **65.7%** | 40 calls · $10.51 · 2.7 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Dream-1 (Dream Labs) | world action model (hosted API) | learned System 1 | **59.5%** | 3,600 steps · $0.15 · 1.5 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Claude Fable 5.2 (high, fast) | frontier: direct | **57.5%** | 40 calls · $5.93 · 4.5 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Gemini 4 Carbon (high) | frontier: direct | **54.5%** | 40 calls · $2.16 · 32.1 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Gemini 4 Argon (high, priority) | frontier: direct | **48.2%** | 40 calls · $2.34 · 20.5 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-6 Astra (high, fast) | frontier: direct | **42.5%** | 40 calls · $3.48 · 4.0 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-6.1 Sol (high, fast) | frontier: direct | **41.7%** | 40 calls · $2.15 · 4.0 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Claude Opus 5.5 (high, fast) | frontier: direct | **38.2%** | 40 calls · $2.23 · 3.1 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-6 Astra (medium) | frontier: direct | **36.7%** | 40 calls · $1.14 · 4.2 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Gemini 3.8 Flash (high) | frontier: direct | **36.2%** | 40 calls · $0.66 · 7.2 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Claude Opus 5.5 (medium) | frontier: direct | **36.0%** | 40 calls · $0.90 · 4.5 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-6 Sol (high, fast) | frontier: direct | **22.0%** | 40 calls · $0.95 · 3.7 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| MolmoAct2 | open VLA | learned System 1 | **19.5%** | 3,600 steps · $0.07 (GPU rental) · 0.8 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-5.6 Sol (high, fast) | frontier: direct | **14.9%** | 40 calls · $1.77 · 3.6 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| GR00T N1.7 | open VLA | learned System 1 | **9.5%** | 3,600 steps · $0.05 (GPU rental) · 0.9 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Poke-Aurora (PokeBot) | world action model (hosted inference) | learned System 1 | **60.6%** | 10-min limit · $0.00 (hosted inference, free of charge) · 3.6 min | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | GPT-6.1 Terra (max) | frontier: direct | **42.6%** | 40 calls · cost not listed · time not listed | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |
| Inspect Robots agent | Kimi K3.1 Pro (high) | frontier: direct | **9.3%** | 40 calls · cost not listed · time not listed | Robocurve | [RoboDojo-RC Tier 1](#robodojo-rc-tier1) |

> Frontier LLMs, coding agents, a full agent system and learned VLAs/WAMs on one rig, all measured by Robocurve. Setting = call or step cap · cost per attempt · wall-clock per attempt. Graders were not blinded. Caps are not like-for-like: plain LLMs get 40 calls, while coding agents (Codex, Claude Code, Antigravity) and Waddle-1 run with no call cap under 20-, 60- and 10-minute limits. Harness matters: the same GPT-6.2 Astra scores 97.3% through Codex vs 65.7% through Robocurve's 40-call Inspect Robots harness; all three coding agents (89.0–97.3%) top Waddle-1 (81.4%). PokeBot's Poke-Aurora world action model (60.6%, 10-min limit) is now the best learned System 1 on the board, just above Dream-1 (59.5%) and below GPT-6.2 Astra on the 40-call harness (65.7%). Robocurve is retiring RoboDojo from future evaluations.

### LIBERO-10 (direct EEF control via tool calls)

| System | Model | Type | Success rate | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| direct EEF | GPT-6 Astra | frontier: direct | **44%** | best effort level | Espinola et al. | [Frontier models on LIBERO-10](#libero10-frontier) |
| direct EEF | Gemini-4 Argon | frontier: direct | **43%** | best effort level | Espinola et al. | [Frontier models on LIBERO-10](#libero10-frontier) |
| No harness (PEAR prompt, EEF actions) | Claude Opus 5.5 (high) | frontier: direct | **56% (28/50)** | LIBERO-Long 10 tasks x 5 unseen initial states, USD 4 budget, official step limits; Opus 5.5 + Robota-Harness 80% (40/50) | NVIDIA (Robota-RSI) | [Robota-RSI](#robota-rsi) |
| Phycoder (from zero) | Phycoder (RL-trained Qwen3.8-27B) | RL-trained open model: direct | **47.5%** | LIBERO-Long; RL-trained open model emitting 6-DoF waypoint chunks; held-out initial states disjoint from training; trained jointly on all 40 LIBERO tasks; trial counts not reported | Phycoder authors (Tsinghua / Manifold AI) | [Phycoder / SPARK](#phycoder) |

> 6 models × 3 effort levels, 1,800 episodes total; only the top two are quoted in the abstract.

### Real-world head-to-heads

| System | Model | Type | Successes / trials | Setting | Measured by | Source |
|---|---|---|---|---|---|---|
| AMP1 | Claude Opus 5.5 (main) | frontier: agentic | **104 / 108** | 12 tasks × 3 robots | Apple (AMP1) | [AMP1](#amp1) |
| FLUX 3 Action | WAM | learned System 1 | **49 / 108** | same tasks | Apple (AMP1) | [AMP1](#amp1) |
| π0.5 | VLA | learned System 1 | **30 / 108** | same tasks | Apple (AMP1) | [AMP1](#amp1) |
| ACE-CaP-0 (frozen programs) | coding agent at dev time only | frontier-developed code | **221 / 240** | 8 tasks; no model in loop at runtime | ACE-CaP Team | [ACE-CaP-0](#ace-cap-0) |
| Reins | GPT-6.1 Sol | frontier: agentic | **88% of episodes** | 5 long-horizon dual-arm tasks | Ye et al. | [Reins](#reins) |
| PEAR / RURL | open 27B, RL in sim | open model: direct | **60% of trials** | real dual-arm; base model 0% | Tang et al. | [PEAR / RURL](#pear-rurl) |
| Inspect Robots agent | GPT-6 Astra | frontier: agentic | **19 / 20 bowl · 2 / 20 puzzle** | bimanual YAM; unblinded graders | Robocurve | [Robocurve Astra eval](#robocurve-astra) |
| GTA-2 | Gemini 3.1 Pro | frontier: agentic | **73.9% avg** | 14 tasks, zero-shot; vs π0.5 + CaP baselines (best baseline 31.4 pp lower) | Seker et al. | [GTA-2](#gta-2) |
| ForceHarness | GPT-6 Astra | frontier: agentic | **54 / 60** | Franka FR3, 6 contact tasks × 10; operator-judged | Sun et al. | [ForceHarness](#forceharness) |
| ForceHarness | GPT-6.1 Sol | frontier: agentic | **47 / 60** | same tasks | Sun et al. | [ForceHarness](#forceharness) |
| Same harness, no force | GPT-6 Astra | frontier: agentic | **2 / 60** | same tasks | Sun et al. | [ForceHarness](#forceharness) |
| LEXP | GPT-6 Astra | frontier: direct + experience | **23 / 36** | bimanual YAM, 12 tasks × 3; human-annotated; vanilla Astra 2 / 36 | Zeng et al. | [LEXP](#lexp) |
| RoC | frontier agent over FastWAM | frontier over System 1 | **73.3% avg** | SO-ARM101, 3 tasks × 10; FastWAM alone 30.0% | Cen et al. | [RoC](#reasoning-on-call) |
| SCOPE (frozen programs) | GLM-5.3-Flash | frontier: self-improving code | **40 / 60** | Quanta X2, 3 tasks × 20 held-out placements; ASPIRE 24 / 60 | Shu et al. (SCOPE) | [SCOPE](#scope-program-edits) |
| HuGo | gpt-5.4 over frozen whole-body policy | frontier over System 1 | **93.3% PBT · 66.7% LBX** | Unitree G1, best policy per task, zero-shot sim-to-real, 15 trials each | Choi et al. (HuGo) | [HuGo](#hugo) |
| Embo-Harness | GPT-6-Astra | frontier: direct | **15/20** | Franka FR3, 4 tasks x 5 zero-shot trials (block stacking 5/5, fruit packing 5/5, dish washing 2/5, flower arranging 3/5); paper's baseline harness 7/20 | Wu et al. (Embo-Harness) | [Embo-Harness](#embo-harness) |
| Contact Harness | GPT-6 Astra (high) | frontier: direct | **136/150 (90.7%)** | Rokae arm, connector insertion, 15 connector types x 10 trials, full insertion to mechanical limit, zero-shot | Shan et al. (Contact Harness) | [Contact Harness](#contact-harness) |
| TRIP + π0.5 | GPT-6.1-sol (medium) + Qwen3.5-9B tripwire VLM | frontier over System 1 | **25/40** | xArm 7, mug + towel hanging, 10 setups each, 'block' and 'move target' human disturbances; turn-based agentic harness 5/40, π0.5 alone 1/40; contact = failure | Chen et al. (TRIP) | [TRIP (Tripwire)](#trip-tripwire) |
| Embodied-Harness | GPT-6 Astra | frontier: direct + self-improving harness | **96.7% avg** | Piper arm, 3 tasks × 10 episodes; π0.5 40.0% on same tasks | Fan et al. (Embodied-Harness) | [Embodied-Harness](#embodied-harness) |
| EvoTER (real-world evolved) | gpt-6.1-sol over frozen π0.5-based policy + Tether | frontier over System 1 | **4/5 · 5/5 · 5/5** | Franka, table setting · drawer storage · two-cup hanging, 5 trials each; direct transfer of sim library 1/5 each | Zhou et al. (EvoTER) | [EvoTER](#evoter) |
| DualManip | GPT-5.6 Terra + shape-adaptive correspondence net | frontier over System 1 | **53.3%** | KUKA iiwa, 3 general tasks under continuous scene change, 15 trials each (CLEA agentic VLM replanning 0.0%, ReKep 28.9%) | Li et al. | [DualManip](#dualmanip) |
| RegHarness | DeepSeek-Flash | frontier: self-improving code | **28 / 45** | Kinova Gen3, 3 tasks × 15; RATs 21 / 45; difference not significant | Liu et al. (RegHarness) | [RegHarness](#regharness) |
| RoboEvo² (hybrid) | GPT-6 Astra harness + agent-trained π0.5 | frontier: self-improving | **95.0%** | Unitree G1-D, 4 tasks × 10; standalone policy (120 auto-collected demos) 85.0% vs π0.5 on 200 teleop demos 80.0% | Liu et al. (RoboEvo²) | [RoboEvo²](#roboevo2) |
| Next-Manip | GPT-6 Astra (medium) + fine-tuned π0.5 | frontier over System 1 | **77.50%** | xArm7, 4 tasks × 20 trials, operator labels; average success rate | Liu et al. (Next-Manip) | [Next-Manip](#next-manip) |
| π0.5 (policy only) | VLA | learned System 1 | **28.75%** | same tasks and layouts as Next-Manip | Liu et al. (Next-Manip) | [Next-Manip](#next-manip) |
| GPT-6-Astra agent (100% control) | GPT-6 Astra | frontier: direct | **89.3%** | AgileX Piper, 3 tasks × 50 trials (average success) | Li et al. (JiL) | [JiL (Judgment-in-the-Loop)](#jil-wam-calibration) |
| JiL System 1 & 2 | GPT-6 Astra over Fast-WAM (30% agent calls) | frontier over System 1 | **82.0%** | same tasks; 86.0% over LingBot-VA | Li et al. (JiL) | [JiL (Judgment-in-the-Loop)](#jil-wam-calibration) |
| Fast-WAM (base) | WAM | learned System 1 | **44.0%** | same tasks; LingBot-VA base 50.7% | Li et al. (JiL) | [JiL (Judgment-in-the-Loop)](#jil-wam-calibration) |
| SOLVE | GPT-6 Astra | frontier: direct | **75 / 85** | UR12e, 16 zero-shot tasks, 5 episodes per task (10 for shirt folding) | Li et al. (SOLVE) | [SOLVE](#solve) |
| SEEK (5 attempts) | GPT-6 Astra (xhigh) | frontier: self-improving | **83.3 avg score** | Franka Panda, 4 tasks × 10 unseen episodes, operator-scored 0–100; GPT-6 Astra acting directly 66.9 | Guan et al. (SEEK) | [SEEK](#seek) |
| RESET (frozen code) | Claude Opus 5.5 (Claude Code) at practice time only | frontier: self-improving | **223 / 280** | 4 robots, 10 trials per task; fixed-base 210 / 240; Unitree G1 13 / 40; no runtime LLM calls | Sun et al. (RESET) | [RESET](#reset-one-demo) |
| MFM-VLA | GPT-6 Astra + fine-tuned π0.5 | frontier over System 1 | **31.7% multi-stage · 54.4% atomic** | 11 glassware tasks, 20 trials per setting; base π0.5 0.8% / 15.3% | Zheng et al. (MFM-VLA) | [MFM-VLA](#mfm-vla) |
| COMPASS | GPT-6 Astra (compiled once) + frozen XR1 / π0.5 | frontier over System 1 | **46 / 60** | 4 bimanual ARX X5 tasks × 15 layouts, 1 trial each; base policy 4 / 60; same GPT-6 Astra queried online every chunk 0 / 60 | Han et al. (COMPASS) | [COMPASS](#compass) |
| Fast-RUA | Qwen3.8-27B (post-trained) | open model: post-trained agentic | **35 / 50** | Franka Research 3, 5 unseen tasks × 10 trials, zero-shot sim-to-real; untuned Qwen3.8-27B with same harness 9 / 50; no VLA baseline | RobotEra (Fast-RUA) | [Fast-RUA](#fast-rua) |
| SnowBall | GPT-6 Astra (high) | frontier: self-improving | **30 / 40** | Franka Research 3, 4 tasks × 10 trials, library starts empty per task; Native Codex with same model 17 / 40; DROID π0.5 21 / 80 and π0 18 / 80 (20 trials per task) | Lou et al. (SnowBall) | [SnowBall](#snowball) |
| CARE-VLA | GPT-5.5 (Codex CLI, xhigh) + fine-tuned π0.5 | frontier over System 1 | **51 / 60** | Franka Research 3, 3 pick-and-place tasks × 20 trials; Harness VLA (Codex) 44 / 60; fine-tuned π0.5 alone 32 / 60 | Wang et al. (CARE-VLA) | [CARE-VLA](#care-vla) |
| PAT | Qwen3.8-27B (distilled from GPT-5.5) + self-bootstrapped π0.5 | frontier over System 1 | **55.0%** | right arm of dual-arm UR3, 3 cube pick-and-place tasks × 20 episodes, operator-judged, blind random order; PAT with frozen π0.5 33.3% | Lin et al. (PAT) | [PAT](#pat-local-agent) |
| Agentic TTPO | GPT-6.2 Astra (training-time search only) → π0.5 | frontier: self-improving | **20 / 30** | NexArm, 6 tasks, 30 matched initial arrangements, operator-judged, no agent at deployment; continued SFT 4 / 30 | Yuan et al. (Agentic Hill Climbing) | [Agentic Hill Climbing (Agentic TTPO)](#agentic-hill-climbing) |
| DaP | Claude Opus 5.5 | frontier: agentic | **40 of 50 trials (80%)** | cap unscrewing on 3 unseen bottles (9, 4, 9 of 10), pick and place under flashing colored light (10 of 10), 8-stage salt task (8 of 10); 10 trials per case; programs generated and refined on the robot beforehand | DaP authors (Sharpa Robotics / NTU) | [Dataset as Policy (DaP)](#dataset-as-policy) |
| RAX | Claude Opus 5.5 | frontier: agentic | **9 of 50 trials (18%)** | same 5 test cases; 9 of 10 on pick and place, none on cap unscrewing or salt task; same robot interface, no contact snippets | DaP authors (Sharpa Robotics / NTU) | [Dataset as Policy (DaP)](#dataset-as-policy) |
| pi0.5 fine-tuned on all SharpaDex tasks | π0.5 | VLA | **0 of 50 trials (0%)** | same 5 test cases, 10 trials each | DaP authors (Sharpa Robotics / NTU) | [Dataset as Policy (DaP)](#dataset-as-policy) |

### ⏱️ The speed gap (the open problem)

| System | Rate / latency | Cost | Source |
|---|---|---|---|
| Helix System 1 | 200 Hz | onboard | [Helix](#helix) |
| GR00T N1 action module | ≈120 Hz | onboard | [GR00T N1](#gr00t-n1) |
| Fast-in-Slow | 117.7 Hz | onboard | [Fast-in-Slow](#fast-in-slow) |
| DASH System 1 | 20 Hz, independent of 0.8B–8B backbone | onboard | [DASH](#dash) |
| π0.5 | 46.96 ms / call | — | [Astranomy](#astranomy) |
| Cosmos3-Nano-Policy | 713.76 ms / call | — | [Astranomy](#astranomy) |
| Claude models (non-reasoning) | ≈0.2–0.4 Hz | — | [Claude on robotics](#anthropic-robotics) |
| GPT-6 Astra — Direct | 18.56 s / call | $1.96 / episode | [Astranomy](#astranomy) |
| GPT-6 Astra — Orchestrated | 11.50 s / 2.74 s (as listed) | $17.72 / episode | [Astranomy](#astranomy) |
| GPT-6 Astra — Agentic | 13.37 s | $36.40 / episode | [Astranomy](#astranomy) |
| GPT-6 Astra (Robocurve bowl) | ≈2.5 min / run | $0.94 / run | [Robocurve Astra eval](#robocurve-astra) |
| AA-Robotics agents | ≈30 min / task (human ≈20 s) | ≈10× human hourly wage | [AA-Robotics](#aa-robotics) |
| RACaP distilled (Qwen3-VL-8B) | 13.2× faster per decision than GPT-5.6 teacher | — | [RACaP](#racap) |
| ACE-CaP-0 frozen programs | 0.97–2.27 min / task, zero model calls | dev-time only | [ACE-CaP-0](#ace-cap-0) |
| H2E distilled VLA | 3.7× faster than agent + VLA | zero LLM tokens | [H2E](#h2e) |
| GPT-6 Astra direct control | median 31.9 s per decision (π0.5: 0.11 s) | API | [AgentRoboCritic](#agentrobocritic) |

<a id="at-a-glance"></a>
## 🗂️ At a glance: what sits below the frontier model?

| Work | Date | Frontier model | Role | Below it | Eval | Judged by |
|---|---|---|---|---|---|---|
| [MobileRUA](#mobilerua) | 2026-12-09 | GPT-6.2-sol, GPT-6.1-sol | direct | analytic (IK / waypoints / scripted) | sim | native benchmark evaluators (BEHAVIOR-1K BDDL Q-score/success in OmniGibson v3.9.1; RobotAgentBench official five-dimension protocol); baselines are leaderboard numbers or computed from public trajectories |
| [Dataset as Policy (DaP)](#dataset-as-policy) | 2026-12-09 | Claude Opus 5.5 | agentic / code | analytic (IK / waypoints / scripted) | real | authors' per-task success criteria on a real Sharpa North robot (e.g. cap fully detached and held; all eight stages completed) |
| [SpecRUA](#specrua) | 2026-12-09 | DeepSeek-V4.1-Flash (open; target, via remote API), Qwen3.6-35B-A3B FP8 (open; local drafter, thinking disabled) | agentic / code | analytic (IK / waypoints / scripted) | sim | official success check of each benchmark (LIBERO-Pro, RoboTwin 2.0) |
| [RoboLive / Latent2Target](#robolive) | 2026-12-09 | Qwen3.8-Flash-Next (frozen) | direct | analytic (IK / waypoints / scripted) | sim+real | LIBERO-PRO success (goal first holds before budget); RoboLab's own success predicate; real xArm6 trials counted by the authors |
| [Phycoder / SPARK](#phycoder) | 2026-12-09 | Phycoder (RL-trained from Qwen3.8-27B) (open), Qwen3.8-27B (open, base) | direct | analytic (IK / waypoints / scripted) | sim | binary simulator success predicates (LIBERO); LIBERO-Pro and LIBERO-Plus zero-shot |
| [EDIT](#edit-weight-space) | 2026-12-09 | Opus 5.5, Fable 5.2, Sonnet 5.5, Haiku 5.5, GPT-6.2-Astra, GPT-6.2-Sol, GPT-6.1-Terra | orchestrator | trained by the agent | sim | predefined criteria on simulator returns/velocities: sustained recovery (>=90% of lost reward in a 10 s window, mean score >=0.90 until t=600 s); new-behavior speed/direction criteria |
| [Robota-RSI](#robota-rsi) | 2026-12-08 | Claude Opus 5.5, GPT-6.2 Astra, Kimi K3.1 Pro, Qwen3.8-27B-PEAR (open), Qwen3.8-27B (open, LIBERO only) | self-improving | analytic (IK / waypoints / scripted) | sim+real | simulator native success criteria (RoboDojo, LIBERO, RoboWild evaluator terms); real-robot runs are demonstrations without reported success counts |
| [Kinex](#kinex) | 2026-12-08 | GPT-6.2 Astra, Claude Opus 5.5, GPT-6.2 Sol, Kimi K3.1 Pro, DeepSeek V4.1 Flash | agentic / code | analytic (IK / waypoints / scripted) | sim+real | official benchmark evaluators (RoboDojo, RoboCasa) run out of band, no verifier feedback to the agent; real robot: success over 3 layouts per task (judge not stated) |
| [PhysGuide](#physguide) | 2026-12-08 | GPT-6.1 Sol | direct | analytic (IK / waypoints / scripted) | sim+real | simulator: task-specific outcome criteria on executed trajectories (release, stability, transport mode); real-world success criterion not detailed |
| [PreFlight](#preflight) | 2026-12-08 | GPT-Astra-Medium (paper's name), Terra (paper's name) | orchestrator | frozen learned policy | sim | benchmark simulator success checks (RoboTwin, RoboDojo, RoboCasa365), run by the authors |
| [AgentMimic](#agentmimic) | 2026-12-08 | Claude Sonnet 5.5, Claude Opus 5.5, Claude Fable 5.2 (higher reasoning effort, once edits stop improving) | self-improving | trained by the agent | sim+real | MuJoCo tracking reward (SuperMimic's normalized return) and an automatic fall test (root height off by >0.25 m or tilt error >0.8) on a held-out motion set the agents never saw; real H2 runs are shown qualitatively |
| [HexaShell + VLA Monitor hybrid](#hexashell-vla-monitor) | 2026-12-08 | GPT-6 Astra | orchestrator | frozen learned policy | sim | RoboCasa365 evaluator at episode termination (authors' runs); Monitor judgments are not independently labelled |
| [FlashRUA](#flashrua) | 2026-12-08 | GPT-6.2 Astra (planner, medium, via Codex), GPT-6.2 Sol (cloud Spotter, low), RoboBrain2.0-7B (local Spotter, open) | direct | none | sim | LIBERO check_success() predicates (simulator) |
| [CARIO](#cario) | 2026-12-07 | GPT-6-Astra (high reasoning, in Codex) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | BEHAVIOR's official evaluator (goal satisfaction computed 'regardless of the agent's final message'); restaurant: offline checks; real robot: completion reported by authors |
| [ToaSt (Touch as a State)](#toast-touch-as-state) | 2026-12-07 | GPT-6 Astra (extra-high reasoning), Claude Fable 5.2 (low reasoning, CaP agent only, subset) | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark simulator success checks (UniVTAC, OpenViTac; custom reactive tasks with tilt/displacement/force failure thresholds) |
| [R²SI](#r2si) | 2026-12-07 | GPT-6 Astra (Robot Agent; high effort, extra-high for the first two decisions), Recursion Agent model not named, reactive policy model trained by the authors on official RoboDojo data (frozen) | self-improving | frozen learned policy | sim | RoboDojo official client scoring (authors' own evaluation, not an official leaderboard run); RoboCasa365 success = returned score of at least 100 |
| [RUAcc-3D](#ruacc-3d) | 2026-12-07 | DeepSeek-V4.1-Flash (open-weight MoE, low reasoning effort) | agentic / code | analytic (IK / waypoints / scripted) | sim | the benchmark's official verifier only (LIBERO-Pro, RoboDojo); chip timings from a pre-silicon architectural simulator |
| [Code as DAgger](#code-as-dagger) | 2026-12-07 | GPT-6 Astra (xhigh, via Codex) | self-improving | trained by the agent | sim+real | RoboDojo benchmark criteria (Score and full-task success, incl. terminal robot configuration) in simulation; real-world success on matched layouts (grader not stated) |
| [Patch, Don't Retrain](#patch-dont-retrain) | 2026-12-07 | Claude Opus 5.5 | self-improving | trained by the agent | sim | simulator task check (block lifted 5 cm and held 1 s) on held-out placements; metrics fixed before the first edit; checker agents and the lead (not humans) decide which patches are promoted |
| [EVA (sparse planning)](#eva-sparse-planning) | 2026-12-06 | Claude Opus 5.5 (written 'Opus 5.5' in the paper), Qwen3.5-4B (open, matched comparison) | direct | analytic (IK / waypoints / scripted) | sim+real | LIBERO-PRO goal predicate, counted successful 'if it satisfies the benchmark goal predicate at any step within the evaluation budget'; real-robot tasks scored by the authors (lid counts, half credit for partial drawer completion) |
| [LoopVLN](#loopvln) | 2026-12-05 | GPT-6.1 Sol, Gemini 4 Argon (alt. backbone), GPT-5.5 (alt. backbone), Qwen3.5-397B-A17B (alt. backbone) | orchestrator | frozen learned policy | sim+real | Habitat VLN-CE success metric (within 3 m of goal) for simulation; real-world success criterion not detailed beyond terminal navigation error |
| [BennuFork (Sprout-and-Graft)](#bennufork) | 2026-12-04 | coding agents (not named in the paper) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | RoboDojo's official summary script on the authors' self-test (not an official evaluation); real robot qualitative |
| [Genie Master-Harness](#genie-master-harness) | 2026-12-04 | GPT-5.6 Sol (via Codex), GPT-6 Astra (capability-composition study), Qwen3.8-VL-27B (success and error detection) | orchestrator | frozen learned policy | sim+real | human evaluators (real-world SR and TC); benchmark evaluators (LIBERO-Pro, RoboDojo authors' evaluation summary) |
| [Cléo (robot-dev agent)](#cleo-robot-dev) | 2026-12-04 | GPT-6 Astra, Claude Opus 5.5 | self-improving | trained by the agent | sim+real | authors (sim success checks; real-robot trials) |
| [SpecMotion](#specmotion) | 2026-12-04 | Gemini Flash models, claude-haiku-5-5, deepseek-v4.1-flash | agentic / code | analytic (IK / waypoints / scripted) | sim+real | simulator checks (MuJoCo, LIBERO / LIBERO-PRO); real Franka FR3 runs recorded |
| [AgentHOI](#agenthoi) | 2026-12-04 | GPT-6 Astra | orchestrator | frozen learned policy | sim+real | hand-written task verifier fixed before generation (simulator state); held-out states scored separately; real-robot results are demonstrations without reported success rates |
| [Fast-RUA](#fast-rua) | 2026-12-03 | GPT-6 Astra (teacher), Qwen3.8-27B (SFT + RL), Qwen3.5-4B / Qwen3.5-9B (SFT, scale study) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | simulator terminal verdicts (LIBERO, RoboLab-120, RoboDojo); real-world success judging not described |
| [ManipISA](#manipisa) | 2026-12-03 | DeepSeek Flash (high), Qwen3.8-Flash-Next (xhigh), GPT-6 Astra (high), Claude Fable 5.2 (high) | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark evaluators (RoboDojo, RoboTwin 2.0, RoboCasa365); no task-verifier feedback to the agent |
| [SnowBall](#snowball) | 2026-12-03 | GPT-6 Astra (execution VLM, high reasoning on Franka), GPT-6.1 Sol (memory agent, simulation profile) | self-improving | analytic (IK / waypoints / scripted) | sim+real | RoboDojo native evaluator (first terminal verdict; withheld from both models and the library); real-world task success criteria on Franka (judge not stated) |
| [CARE-VLA](#care-vla) | 2026-12-03 | GPT-5.5 via Codex CLI (medium on LIBERO-Pro, xhigh on RoboTwin C2R and real robot) | orchestrator | frozen learned policy | sim+real | benchmark checkers; real-robot judging not described |
| [ADLIB](#adlib) | 2026-12-03 | Claude Opus 5.5 (language agent, Claude Code, high effort), GPT-6 Luna (decision model, via OpenAI Decisions API) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | environment-side physical success conditions in MuJoCo (real time, no pause); real robot: one recorded episode per scene, no success rate |
| [PAT](#pat-local-agent) | 2026-12-03 | GPT-5.5 (teacher orchestrator), Qwen3.8-27B (distilled local orchestrator; also zero-shot success judge) | orchestrator | trained by the agent | sim+real | benchmark success checks (Isaac Sim, MuJoCo, SAPIEN); episode selection by simulator or zero-shot Qwen3.8-27B; real robot: human operator, systems run in random order with operator blind to which |
| [Agentic Hill Climbing (Agentic TTPO)](#agentic-hill-climbing) | 2026-12-03 | GPT-6.1 Sol (main simulation results), GPT-6.2 Astra (real robot), Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, GPT-6.2 Sol, GPT-6.1 Terra | self-improving | trained by the agent | sim+real | native benchmark success criteria for reported results (rubric agreed with them on all 7,000 validation rollouts); real robot: human operator |
| [Agentic Data Curation](#agentic-data-curation) | 2026-12-03 | Claude Opus 5.5 | self-improving | trained by the agent | sim+real | simulator success on held-out scenes (200 per single task, 50 per task in multi-task suites); agent sees only the success rate of at most 3 (5 for multi-task) held-out submissions; real robot: 20 trials per task (judge not stated) |
| [3DWorld-Nav (World as Interface)](#world-as-interface) | 2026-12-03 | GPT-6.1-Sol (low reasoning, Codex), GPT-6.1-Terra (Codex), Kimi 3.1 Pro (Kimi Code), Qwen3.8-27B | agentic / code | analytic (IK / waypoints / scripted) | sim | standard benchmark metrics in Habitat (SR/SPL/NE/nDTW, GOAT subtask/episode success, HM-EQA exact answer accuracy) under a 500-second wall-clock limit per task that counts model latency |
| [ANCHOR](#anchor) | 2026-12-02 | Qwen3.8-27B (R2R-CE), Claude Opus 5.5 (OmniGibson), Gemma 4-26B-A4B (backbone sensitivity) | agentic / code | analytic (IK / waypoints / scripted) | sim | R2R-CE standard metrics in Habitat-sim (success = stop within 3.0 m); official BEHAVIOR partial-completion q-score (fraction of BDDL goal predicates satisfied) in OmniGibson |
| [StageCraft](#stagecraft) | 2026-12-02 | GPT-6 Astra (high reasoning effort) | agentic / code | analytic (IK / waypoints / scripted) | sim | native RoboDojo evaluator (success and 0-100 terminal score); the per-segment pre-execution review is an agent self-review |
| [KARD (KnowinAgent-for-RoboDojo)](#kard) | 2026-12-01 | GPT-6 Astra (xhigh), Qwen3.8-Flash-Next (open-weight comparison) | self-improving | analytic (IK / waypoints / scripted) | sim+real | authors' local evaluation with RoboDojo progress scores (not an official leaderboard submission) |
| [WASD](#wasd) | 2026-12-01 | GPT-6 (high reasoning), Gemini 3.1 Flash (real-robot image edits) | orchestrator | frozen learned policy | sim+real | LIBERO checker (sim); real outcomes judged from final camera frames without the method label |
| [TouchMem](#touchmem) | 2026-12-01 | GPT-6 Astra (xhigh), Claude Code (skill extraction) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | ground-truth task evaluators hidden from the agent (sim); real judge not stated |
| [SCAR](#scar) | 2026-12-01 | GPT-6 Astra (real robot) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | native RoboDojo task checker (sim); real judge not stated |
| [GigaEvo-Robotics](#gigaevo-robotics) | 2026-12-01 | GPT-6 Astra (high; recorded BEHAVIOR radio run), Claude Opus 5.5 (medium; radio reference profile), coding-agent model for other campaigns not stated | self-improving | analytic (IK / waypoints / scripted) | sim+real | benchmark evaluators using privileged simulator state (sim); physical outcomes counted by the authors, with operator-supervised attempts for RoboChemist |
| [InSync](#insync) | 2026-12-01 | Qwen3.5-4B (RL-trained planner), Gemma-4-E4B-it (RL-trained planner, EB-ALFRED), GPT-6-Astra (reference, EB-ALFRED), GPT-5.6 (reference, EB-ALFRED) | orchestrator | frozen learned policy | sim | benchmark success checkers (RoboLab, LIBERO-PRO, EmbodiedBench); rule-based world-state verifier only shapes training reward |
| [HexaShell](#hexashell) | 2026-11-30 | GPT-6.2 Astra, GPT-6 Astra, Claude Opus 5.5 (real robots) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | RoboDojo simulator checker (official leaderboard); the README's other results are the developers' own runs |
| [RoboVerify](#roboverify) | 2026-11-30 | DeepSeek-V4.1-Flash (snapshot 1017), GPT-6 Astra | direct | frozen learned policy | sim+real | sim: each suite's native task predicates restricted to the interrupted subgoal (failure episodes proposed automatically and confirmed by human review); real: a human operator against written per-task success criteria |
| [RoboMATCH (MATCH)](#robomatch) | 2026-11-30 | GPT-6 Astra | direct | analytic (IK / waypoints / scripted) | sim | RoboDojo native environment score (stage-transition rubric 0–100, normalized to 0–1), 'independent of the model's self-assessment'; subtask switching is declared by the model |
| [Pixel Code Policy](#pixel-code-policy) | 2026-11-30 | GPT-6.1 Sol (Ultra mode), GPT-6.2 Sol | agentic / code | analytic (IK / waypoints / scripted) | sim+real | RoboTwin 2.0 benchmark success checker on the official 100 test seeds; real-robot grader not stated |
| [RA-RT](#ra-rt) | 2026-11-30 | DeepSeek-V4.1-Flash, Qwen3.5-9B (fine-tuned student) | orchestrator | frozen learned policy | sim+real | sim: LIBERO / LIBERO-Pro / LIBERO-Plus task success within the wall-clock budget (benchmark checker implied, not named); real: grader not stated |
| [CaAP](#caap) | 2026-11-30 | DeepSeek-V4.1-Flash-1017 | self-improving | analytic (IK / waypoints / scripted) | sim+real | LIBERO-PRO environment success predicate, hidden from the agent ('ever-success' if it holds at any step, 'final success' at execution end); the outcome label goes only to the memory updaters after a trial. Real robot: qualitative, scorer not stated |
| [LabApprentice](#labapprentice) | 2026-11-30 | Claude Opus 5.5 | self-improving | analytic (IK / waypoints / scripted) | real | a human operator labels each of 19 success criteria from the instrument records (balance, hot-plate display, cameras, potentiostat) after each run; the agent's own claim-before-check verdicts guide execution but are not the score |
| [Harness²](#harness-squared) | 2026-11-30 | GPT-6 Astra (xhigh) deploys the harness, Claude Opus 5.5 (high) builds it | self-improving | trained by the agent | sim+real | RoboDojo's official success checks (sim); real-robot judge not stated |
| [WB-RSI](#wb-rsi) | 2026-11-30 | GPT-6.1 Sol (sim default), GPT-6 Astra, Kimi K3.1 Pro (HighSpeed on hardware), DeepSeek V4 Pro | self-improving | frozen learned policy | sim+real | RGB-D measurements and postcondition checks (sim); physical measurements (real) |
| [STRING](#string) | 2026-11-29 | Codex agent thread (model not named), GPT-6 Astra (no-harness baseline), Claude Opus 5.5 (no-harness baseline), Claude Fable 5.1 (no-harness baseline) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | real robot: 'A trial succeeds only if it reaches every subgoal'; scorer not stated (the harness itself checks subgoals by reconstruction for retries); simulated ablation is qualitative |
| [HardwareRSI](#hardware-rsi) | 2026-11-29 | GPT-6 Astra | self-improving | analytic (IK / waypoints / scripted) | sim+real | — |
| [Grounded RSI](#grounded-rsi) | 2026-11-29 | DeepSeek-flash (executor, thinking 'high'; also perception VLM, inner and meta proposer), DeepSeek-V4-pro (proposer, v2/v3 runs), Qwen3.6-35B-A3B (alternate executor, 8-bit, llama.cpp) | self-improving | analytic (IK / waypoints / scripted) | sim | checker reading MuJoCo ground truth, hidden from the agent; gains measured on two held-out sets of task families (skill sequences) the procedure never sees |
| [EmbodiedBrain](#embodiedbrain) | 2026-11-29 | GPT-6-Astra (VLN, real G1), Qwen3.8-27B (ObjectNav, GOAT-Bench, EmbodiedEval, SpatialWorld), Qwen3.8-Flash-Next (HM-EQA, MT-HM3D, EXPRESS-Bench) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark metrics/simulator predicates; EXPRESS-Bench scored by a Qwen3.8-Flash-Next judge; real run described qualitatively |
| [CaTS](#cats) | 2026-11-28 | GPT-5.6-sol | agentic / code | analytic (IK / waypoints / scripted) | sim+real | task success criteria shared across methods; simulation evaluated by the UniVTAC / NeoSim benchmark harness (privileged state used only by the evaluator); real-robot scorer not stated (an operator resets between trials) |
| [Predictive Code Worlds (PCW)](#predictive-code-worlds) | 2026-11-27 | Qwen3.8-Flash | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark success criterion (ASPIRE's) on held-out seeds never shown to the agent |
| [RALLY](#rally) | 2026-11-27 | Claude Sonnet 5.5, Claude Fable 5.2, Claude Opus 5.5, Claude Haiku 5.5, GPT-6.1 Sol, GPT-6 Luna | self-improving | analytic (IK / waypoints / scripted) | sim+real | LIBERO-Pro / LIBERO-Plus / LIBERO-MAX and RoboTwin 2.0 success predicates on held-out scenes or tasks unseen by Alice; real robot grader not stated |
| [COMPASS](#compass) | 2026-11-27 | GPT-6 Astra (medium, Codex CLI), GPT-6.1 Sol, GPT-6 Luna, Gemini 4 Argon, Claude Opus 5.5, Qwen3.8-27B | orchestrator | frozen learned policy | real | per-task success criteria on the real robot (trial stops at 20 min or an unrecoverable error); scorer not stated |
| [Dex-S0](#dex-s0) | 2026-11-27 | GPT-6 Astra, Claude Opus 5.5 | orchestrator | frozen learned policy | sim+real | simulation: DexSuite environment success check at any step (episode ends when the agent says done or at the step limit); real robot: scorer not stated |
| [Mibot-RUA](#mibot-rua) | 2026-11-26 | GPT-6 Astra | self-improving | none | sim | RoboDojo simulator checker (official leaderboard) |
| [LEAP (Lean-as-Policy)](#leap-lean-as-policy) | 2026-11-26 | Claude Opus 5.5, GPT-6 Astra | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark scorers (RoboDojo official client, RoboCasa365, LIBERO-PRO); real robot grader not stated |
| [STAGE](#stage-vla-cap) | 2026-11-26 | GPT-6 Astra (low), GPT-5.6 Sol (medium) | orchestrator | frozen learned policy | sim | benchmark's native evaluator, independent of planner-declared completion |
| [X-Harness](#x-harness) | 2026-11-25 | Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, Gemini 4 Argon, Gemini 3.8 Flash, Gemini 3.5 Flash-Lite | orchestrator | frozen learned policy | sim+real | each benchmark's own success check (sim); real: replay on held-out recordings plus live chunk checks |
| [RegHarness](#regharness) | 2026-11-25 | DeepSeek-Flash (provider alias deepseek-flash), Claude Opus 5.5 | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark task check (LIBERO-PRO / MolmoSpaces), also read by the controller during execution; real: operator on site |
| [RoboEvo²](#roboevo2) | 2026-11-25 | GPT-6 Astra, Qwen3.8-27B | self-improving | trained by the agent | sim+real | task-level success check (simulator) for selecting training data and for evaluation; real-world judge not stated |
| [SOLVE](#solve) | 2026-11-25 | GPT-6 Astra, GPT-6.1 Sol, Gemini 4 Argon | direct | analytic (IK / waypoints / scripted) | sim+real | RoboDojo / RoboLab simulator checkers; real-robot judge not stated |
| [SEEK](#seek) | 2026-11-25 | GPT-6 Astra, GPT-6.2 Astra, Claude Opus 5.5 | self-improving | analytic (IK / waypoints / scripted) | sim+real | RoboDojo task score and strict SR; real robot: operator scores each episode with predefined rules |
| [Skeptic](#skeptic) | 2026-11-25 | Qwen3.8-27B | self-improving | analytic (IK / waypoints / scripted) | sim | simulator task-completion predicate; skill admission also checks an independent verifier agent |
| [MARGIN](#margin) | 2026-11-24 | Claude Opus 5.5 | self-improving | analytic (IK / waypoints / scripted) | sim | benchmark success check (LIBERO-Pro / LIBERO-90 / Robosuite) on held-out and fresh seeds; acceptance uses development seeds only |
| [Next-Manip](#next-manip) | 2026-11-24 | GPT-6 Astra (medium), GPT-6 Luna (Decisions API, classifier) | orchestrator | frozen learned policy | sim+real | benchmark native success criteria (sim); real: recorded operator labels |
| [Atomic Policy](#atomic-policy) | 2026-11-24 | gpt-6-astra, gemini-3.8-flash, claude-opus-5.5, gemini-2.5-flash, Qwen3-VL-235B | orchestrator | frozen learned policy | sim+real | benchmark success checks (sim); real: task score from completed grasp/place steps (scorer not stated) |
| [Boundary-Aware Policy Learning](#boundary-aware-policy) | 2026-11-24 | Claude Opus 5.5, GPT-6.1 Sol, GPT-6 Astra, Kimi K3.1 Pro, DeepSeek-V4.1-Flash, GPT-6.1 Terra (data collection) | orchestrator | frozen learned policy | sim+real | benchmark success checks (RoboTwin 2.0, RoboDojo official implementation); real: single qualitative episode |
| [SkillHarness](#skillharness) | 2026-11-24 | DeepSeek V4.1 Flash (non-thinking), Gemma 4 E2B (local monitor) | orchestrator | frozen learned policy | sim+real | route success criteria (clear all obstacles in order, permitted contacts only, stop within tolerance before deadline); scorer not stated |
| [Weight-Space Programming for RFMs](#wsp-robot-repair) | 2026-11-24 | Claude Opus 5.5 | self-improving | trained by the agent | sim | simulator success on new seeded scenes against a pass mark set in advance; failures identified from the simulator's exact measurements |
| [RESET](#reset-one-demo) | 2026-11-24 | Claude Opus 5.5 (Claude Code), GPT-6 Astra (asset rebuild) | self-improving | analytic (IK / waypoints / scripted) | sim+real | read-only scorer derived from the demonstrated final state (criterion confirmed once per task by a person); real-robot judge not stated |
| [PyRUA-Dex](#pyrua-dex) | 2026-11-24 | GPT-6 Astra | agentic / code | analytic (IK / waypoints / scripted) | sim+real | Bench2Dex leaderboard protocol (simulator success/stage counts) and DexJoCo success; real world: authors' per-task success criteria (stopped or abandoned trials count as failures) |
| [Embo-Harness](#embo-harness) | 2026-11-23 | GPT-6-Astra, GPT-6.1-Sol, GPT-6.1-Terra | direct | analytic (IK / waypoints / scripted) | sim+real | RoboLab-120 SR/Score metrics (sim); real-world judge not stated |
| [ACAP](#acap) | 2026-11-23 | Astra (lead xhigh, members medium; paper does not give the full model name) | agentic / code | analytic (IK / waypoints / scripted) | real | human annotators with task-specific rubrics (physical progress, completion); operators monitor safety |
| [Real2Worlds2Real](#real2worlds2real) | 2026-11-23 | GPT-6 Astra | self-improving | trained by the agent | sim+real | real: not stated; LIBERO-Pro: benchmark checker on 50 held-out initial states |
| [RoboHarness-Zero](#roboharness-zero) | 2026-11-23 | GPT-6 Astra, GPT-6.1 Sol | orchestrator | frozen learned policy | sim | RoboCasa365 environment success predicate |
| [Agent on Guard (AoG)](#agent-on-guard) | 2026-11-23 | GPT-6 Astra, GPT-6.1 Sol | orchestrator | frozen learned policy | sim+real | benchmark success criteria and Score (RoboDojo-Sim, RoboCasa365); real: full task completion without human intervention (judge not named) |
| [EvoMisty](#evomisty) | 2026-11-23 | Claude Opus 5.5, GPT-6 Astra | agentic / code | analytic (IK / waypoints / scripted) | real | agent-written automatic checks plus human checks for anything seen or heard; optimisation metrics measured by the authors on held-out data |
| [ReWeave](#reweave) | 2026-11-23 | GPT-6 Astra (low), GPT-6.1 Sol (xhigh), GPT-6.1 Terra (high), Claude Sonnet 5.5, DeepSeek V4.1 Flash | self-improving | frozen learned policy | sim+real | official benchmark success labels (sim); real: on-site operator using physical endpoint criteria |
| [JiL (Judgment-in-the-Loop)](#jil-wam-calibration) | 2026-11-23 | GPT-6 Astra | orchestrator | frozen learned policy | sim+real | benchmark success checks (RoboTwin 2.0, LIBERO-Plus); real-world scorer not stated |
| [MFM-VLA](#mfm-vla) | 2026-11-23 | GPT-6 Astra | orchestrator | jointly trained | sim+real | benchmark environments in sim; real-world judge not stated |
| [SuperNav-1.5](#supernav-1-5) | 2026-11-23 | GPT-5.6-terra (high reasoning effort), KIMI-k3-256k (ablation), GLM-5.3-flash (ablation), GPT-6.1-sol (embodied QA) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark metrics in simulator (SR/SPL, 1 m threshold); real robot qualitative only |
| [Contact Harness](#contact-harness) | 2026-11-22 | GPT-6 Astra, Claude Fable 5.1, Claude Fable 5.2 | direct | analytic (IK / waypoints / scripted) | sim+real | task-specific success criteria (real: insertion counts only at the mechanical limit; judge not named); sim: task checks, Write judged by a person (VLA Write runs judged by GPT-6 Astra) |
| [Waddle-1](#waddle-1) | 2026-11-20 | a set of cloud LLMs (not named) | orchestrator | frozen learned policy | real | Robocurve human grader (not blinded) |
| [TRIP (Tripwire)](#trip-tripwire) | 2026-11-20 | GPT-6.1-sol, GPT-6 Astra, Claude Opus 5.5, Qwen3.5-9B (tripwire VLM) | orchestrator | frozen learned policy | sim+real | RoboCasa365 task check + geometric capsule-box human-contact check (sim); task outcome with no contact with the person (real) |
| [NavRSI](#navrsi) | 2026-11-20 | GPT-6-Astra, GPT-6-Luna, GPT-5.6-Sol, GPT-6.1-Terra, GPT-6.1-Sol, GPT-6.2-Sol, GPT-6.2-Astra, Claude Sonnet-5, Claude Opus-5, Claude Opus-5.5, Claude Fable-5, Claude Fable-5.2, Gemini-3.8-Flash, Gemini-4-Hydrogen, Qwen3.7-Flash, Qwen3.8-Flash, Qwen3.8-27B | self-improving | none | sim+real | VLN-CE standard metrics in simulator (NE/OSR/SR/SPL); real-world judging not stated |
| [Embodied-Harness](#embodied-harness) | 2026-11-20 | GPT-6 Astra | self-improving | analytic (IK / waypoints / scripted) | sim+real | benchmark success checks (RoboTwin 2.0, RoboSPA, RMBench); real-world judging not stated |
| [EvoTER](#evoter) | 2026-11-20 | gpt-6.1-sol | self-improving | frozen learned policy | sim+real | 'externally evaluated task outcome' (RoboCasa365 checker in sim); real-world judge not stated |
| [EmbodyAgent](#embodyagent) | 2026-11-19 | Astra Medium (black-box teacher), Qwen3.5-9B (student) | agentic / code | none | sim | LIBERO BDDL success predicate |
| [RoC](#reasoning-on-call) | 2026-11-19 | GPT-6.1 Sol (xhigh), FastWAM (low-level) | orchestrator | frozen learned policy | sim+real | — |
| [UniCraft](#unicraft) | 2026-11-19 | GPT-6 Astra, Gemini 3.8 Flash, DeepSeek-V4.1-Flash, transfer: GPT-6.1 Sol, GPT-6.1 Terra, MiniMax M3.1 Flash | self-improving | analytic (IK / waypoints / scripted) | sim | native benchmark success checks |
| [A²-VLA](#a2-vla) | 2026-11-19 | GPT-6 Astra | orchestrator | jointly trained | sim+real | task-specific success criteria (simulated retargeting checks; real-robot judge not stated) |
| [InteractVLA](#interactvla) | 2026-11-17 | vision-language agent | orchestrator | frozen learned policy | sim | benchmark checkers |
| [Gemini 4 Hydrogen](#gemini-4-hydrogen) | 2026-11-17 | Gemini 4 Hydrogen (gemini-4-hydrogen) | agentic / code | — | real | — |
| [ForceHarness](#forceharness) | 2026-11-16 | GPT-6 Astra, GPT-6.1 Sol, Claude Fable 5.2 | agentic / code | analytic (IK / waypoints / scripted) | sim+real | human operator (real); ForceBench public evaluator; HiddenPhys code check on final state |
| [ATLAS](#atlas) | 2026-11-13 | Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, GPT-6.2 Astra, Qwen3-VL-32B | orchestrator | frozen learned policy | sim+real | authors |
| [PEAR / RURL](#pear-rurl) | 2026-11-13 | open-weight 27B reasoning model (RL-trained) | direct | analytic (IK / waypoints / scripted) | sim+real | — |
| [Reins](#reins) | 2026-11-12 | GPT-6.1 Sol, GPT-6 Astra, Claude Opus 5.5 | agentic / code | analytic (IK / waypoints / scripted) | real | — |
| [ACE-CaP-0](#ace-cap-0) | 2026-11-12 | coding agent (development time only) | self-improving | analytic (IK / waypoints / scripted) | real | — |
| [H2E](#h2e) | 2026-11-12 | LLM planner (teacher) + 8B VLA (student) | self-improving | trained by the agent | sim | benchmark |
| [silos-0](#silos-0) | 2026-11-08 | GPT-6.1 Sol (high reasoning effort, API-hosted) | direct | analytic (IK / waypoints / scripted) | sim | RoboLab native task scoring (simulator checker), run by the RoboLab leaderboard; MolmoSpaces oracle success |
| [AMP1](#amp1) | 2026-11-06 | Claude Opus 5.5 (main real-world), Gemini 4 Argon, 13 models incl. 6 open-weight | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers (sim); experimenters (real) |
| [DiMuRe](#dimure) | 2026-11-03 | DeepSeek V4.1 Flash (terminal replanning) | agentic / code | analytic (IK / waypoints / scripted) | sim | LIBERO-Disturb task checks |
| [uni-robot-agent](#democratizing-rua) | 2026-11-01 | Qwen3.8-Flash-Next (open-weight) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | — |
| [LEXP](#lexp) | 2026-10-30 | GPT-6 Astra, Opus 5.5, Sol 5.6 | self-improving | none | real | human annotation against predefined completion criteria, independent of the actor's own declaration |
| [Frontier models on LIBERO-10](#libero10-frontier) | 2026-10-21 | GPT-6 Astra, GPT-6.1 Sol, GPT-6 Luna, Claude Opus 5, Claude Opus 5.5, Gemini-4 Argon | direct | analytic (IK / waypoints / scripted) | sim | LIBERO checker |
| [Astra as visuo-tactile policy](#astra-visuotactile) | 2026-10-19 | GPT-6 Astra (xhigh) | direct | none | sim | simulator checker (official success criteria; one task's criterion relaxed) |
| [Bitter Lesson → Robotics](#bitter-lesson-robotics) | 2026-10-18 | 9 frontier multimodal LMs at multiple effort / service tiers | direct | analytic (IK / waypoints / scripted) | real | — |
| [Recursia](#recursia) | 2026-10-17 | GPT-6 Astra (physical runs), Claude Opus 5.5 (low effort, verifier calls) | self-improving | analytic (IK / waypoints / scripted) | sim+real | official LIBERO-Pro evaluator (sim); manual assessment (real) |
| [SCOPE](#scope-program-edits) | 2026-10-16 | GLM-5.3-Flash (local) | self-improving | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers (sim); held-out physical placements (real) |
| [Astranomy](#astranomy) | 2026-10-14 | GPT-6 Astra | direct | analytic (IK / waypoints / scripted) | sim | RoboLab task checkers |
| [SEAR](#sear) | 2026-10-13 | 7 frontier LMs | self-improving | trained by the agent | sim+real | benchmark with controls |
| [ReTrace](#retrace) | 2026-10-11 | GPT-6 Astra (high, learner), GPT-6 Astra-low, GPT-6 Sol-xhigh | self-improving | none | real | — |
| [PhysEvo](#physevo) | 2026-10-06 | Astra (frozen; task agent and meta-agent) | self-improving | none | sim+real | RoboDojo native evaluator (sim); authors' rubric (real) |
| [OpenRUA](#openrua) | 2026-10-01 | Claude Code + Claude Opus 5 | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark checkers |
| [Real2Gym](#real2gym) | 2026-09-29 | GPT-6 Astra (medium reasoning), baselines: GPT-6 Astra Direct Mode, GPT-5.6 Sol xhigh | self-improving | analytic (IK / waypoints / scripted) | sim+real | predefined completion criteria and human inspection |
| [DualManip](#dualmanip) | 2026-09-25 | GPT-5.6 Terra, Qwen3.5-2B | orchestrator | frozen learned policy | real | not stated (success counts per task) |
| [RAPID](#rapid) | 2026-09-24 | coding agent | agentic / code | analytic (IK / waypoints / scripted) | sim+real | — |
| [HarnessPAI](#harnesspai) | 2026-09-24 | — | orchestrator | frozen learned policy | sim+real | — |
| [RACaP](#racap) | 2026-09-24 | GPT-5.6 (teacher), Qwen3-VL-8B-Instruct (distilled) | self-improving | analytic (IK / waypoints / scripted) | sim | benchmark checkers |
| [HuGo](#hugo) | 2026-09-24 | gpt-5.4 | orchestrator | frozen learned policy | sim+real | simulator task checks; hardware trials on a Unitree G1 |
| [LLM as Policy on RoboDojo](#robodojo-astra) | 2026-09-21 | GPT-6 Astra, GPT-5.5, DeepSeek-Flash | direct | analytic (IK / waypoints / scripted) | sim | RoboDojo checker |
| [AquaCap](#aquacap) | 2026-09-19 | DeepSeek-V4-Pro (policy), DeepSeek-V4-Flash (coding), Qwen3.7-Flash (VLM) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | task-specific success criterion (lift held, transport within distance) |
| [GPT-Policy](#gpt-policy) | 2026-09-16 | GPT-6 Astra and others | self-improving | analytic (IK / waypoints / scripted) | real | — |
| [AGP](#agent-as-policy) | 2026-09-11 | general-purpose agent | agentic / code | analytic (IK / waypoints / scripted) | real | authors |
| [Show-Harness](#show-harness) | 2026-09-09 | closed frontier VLMs, small open VLMs (fine-tuned) | direct | analytic (IK / waypoints / scripted) | sim+real | — |
| [GTA-2](#gta-2) | 2026-09-09 | Gemini 3.1 Pro (all agents) | agentic / code | analytic (IK / waypoints / scripted) | real | authors |
| [SyncWorld](#syncworld) | 2026-09-08 | GPT-6.1 Sol, Claude Opus 5.5 | direct | none | sim | RoboLab simulation task success (checker not described further in the paper) |
| [EMERGE-Policy](#emerge-policy) | 2026-08-30 | — | orchestrator | frozen learned policy | sim+real | — |
| [Push-T, revisited](#push-t-agentic) | 2026-08-18 | Claude Code with Fable 5 | agentic / code | analytic (IK / waypoints / scripted) | sim | gym_pusht coverage threshold (simulator checker) |
| [Gemini Robotics 2](#gemini-robotics-2) | 2026-07-30 | Gemini Robotics ER 2, Gemini Robotics 2 (VLA), Gemini Robotics On-Device 2 | orchestrator | jointly trained | real | — |
| [STeP](#step-stl) | 2026-07-20 | GPT-5.4 | agentic / code | analytic (IK / waypoints / scripted) | sim+real | simulator checker (LIBERO / LIBERO-PRO); not stated (real) |
| [Harness VLA](#harness-vla) | 2026-07-09 | LLM coding agent | orchestrator | frozen learned policy | sim+real | benchmark checkers |
| [Claude on robotics](#anthropic-robotics) | 2026-07-09 | Claude Mythos Preview, Opus 4.5–4.7, GPT-5.4, Gemini 3.1 Pro, Kimi K2.6, Qwen 3.6+ | direct | frozen learned policy | sim+real | simulator; informal real Go2 runs |
| [ASPIRE](#aspire) | 2026-06-30 | Claude Opus 5.5 (best), other frontier models | self-improving | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers |
| [SPARK](#spark-bt) | 2026-06-29 | Qwen3.8-27B (4-bit, local; sim main table), Gemini 3.5 Flash (hardware), gemini-3.1-pro-preview (ablation) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers (sim); hardware trials |
| [InSight](#insight-steerable-vla) | 2026-06-23 | Gemini 3 Flash | self-improving | trained by the agent | sim+real | ground-truth state (sim); human against binary criteria (real); VLM filters acquisition rollouts |
| [ENPIRE](#enpire) | 2026-06-18 | frontier coding agents | self-improving | trained by the agent | real | automatic verifier |
| [Project Fetch: Phase two](#project-fetch-2) | 2026-06-18 | Claude Opus 4.7 (Claude Code, adaptive thinking, max effort) | agentic / code | analytic (IK / waypoints / scripted) | real | researchers (timed completion, qualitative success) |
| [BiCICLe](#bicicle) | 2026-04-22 | GPT-5-mini (gpt-5-mini-2025-08-07), Qwen 2.5 7B (replication) | direct | analytic (IK / waypoints / scripted) | sim+real | TWIN simulator checker (sim); not stated (real) |
| [CoEnv / CoEx](#coenv-coex) | 2026-04-07 | Claude Code (code agent), GPT-5.6 Sol (planner) | agentic / code | analytic (IK / waypoints / scripted) | sim+real | twin verifier (privileged state) during exploration; task milestones on the real robots |
| [CaP-X](#cap-x) | 2026-03-23 | 12 models incl. Gemini 3 Pro, GPT-5.2, Claude Opus 4.5 | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers |
| [NovaPlan](#novaplan) | 2026-02-23 | GPT-5.2 | orchestrator | analytic (IK / waypoints / scripted) | real | human |
| [UniManip](#unimanip) | 2026-02-13 | Qwen3-VL-4B | agentic / code | analytic (IK / waypoints / scripted) | sim+real | benchmark checkers (sim); trial success criterion on hardware (object in receptacle, no e-stop or intervention) |
| [FAEA](#faea) | 2026-01-28 | Claude Agent SDK (unmodified) | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark checkers |
| [ALRM](#alrm) | 2026-01-27 | 10 LLMs; best closed: Claude-4.1-Opus; best open: Falcon-H1-7B | agentic / code | analytic (IK / waypoints / scripted) | sim | benchmark checkers |
| [Gemini Robotics 1.5](#gemini-robotics-1-5) | 2025-10-02 | Gemini Robotics-ER 1.5 (orchestrator), Gemini Robotics 1.5 (VLA) | orchestrator | jointly trained | real | — |

<a id="direct"></a>
## 🎯 Frontier Model as Direct Policy

*The general-purpose model itself emits the next action (end-effector pose, joint target, trajectory) at every step. No learned System 1 underneath; the only thing below it is IK / a position controller.*

<details open><summary><b>17 entries</b> + 35 cross-listed</summary>

<a id="mobilerua"></a>
- **[MobileRUA: An Agent Framework for Household Mobile Manipulation](https://arxiv.org/abs/2612.14377)**
  Peking University, Tsinghua University, The University of Hong Kong, HKUST (GZ), Chinese Academy of Sciences, Sun Yat-sen University · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.14377)] [[Project](https://kaname-madoka18.github.io/mobilerua-page/)] [[Code](https://github.com/kaname-madoka18/MobileRUA)] ![stars](https://img.shields.io/github/stars/kaname-madoka18/MobileRUA?style=flat-square&label=%E2%98%85)  
  A single M-LLM drives long-horizon household mobile manipulation via reachability-mask and TSDF-map spatial prompts plus switchable goal-level and motion-level primitives. 'Without per-task training or routing, MobileRUA (GPT-6.2-sol) achieves a 0.5485 Q-score and 42.00% success rate on 100 BEHAVIOR-1K tasks, exceeding RoboHarness V2 (0.4572, 26.00%), and reaches a 70.5 five-dimension average on 37 RobotAgentBench tasks, surpassing Codex / Astra 6.2 (62.3).' It trails the task-routed HiPhys-RSI '(0.6828, 48.20%)'.  
  <sub>**Model:** GPT-6.2-sol, GPT-6.1-sol · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** At each event-driven decision turn the M-LLM (medium reasoning effort, episode-persistent context, filesystem sandbox) issues one parameterized primitive call: goal-level (map goal/heading navigation, grasp point picked on the head image) or motion-level (waypoints, raw base velocity, delta EEF, torso, gripper force, joint commands). Onboard controllers execute at 30 Hz (B1K: cuRobo planar path planning + MPC, numerical IK from RoboHarness; RAB: grid A*, damped least-squares IK) and return an execution receipt. Prompts include a composite of head image with projected left/right reachability masks and grasp preview, a top-down TSDF map built online by ORB-SLAM3, wrist views, and offline natural-language task priors extracted once per task from training demonstrations · **Eval:** sim · **Judged by:** native benchmark evaluators (BEHAVIOR-1K BDDL Q-score/success in OmniGibson v3.9.1; RobotAgentBench official five-dimension protocol); baselines are leaderboard numbers or computed from public trajectories · **Trials:** B1K: all 100 tasks, one episode per task (public instance 301); backbone comparison and ablations on T00-T19 (20 episodes per variant); RAB: 37 tasks over 100 initial states (2-6 per task, allocated adaptively); backbone comparison on 37 paired initial states · **Speed/cost:** B1K (GPT-6.2-sol): 170.7 wall-clock min per episode, of which 128.2 min waiting on M-LLM inference; 276.5 decision turns per episode (37.0 s per decision); 101.51M total tokens per episode (367.1K tokens/decision, 4.38K uncached input and 201.5 output tokens/decision; 98.81% prompt cache hit rate); USD cost not reported</sub>  
  ⚠️ <sub>Authors: 'current RUA policies would still face severe control response delays when deployed in real-world homes'; '29 of 100 B1K tasks reach the wall-clock cutoff' (scored by terminal state). No tactile sensing; 'the policy struggles to recover immediately after colliding with obstacles' (T04 and T11 score 0.000). The host 'pauses physics stepping' while the model decides. Task priors are extracted offline from training demonstrations by an M-LLM. One episode per B1K task; MobileRUA runs on public instance 301 while Verified leaderboard entries were 'evaluated by the organizers on their test splits'; the RoboHarness V2 baseline is from public trajectories (GPT-6 Astra, OmniGibson v3.9.3). RAB comparisons are against a leaderboard snapshot, with initial states allocated adaptively. Simulation only; no real-robot results.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="physguide"></a>
- **[PhysGuide: Steering Robotic Actions through Active Physical Perception](https://arxiv.org/abs/2612.13239)**
  Peking University, National University of Singapore, ShanghaiTech University, Institute of AI for Industries · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.13239)]  
  An LLM agent probes objects through controlled visuo-tactile interactions, gets quantitative property estimates from a learned estimator ('98.00% tolerance-based validation accuracy'), and uses them to pick actions in closed loop. On the new eight-task PhysVarBench it reaches '68.00% average success', vs 20.38% for the best baseline N0-VTLA (pi0.5 11.88%, N0-TWAM 17.38%, Fast-WAM 8.50%); on four real-world tasks 51.25% vs 12.50% for pi0.5. Without the estimates the agent drops to 23.50%, and without camera calibration to 24.88%; baselines given the same estimates in their prompts gain only 0.13-4.25 points.  
  <sub>**Model:** GPT-6.1 Sol · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A persistent LLM session (GPT-6.1 Sol, medium reasoning) calls predefined visuo-tactile sensing protocols, then a frozen learned Transformer estimator that returns friction, mass, CoM offset, inertia or Young's modulus; with task priors, formula hints and camera calibration it computes action parameters and sends up to two ordered primitives per act_chunk call (Cartesian motion, gripper, device actuation, hold, stop) to a shared executor, which returns fresh images and robot measurements for the next decision · **Eval:** sim+real · **Judged by:** simulator: task-specific outcome criteria on executed trajectories (release, stability, transport mode); real-world success criterion not detailed · **Trials:** PhysVarBench (8 sim tasks): 100 trials per task per policy; real Franka Research 3: 4 tasks x 20 trials per policy</sub>  
  ⚠️ <sub>No limitations section. Authors: 'Inertial Reorientation remains difficult' (15% real, 43% sim) and coupled-property tasks are harder (54.00% vs 76.40% single-property). The harness supplies task-specific physical priors, formula hints and camera calibration, and gates the agent through fixed sensing stages; the real-world runs use prerecorded sensing motions. Baselines are trained on 100 (real) demonstrations per task. Latency and API cost are not reported. No code or project link.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="eva-sparse-planning"></a>
- **[EVA: Geometry-Grounded Sparse Planning for Robotic Manipulation](https://arxiv.org/abs/2612.09399)**
  University of Maryland, College Park · *Paper* · 2026-12-06 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.09399)]  
  A VLM given metric 3D grounding plans several end-effector waypoints per call instead of one short motion. 'Across 3,000 paired LIBERO-PRO scenes with position or task perturbations, EVA achieves 83.2% success (standard control-step limits) versus Guava's 64.4% (native budget)', both with Opus 5.5; 'multi-waypoint execution raises success from 69% to 82%'. On a real arm EVA scores higher on all five tasks with 'a 5.2 times real-world speedup over Guava (mean trial time: 58 vs. 301 seconds)'.  
  <sub>**Model:** Claude Opus 5.5 (written 'Opus 5.5' in the paper), Qwen3.5-4B (open, matched comparison) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Depth (FoundationStereo, or RGB-D) is back-projected into the robot base frame; the VLM gets a numbered RGB image plus a table of region positions, sizes and orientations, and can query extra pixels for 3D point, normal and local shape. Per planning round it emits an ordered sequence of end-effector waypoints (position, approach direction, closing axis, gripper state, optional stop-on-empty-grasp); a local IK controller executes the whole sequence without further VLM calls and returns before/after images, updated geometry and an execution log for verification and replanning. A fixed guidance library, derived by the VLM from LIBERO development rollouts, is retrieved at evaluation · **Eval:** sim+real · **Judged by:** LIBERO-PRO goal predicate, counted successful 'if it satisfies the benchmark goal predicate at any step within the evaluation budget'; real-robot tasks scored by the authors (lid counts, half credit for partial drawer completion) · **Trials:** LIBERO-PRO paired comparison: 3,000 scenes (Object/Goal/Spatial × position/task perturbations, 500 each; 50 trials per task); Table I: 4,000 LIBERO-PRO + 2,016 LIBERO-Plus episodes; standard LIBERO 2,000; ablations 100 episodes per setting; real UFACTORY 850: 5 tasks × 20 trials per method · **Speed/cost:** LIBERO-PRO (1,713 pairs both solve): mean episode wall time 139.9 s vs 350.2 s for Guava, 3.8 vs 12.9 VLM calls; real robot mean 58 s and 1.41 VLM calls per trial vs 301 s and 12.6 for Guava</sub>  
  ⚠️ <sub>No limitations section; future work is to 'distill EVA's planning capabilities into a lightweight VLM to reduce inference latency'. Success counts if the goal predicate holds at any step (not final state). Budgets differ: EVA runs under standard control-step limits, Guava under its native 25-decision cap, under which it averages 1,154 control steps; within the standard limits Guava reaches the goal in 3 of 3,000 episodes (0.1%). EVA's total VLM request time and tokens are higher than Guava's (87.3 vs 29.0 s). Guidance library was derived from LIBERO development rollouts. The VLM backbone for Table I (LIBERO-PRO mean 77.01%, LIBERO-Plus 77.38%) is not stated; baselines there are published numbers from LIBERO-trained checkpoints. FoundationStereo depth (ground-truth depth gives 83 vs 82 of 100 in ablation). No code or project link. Not the same work as the existing entry 'eva-self-improving-embodied-agents'.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="robomatch"></a>
- **[RoboMATCH: Monitoring-Augmented Task and Control Hierarchy for Adaptive Multi-Timescale Coordination in Generalist Robot Manipulation](https://arxiv.org/abs/2611.40428)**
  Shanghai Jiao Tong University, Shanghai AI Laboratory, Xiamen University Malaysia · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40428)]  
  Makes direct end-effector control by a frontier model adapt its horizon: long pose-waypoint batches in free space, short increments near contact, and per-step monitors that cut a batch short. 'Evaluated across six RoboDojo manipulation tasks, MATCH boosts the average task score from 0.338 to 0.683 while reducing action decision batches by 24.6%, outperforming direct model control even with lower reasoning effort' (GPT-6 Astra at Low vs GAP Direct at XHigh). The 0.683 is above the demo-assisted RoboDawn reference (0.618).  
  <sub>**Model:** GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** In each call, GPT-6 Astra emits a subtask plan, an operation spec, an action batch and monitoring predicates. The batch is either large-step end-effector pose waypoints or fine-step relative EEF increments (at most 10 steps), with a horizon the model chooses. The predicates are restricted Python Boolean expressions over registered measurements. A local controller executes the batch. A local monitor checks the predicates at every control step without calling the model and cuts large-step batches short on a violation or a missing measurement, returning step-indexed evidence for the next call · **Eval:** sim · **Judged by:** RoboDojo native environment score (stage-transition rubric 0–100, normalized to 0–1), 'independent of the model's self-assessment'; subtask switching is declared by the model · **Trials:** 6 RoboDojo tasks × 5 layouts (Seed 0), one episode per layout; ablations on 2 tasks × 5 layouts; latency from one extra instrumented episode · **Speed/cost:** 28.07 s per model response on average; one instrumented Pack Objects Into Box episode took 88.74 min (MATCH, Low) vs 117.53 min (GAP Direct, XHigh)</sub>  
  ⚠️ <sub>Authors: 'While evaluated on the RoboDojo simulation benchmark, extending MATCH to physical robots remains future work'. Only 6 of RoboDojo's tasks, 5 layouts each, one seed. The metric is task score, not success rate. GAP Direct and RoboDawn numbers are 'Official evaluation results' (not rerun); PhysicalRSI is an 'External reference evaluated privately'. Reasoning effort differs from the baseline (Low vs XHigh). Logging anomalies left one MATCH layout and one GAP Direct layout without a score, so those task means use 4 layouts. Main runs 'did not record wall-clock timing or token telemetry'; runtime comes from a single profiled episode. Failure analysis names tracker identity drift, unavailable measurements, monitor coverage gaps and lost grasps. Authors state that privileged simulator state is 'strictly isolated' from perception and decisions.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="solve"></a>
- **[SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator](https://arxiv.org/abs/2611.34750)**
  NVIDIA (per RoboDojo leaderboard) · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.34750)] [[Project](https://serenos.github.io/solve-website)]  
  'SOLVE reaches state-of-the-art performance of 74.5% on RoboDojo and 84.5% on RoboLab, with only $1.7 per episode on average, 12x less than previous dense-control agent policies.' On a real UR12e 'the same agent achieves an 88% success rate (75 of 85 episodes) over 16 challenging zero-shot tasks.' Ablation on RoboDojo: the RoboProbe GPT-6 Astra baseline at 22.9% (154.6 calls) rises to 49.5% with sparse keyposes alone and 68.3% with query points and notes.  
  <sub>**Model:** GPT-6 Astra, GPT-6.1 Sol, Gemini 4 Argon · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Training-free multimodal LLM agent writes a sparse, ordered sequence of 6-DoF end-effector keyposes per call, observes the result and writes the next; a motion planner interpolates; keyposes grounded by sparse depth queries (triangulation, stereo or monocular depth); reflects on rollouts and distils a few rules per task · **Eval:** sim+real · **Judged by:** RoboDojo / RoboLab simulator checkers; real-robot judge not stated · **Trials:** RoboDojo official run: seed 3, 2,100 episodes (50 per task); RoboLab: 120 tasks × 5 episodes; real UR12e: 16 tasks, 85 episodes · **Speed/cost:** 'each model call takes seconds'; real robot averages 21.9 calls and 6.6 minutes per episode; $1.7 per episode with GPT-6 Astra, $0.5 with GPT-6.1 Sol (list prices), vs $21.1 cited for GPT-6 Astra Direct</sub>  
  ⚠️ <sub>Authors: 'Some real tasks require force or continuous feedback that keyposes cannot provide, and each model call takes seconds.' GPT-6.1 Sol RoboDojo rows are two runs at 5 episodes per task. RoboDojo stars the SOLVE leaderboard entry for injecting task-specific information beyond the official Detail Description (see the robodojo entry). Shirt folding was the weakest real task (6 of 10).</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="embo-harness"></a>
- **[Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness](https://arxiv.org/abs/2611.31201)**
  S-Lab, Nanyang Technological University; ACE Robotics; SenseTime Research · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31201)] [[Project](https://dravenalg.github.io/projects/Embo-Harness/)]  
  Controlled study of frontier-model-as-policy harnesses, varying prompting, planning, action execution and tool use one factor at a time on GPT-6-Astra. 'On RoboLab-120, Embo-Harness achieves an 83.3% success rate' (Score 89.2) 'compared with 57.1% for SenseNova-RoboRSI, the strongest existing baseline'; real robot (Franka FR3): 'succeeds in 15 of 20 zero-shot trials across four real-world manipulation tasks'. Probes suggest the model relies on spatial target estimation more than low-level joint/trajectory generation.  
  <sub>**Model:** GPT-6-Astra, GPT-6.1-Sol, GPT-6.1-Terra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** GPT-6-Astra (xhigh) emits short fixed-length chunks (8) of absolute end-effector targets executed via IK, plus a short multi-action-sequence tool and a VLA-refinement tool (a VLA proposes an action each step, the model refines and executes it); 640x360 two-view images · **Eval:** sim+real · **Judged by:** RoboLab-120 SR/Score metrics (sim); real-world judge not stated · **Trials:** ablations: 20 RoboLab tasks x 3 runs; full RoboLab-120: per-task episode count not stated; real: 4 tasks x 5 zero-shot trials · **Speed/cost:** harness time 10.5-14.8 min per (ablation) configuration on 20 tasks x 3 runs (Table 1); not reported for full RoboLab-120; dropping visual history cuts KV-cache hit rate from over 95% to ~25%, a '7–8× increase in uncached token consumption'</sub>  
  ⚠️ <sub>Authors: 'Our findings depend on the capabilities of current frontier models and may evolve with future advances.' and 'dexterous manipulation, locomotion, and tactile perception require additional low-level and dynamic capabilities'. Real-world failures 'primarily stem from limitations in fine-grained spatial perception'. AMP1 is excluded from the comparison because of its 'external high-accuracy depth estimator'; NVIDIA's Astranomy (74.8% on RoboLab-120) is cited only as a concurrent blog, not compared. The final recipe includes VLA refinement but the paper does not name which VLA. Recipe chosen on a 20-task RoboLab subset that is part of RoboLab-120. SenseNova-RoboRSI (the 'strongest baseline') is by the SenseNova joint team, which shares several authors with this paper.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="contact-harness"></a>
- **[Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation](https://arxiv.org/abs/2611.29377)**
  MARS Lab, Nanyang Technological University · *Paper* · 2026-11-22 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.29377)] [[Project](https://ntumars.github.io/ContactHarness/)]  
  Textual skills plus compliant force-limited execution let a frozen GPT-6 Astra do contact-rich manipulation zero-shot on Rokae and Franka arms. 'With a single prompt skill, Contact Harness achieves a full-insertion rate of 90.7% across 15 connector types' (136/150), and wiping, writing, peeling and pivoting succeed in all 40 trials. In simulation it 'reaches 96.7% success, compared with at most 68.3% for pretrained VLA baselines fine-tuned on task demonstrations' (Fable 5.1/5.2: 98.3%).  
  <sub>**Model:** GPT-6 Astra, Claude Fable 5.1, Claude Fable 5.2 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Guided by textual skills, the VLM requests vision/force/tactile/proprioception observations and issues a single command or short batch (target displacement + duration); an impedance controller with soft/hard contact-force limits executes it, regulating motion between agent decisions · **Eval:** sim+real · **Judged by:** task-specific success criteria (real: insertion counts only at the mechanical limit; judge not named); sim: task checks, Write judged by a person (VLA Write runs judged by GPT-6 Astra) · **Trials:** real: 15 connectors x 10 (150) + 4 other contact tasks x 10 + real-PC 3 x 10 + speed tests 3 x 10; sim: 6 tasks x 10 per method · **Speed/cost:** connector insertion 378 s on average, ~90% spent on model inference and observation; 96 s with fast mode + memory (IEC); 'a real-robot USB-A insertion using about 1.6 million tokens on average'</sub>  
  ⚠️ <sub>Authors: 'The main limitation is long execution time, primarily due to the agent’s reasoning latency.' Supplement: depends on a remote model service whose 'interruptions or stalls put the execution on hold and sometimes cause a failure directly'; small/occluded plugs are hard to see; 'token usage is high' (~1.6M tokens per USB-A insertion); some sockets (e.g. HDMI hidden ring) remain unsolved; uneven connector surfaces need connector-specific prompting; requires wrist force or joint-torque sensing with compliant control. Task prompts are per-task and hand-written; sim benchmark is the authors' own six tasks.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="silos-0"></a>
- **[silos-0: a bare off-the-shelf LLM planner driving analytical motion tools (RoboLab and MolmoSpaces submission)](https://github.com/tabtabtabai/silos-0)**
  TabTabTab · *Project* · 2026-11-08 · `💻 code / results`  
  [[Code](https://github.com/tabtabtabai/silos-0)] [[Post](https://research.nvidia.com/labs/srl/projects/robolab/leaderboard.html)] [[Data](https://huggingface.co/datasets/TabTabTab/robolab-silos-0)] ![stars](https://img.shields.io/github/stars/tabtabtabai/silos-0?style=flat-square&label=%E2%98%85)  
  A 'bare, off-the-shelf LLM with nothing trained on top of it', zero-shot, with no VLA or trained weights. On RoboLab-120 it scores '89.2% success (1,070/1,200), 90.4% mean progress' (leaderboard Score 94.4), the top row on the board ahead of AMP1 (86.0%); the same planner prompt and tools score '85.6 All Combined' on MolmoSpaces.  
  <sub>**Model:** GPT-6.1 Sol (high reasoning effort, API-hosted) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** An off-the-shelf GPT-6.1 Sol planner reads three RGB cameras (EGO-L/R, wrist) and proprioception and calls stereo-localization, inverse-kinematics motion and gripper tools; the policy server returns 8-step joint-position action chunks to the simulator. Up to 200 model calls per episode; images from the two most recent model turns plus full text/tool history · **Eval:** sim · **Judged by:** RoboLab native task scoring (simulator checker), run by the RoboLab leaderboard; MolmoSpaces oracle success · **Trials:** RoboLab: 120 tasks x 10 episodes = 1,200; MolmoSpaces: 7,915 episodes over nine benchmarks · **Speed/cost:** up to 200 model calls per episode</sub>  
  ⚠️ <sub>Leaderboard submission with code and per-episode recordings but no paper; the board lists it as 'Submission' (not 'Verified'). Gripper physics modified on the submitted RoboLab build (driven-joint armature, effort limit, compliant finger pads). Reproduction needs access to the same GPT-6.1 Sol API model; 'a different model is a different policy'. 10 episodes per task vs AMP1's 25. MolmoSpaces Pick-v2 Filament column 'repeats the classic Pick-v2 run'.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="libero10-frontier"></a>
- **[From Reasoning to Action: Benchmarking Frontier AI Models on LIBERO-10 Robot Manipulation Tasks](https://arxiv.org/abs/2610.30051)**
  — · *Paper* · 2026-10-21 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.30051)]  
  Best is Astra at 44%, then Gemini-4 Argon at 43%. More reasoning effort generally helps, at extra cost. Models do well on placement and struggle with precise spatial arrangement and multi-step interaction.  
  <sub>**Model:** GPT-6 Astra, GPT-6.1 Sol, GPT-6 Luna, Claude Opus 5, Claude Opus 5.5, Gemini-4 Argon · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Structured tool calls specifying target EEF poses and gripper commands · **Eval:** sim · **Judged by:** LIBERO checker · **Trials:** 18 configurations, 1,800 episodes</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="astra-visuotactile"></a>
- **[GPT-6 Astra Is a Native Visuo-Tactile Policy for Contact-Rich Manipulation](https://arxiv.org/abs/2610.26846)**
  Tsinghua University / Alibaba (Amap) · *Paper* · 2026-10-19 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2610.26846)] [[Project](https://tactalent.github.io/)] [[Code](https://github.com/ccyydd/TacTalent)] ![stars](https://img.shields.io/github/stars/ccyydd/TacTalent?style=flat-square&label=%E2%98%85)  
  First demonstration that a frontier model reads vision-based tactile images and uses contact cues, few-shot and closed loop. With visuo-tactile input Astra reaches 93.8% (UniVTAC) and 81.8% (OpenViTac), 22.9 and 13.1 points above the strongest reported specialist baselines; vision-only reaches 76.3% and 80.6%.  
  <sub>**Model:** GPT-6 Astra (xhigh) · **Below it:** none · **Interface:** Scene + tactile RGB images and in-context demos in; ordered 7-D EEF-delta + gripper commands out, converted by a benchmark adapter · **Eval:** sim · **Judged by:** simulator checker (official success criteria; one task's criterion relaxed) · **Trials:** 19 tasks (UniVTAC + OpenViTac), 210 sampled scene seeds per setting · **Speed/cost:** median response 15.4 s (vision) / 14.0 s (visuo-tactile); 335.97 million tokens, CNY 7,505.05 for both phases</sub>  
  ⚠️ <sub>Authors: simulation only; cost limits most tasks to ten episodes instead of the full 100-episode evaluation, while baselines are published full-benchmark numbers. Uses task-specific successful demonstrations in context. Tactile input hurts on some tasks.</sub>  

<a id="bitter-lesson-robotics"></a>
- **[The Bitter Lesson Comes to Robotics](https://arxiv.org/abs/2610.25287)**
  — · *Paper* · 2026-10-18 · `📝 preprint` · 🏷️ CoRL 2026 Action Gap workshop  
  [[Paper](https://arxiv.org/abs/2610.25287)] [[Post](https://lesswrong.com/posts/ndS9Xn8Qx5PppHJ3Q/the-ability-of-frontier-models-to-control-robots-is-rapidly)]  
  First broad comparison of frontier LMs on a common real-hardware manipulation suite. Models can directly control real arms but are not yet precise or efficient enough to finish within a practical action budget. Performance doubling time of 53.9 days over July–October 2026.  
  <sub>**Model:** 9 frontier multimodal LMs at multiple effort / service tiers · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Direct end-effector pose commands · **Eval:** real · **Trials:** 6 RoboDojo tasks on physical hardware · **Speed/cost:** best execution rate improved 4.4× (Jul–Oct 2026); lowest execution cost fell 6.2× (Jul–Oct 2026)</sub>  
  ⚠️ <sub>Short window (4 months) and 6 tasks: a weak basis for extrapolation. The LessWrong companion post says each trial is graded by GPT-6 Astra (H) from the three camera feeds, i.e. an LLM judge that is also one of the evaluated models; trials have a 40-action budget, and the authors call the doubling-time CI (36.1–59.5 days) 'relatively wide'.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="astranomy"></a>
- **[Astranomy: An Empirical Study of GPT-6 Astra as a Native Robot Policy](https://research.nvidia.com/labs/srl/projects/astranomy/)**
  NVIDIA Seattle Robotics Lab · *Report* · 2026-10-14 · `💬 post only` · 🏷️ CoRL 2026 LBR  
  [[Project](https://research.nvidia.com/labs/srl/projects/astranomy/)]  
  Zero-shot on RoboLab-120: Agentic 74.8%, Orchestrated 66.5%, Direct (EEF) 66.3%, against Cosmos3-Nano-Policy 36.8% and π0.5 28.0%. Ablations: the action space and the geometry in the prompt matter hugely for Direct (19.3% → 72.7% with gripper/camera geometry) but barely for Agentic.  
  <sub>**Model:** GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Three roles: Direct (EEF / joint / B-spline chunks per API call), Agentic (persistent Codex session with tools), Orchestrated (reviews or overrides Cosmos3-Nano-Policy proposals) · **Eval:** sim · **Judged by:** RoboLab task checkers · **Trials:** 120 tasks × 5 seeds · **Speed/cost:** Direct 18.56 s/call; Agentic 13.37 s; π0.5 46.96 ms; Direct $1.96, Orchestrated $17.72, Agentic $36.40 per episode</sub>  
  ⚠️ <sub>Sim only; 5 episodes per task (authors flag this); no arXiv yet. Putting Astra on top of a weak System 1 (Orchestrated) did not beat Astra alone.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="robodojo-astra"></a>
- **[An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond](https://arxiv.org/abs/2609.24170)**
  — · *Paper* · 2026-09-21 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.24170)] [[Post](https://robodojo-benchmark.com/report/gpt-6-astra-eval)]  
  Frames the question in System 1 / System 2 terms. Astra: 22.48% success, Score 28.97, ranking above all 40 public policies; GPT-5.5 0.88% and DeepSeek-Flash 1.92%. Capability is sharply polarized: good at semantic generalization, poor at precision, dynamic control, and bimanual coordination. One-shot demos give no aggregate gain.  
  <sub>**Model:** GPT-6 Astra, GPT-5.5, DeepSeek-Flash · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** LLM as policy with shared post-processing · **Eval:** sim · **Judged by:** RoboDojo checker · **Trials:** 42 tasks × 50 episodes (Astra, GPT-5.5); 10 (DeepSeek)</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="show-harness"></a>
- **[Show-Harness: Just a VLM Agent Can Play Robots](https://arxiv.org/abs/2609.10522)**
  Show Lab, NUS · *Paper* · 2026-09-09 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2609.10522)] [[Project](https://showlab.github.io/Show-Harness/)] [[Code](https://github.com/showlab/Show-Harness)] ![stars](https://img.shields.io/github/stars/showlab/Show-Harness?style=flat-square&label=%E2%98%85)  
  Argues the right interface unlocks VLM capability without extra capacity: zero-shot control with closed frontier VLMs, and small open VLMs adapted with a few GPU-hours. GUMI extends the same action space to GUI-based demonstration collection.  
  <sub>**Model:** closed frontier VLMs, small open VLMs (fine-tuned) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Discrete semantic action units that embodiment-specific interpreters ground deterministically; the VLM stays responsible for fine-grained physical decisions · **Eval:** sim+real</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="syncworld"></a>
- **[SyncWorld: Visual Calibration Enables World Models as Zero-Shot Simulators](https://arxiv.org/abs/2609.09155)**
  UMass Amherst, UC Berkeley, NYU, Harvard · *Paper* · 2026-09-08 · `📄 peer-reviewed` · 🏷️ NeurIPS 2026  
  [[Paper](https://arxiv.org/abs/2609.09155)] [[Project](https://umass-embodied-agi.github.io/SyncWorld/)]  
  An action-conditioned world model, given a visual calibration clip in context, lets frozen VLM policies preview their own grasp and release chunks. On a 15-task RoboLab subset, 'imagining with SyncWorld raises the success rate of GPT-6.1 Sol from 42.0% to 51.3% and that of Claude Opus 5.5 from 18.7% to 39.3%', against an oracle reference that shows true simulator frames (62.0% and 40.7%). The policies imagine in 'about one in six decisions for GPT-6.1 Sol and one in four for Claude Opus 5.5'.  
  <sub>**Model:** GPT-6.1 Sol, Claude Opus 5.5 · **Below it:** none · **Interface:** Following the Astranomy Direct Policy setting, each stateless request gives the VLM the instruction, left-shoulder, right-shoulder and wrist images plus proprioception at three time steps; it replies with a chunk of 3-15 absolute end-effector targets (15 Hz, consecutive targets at most 2 cm / 0.1 rad apart). Before a chunk that closes or opens the gripper it may ask SyncWorld (action-conditioned Cosmos3-Nano world model, never trained on RoboLab, conditioned on one calibration clip per task) to imagine the chunk in all three views up to just before the gripper moves; the same VLM checks the imagined frames and revises (at most two imaginations per decision, eight per gripper phase) · **Eval:** sim · **Judged by:** RoboLab simulation task success (checker not described further in the paper) · **Trials:** 15-task subset of RoboLab, 10 episodes per task from each task's fixed default scene (150 per condition); one GPT-6.1 Sol + SyncWorld episode lost to an infrastructure fault counted as failure · **Speed/cost:** 41.9 s / 41.1 s mean generation per imagination on one B200 (47.0 s / 46.4 s with encoding and decoding)</sub>  
  ⚠️ <sub>Gains vanish at higher reasoning effort: GPT-6.1 Sol at medium effort already reaches 70.7% direct, and imagination (67.3%) and the oracle (69.3%) do not improve on it. Imagination stops before contact, so 'failures that arise afterwards, such as an object slipping out of the grasp, cannot be caught'; SyncWorld 'does not yet predict contact outcomes reliably'. 15 of RoboLab's 120 tasks, 10 episodes each from a fixed default scene; GPT-6.1 Sol at low and Claude Opus 5.5 at medium reasoning effort; each imagination costs about 41-47 s of GPU time. Simulation only. The frontier-model experiment appears in arXiv v2 (2026-12-07); the v1 abstract has no policy numbers.</sub>  

<a id="anthropic-robotics"></a>
- **[How Claude performs on robotics tasks](https://www.anthropic.com/research/claude-plays-robotics)**
  Anthropic (Frontier Red Team) · *Report* · 2026-07-09 · `💬 post only`  
  [[Post](https://www.anthropic.com/research/claude-plays-robotics)]  
  'Interface matters as much as the model.' Direct joint control mostly fails: best LIBERO full-task success is 5.5%, and no model stands a collapsed G1 up. Supervising pretrained controllers works far better. However, every model did worse supervising MolmoAct than MolmoAct alone on its own tasks, while beating it on novel tasks.  
  <sub>**Model:** Claude Mythos Preview, Opus 4.5–4.7, GPT-5.4, Gemini 3.1 Pro, Kimi K2.6, Qwen 3.6+ · **Below it:** frozen learned policy · **Interface:** Four interfaces compared: direct torques/commands, programmatic controller, model-designed RL, high-level steering of a gait or VLA (MolmoAct) · **Eval:** sim+real · **Judged by:** simulator; informal real Go2 runs · **Trials:** 35 per cell (200 for LIBERO-40) · **Speed/cost:** ≈0.2–0.4 Hz non-reasoning calls vs ≈83 Hz needed for quadruped control</sub>  
  ⚠️ <sub>Simulator paused between calls (best-case capability); prompts not tuned per model.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="bicicle"></a>
- **[Bimanual Robot Manipulation via Multi-Agent In-Context Learning](https://arxiv.org/abs/2604.20348)**
  Sapienza University of Rome · TU Darmstadt · *Paper* · 2026-04-22 · `📄 peer-reviewed` · 🏷️ CoRL 2026  
  [[Paper](https://arxiv.org/abs/2604.20348)] [[Project](https://alesspalma.github.io/bicicle)]  
  Off-the-shelf text LLMs control two arms through in-context learning with no fine-tuning. 'Evaluated on 13 tasks from the TWIN benchmark, BiCICLe achieves 70.5% average success rate, outperforming the best training-free baseline by 6.1 percentage points'; real bimanual Franka: 60.0% Lift Box, 40.0% Open Pot, 60.0% Cleanup.  
  <sub>**Model:** GPT-5-mini (gpt-5-mini-2025-08-07), Qwen 2.5 7B (replication) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Text-serialized object poses and few-shot demos in the prompt; a leader LLM agent predicts one arm's discretized end-effector keyframes, a follower agent predicts the other arm conditioned on the leader; executed keyframe by keyframe with re-observation · **Eval:** sim+real · **Judged by:** TWIN simulator checker (sim); not stated (real) · **Trials:** 13 TWIN tasks × 3 seeds × 100 episodes; 3 real tasks × 10 trials · **Speed/cost:** median 125.3s LLM wall time per episode (Lift Ball, GPT-5-mini)</sub>  
  ⚠️ <sub>Simulation uses ground-truth segmentation masks; the discrete keypose interface caps precision; bounded by context window and API latency.</sub>  

**Cross-listed here:**

- ↪ **[RoboLive / Latent2Target](#robolive)**: RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Phycoder / SPARK](#phycoder)**: Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[FlashRUA](#flashrua)**: FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[ToaSt (Touch as a State)](#toast-touch-as-state)**: ToaSt: Touch as a State for Agentic Robot Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[RoboMetriX](#robometrix)**: RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[SpecMotion](#specmotion)**: SpecMotion: Toward Open-Ended Robot Motion Control <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Thinking Faster (bicycle G1)](#thinking-faster)**: Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[SnowBall](#snowball)**: Robots Should Not Start Over <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Robots' Last Exam (RLE)](#robots-last-exam)**: A Pilot of Robots' Last Exam <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[EmbodiVerse](#embodiverse)**: EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Visual Attacks on Robot Agents](#visual-attacks-robot-agents)**: Robot Control Does Not Make Agents More Robust to Visual Attacks <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[RoboEscape](#roboescape)**: RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RoboVerify](#roboverify)**: RoboVerify: A Self-Verification Framework for Agentic Robotics <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Dex-S0](#dex-s0)**: Dex-S0: A Hand-Object Interaction Controller to Map Coarse Behaviors into Fine-Grained Actions <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[ICLWorld](#iclworld)**: ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Atomic Policy](#atomic-policy)**: Atomic Policy: Composing Atomic Manipulation Skills with Agentic Reasoning <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[WorldLeague](#worldleague)**: WorldLeague: Benchmarking Physical Agency <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[SayDo](#saydo)**: SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RoboWild](#robowild)**: RoboWild: Can Frontier Models Generalize to Robot Use in the Wild? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[NavRSI](#navrsi)**: NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Embodied-Harness](#embodied-harness)**: Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboColiseum](#robocoliseum)**: RoboColiseum: Co-evolution of Simulation, Evaluation, and Models <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[ROSWorld](#rosworld)**: ROSWORLD: When Digital Task Competence Meets Physical Execution <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[AgentRoboCritic](#agentrobocritic)**: AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[Gemini 4 Hydrogen](#gemini-4-hydrogen)**: Gemini 4 Hydrogen: a faster model for general purpose robotics <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[ForceHarness](#forceharness)**: ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[PEAR / RURL](#pear-rurl)**: Training Reasoning Models in Simulation to Natively Use Real Robots <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Claude Fable 5.2 (RoboDojo Sim)](#claude-fable-5-2)**: Introducing Claude Fable 5.2 and Claude Mythos 5.2 <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[LEXP](#lexp)**: Learning from Physical Experience:Context-Space Adaptation for Robotic Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Ember-0 (XDOF)](#xdof-ember-0)**: Ember-0: A benchmark for LLMs in the real world <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[ReTrace](#retrace)**: ReTrace: Cross-Stage Failure Attribution for Self-Improving Robotic Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[PhysEvo](#physevo)**: PhysEvo: Astra Can Act, Let It <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboDojo-RC Tier 1](#robodojo-rc-tier1)**: RoboDojo-RC Tier 1: real-world leaderboard of frontier models, agents and VLAs (Robocurve) <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Robocurve Astra eval](#robocurve-astra)**: GPT-6 Astra vs Claude Fable 5 / 5.1 on bimanual YAM arms <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RoboSpoof](#robospoof)**: You Can't See Everything: Perceptual Attacks on Embodied AI <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>

</details>

<a id="agentic"></a>
## 🧑‍💻 Agentic & Code-Writing Policies

*The model acts through a harness: it writes and runs code against sensing/perception/motion APIs, observes the outcome, and repairs. Learned System 1 is absent; motion is analytic (IK, waypoints, ROS).*

<details open><summary><b>43 entries</b> + 62 cross-listed</summary>

<a id="dataset-as-policy"></a>
- **[Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378)**
  Sharpa Robotics, Nanyang Technological University · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.14378)] [[Project](https://jingliangli.com/DaP/)]  
  A coding agent composes and adapts contact snippets from a teleoperation dataset into dexterous task programs for unseen objects, scenes and a new eight-stage task, without policy training or new demonstrations. 'Over these five test cases, DaP succeeds in 40 of 50 trials, compared with 9 for RAX and none for π0.5', i.e. '80% of trials, against 18% for a coding agent without contact snippets and 0% for a VLA model fine-tuned on the same dataset'. Verified DaP runs also serve as demonstrations: pi0.5 fine-tuned on 50 of them 'succeeds in 9 of 10 trials and completes the task faster than DaP'.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A coding agent (Claude Opus 5.5) plans a path per hand on a snippet graph built from the public 300-hour SharpaDex v1.0 teleoperation dataset (contact snippets: grasp, manipulation, release, segmented at fingertip-force contact changes) and writes a Python task program that retrieves snippets, connects them with collision-checked motion planning, and codes motions no snippet covers (e.g. stirring). Each snippet is adapted at run time by stereo shape fitting (agent-chosen contact placement) and tactile-guided finger closing; failed contacts return to the agent, which revises and resumes. Contact-rich finger motion comes only from snippets; no policy training · **Eval:** real · **Judged by:** authors' per-task success criteria on a real Sharpa North robot (e.g. cap fully detached and held; all eight stages completed) · **Trials:** 10 trials per test case x 5 test cases (3 bottles for cap unscrewing, pick and place under flashing light, 8-stage salt task) = 50 per method (DaP, RAX, pi0.5); data engine: 10 DaP trials and 10 trials of pi0.5 fine-tuned on 50 DaP executions</sub>  
  ⚠️ <sub>No limitations section; results are described as 'preliminary evidence'. Small trial counts (10 per test case, five test cases). 'Before evaluation, DaP and RAX generate and refine their task programs on the robot.' 'The robot idles whenever the agent reasons' (these pauses were cut before VLA training); no latency or cost numbers reported. The pi0.5 baseline is fine-tuned on all SharpaDex tasks, but 'the test objects, the scene, and the salt task lie outside these demonstrations'. The dataset was recorded on another robot of the same model and hand.</sub>  

<a id="kinex"></a>
- **[Kinex: One Self-Improving Agent for Every Robot](https://arxiv.org/abs/2612.12448)**
  Georgia Institute of Technology, Harvard University · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.12448)]  
  Infrastructure-first harness that exposes raw ROS 2 device operations to a coding agent. On RoboDojo (42 tasks x 2 layouts, RGB only) with GPT-6.2 Astra at xhigh, Kinex (Basic) reaches 77.38% success at USD 1.11 per episode and Code-as-Skill 79.76%, vs OpenRUA 75.00% and uni-robot-agent 73.81% on the same layouts. On RoboCasa, an Opus 5.5-evolved library 'doubles zero-shot success from 41% to 82%' for GPT-6.2 Astra; simulation-distilled Code-as-Policy programs solve 3/3 real layouts on both tasks 'over 3x faster' with zero LLM calls.  
  <sub>**Model:** GPT-6.2 Astra, Claude Opus 5.5, GPT-6.2 Sol, Kimi K3.1 Pro, DeepSeek V4.1 Flash · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A coding agent writes Python asyncio programs in a persistent runtime over typed ROS 2 devices (arms, grippers, cameras, segmentation models, VLA/WAM services) with a shared world clock, guided by progressively disclosed Markdown skills. Code-as-Skill: parallel practice agents plus a distillation agent evolve a task-agnostic tool/skill library the agent calls at run time; Code-as-Policy: distills a standalone task program that runs with zero LLM calls · **Eval:** sim+real · **Judged by:** official benchmark evaluators (RoboDojo, RoboCasa) run out of band, no verifier feedback to the agent; real robot: success over 3 layouts per task (judge not stated) · **Trials:** RoboDojo: 42 tasks x 2 layouts (seed 0) = 84 episodes per configuration; RoboCasa: 50 target tasks, seeds 20-21, 100 episodes per library version; real I2RT YAM: 2 tasks x 3 initial layouts · **Speed/cost:** real robot bowl stacking 217.0 s wall (OpenRUA 319.1 s), Code-as-Policy 69.3 s; bottle standing 396.0 s (OpenRUA 574.5 s), Code-as-Policy 122.6 s; RoboDojo xhigh: USD 1.11 per episode (Basic), 1.55 (Code-as-Skill) vs OpenRUA 2.72 and uni-robot-agent 5.31</sub>  
  ⚠️ <sub>Authors: no 'native real-to-sim scene and dynamics reconstruction, end-to-end policy training, formal safety verification, and fleet monitoring'; performance 'bounded by zero-shot spatial reasoning and code reliability'. RoboDojo uses 2 layouts of seed 0 per task (not the official 50-episode protocol), stepped execution (the simulator advances only when commanded), and VLA/WAM baselines copied from the leaderboard; the RoboDojo Code-as-Skill workspace was evolved 'across RoboDojo tasks' with no stated split from the evaluation layouts. Real-robot results are 3 layouts per task.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="cario"></a>
- **[CARIO: Coding Agents for Long-Horizon Mobile Manipulation](https://arxiv.org/abs/2612.10357)**
  D-Star Robotics; HKUST (Guangzhou) · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10357)] [[Project](https://www.dstarai.com/cario/)]  
  A general coding agent (Codex + GPT-6-Astra, high reasoning) with strong robot tools as the closed-loop policy for long-horizon mobile manipulation. 'Without demonstrations or robot-specific model training, CARIO reaches mean task progress of 0.681 on 50 BEHAVIOR episodes, compared with 0.520 for a baseline coding agent that uses the same model and hand-written task procedures' (RoboHarness with Astra), completing 25 of 50 vs 20; the best published learned policy reaches 0.348 (G0.5). A fixed write-execute-debug workflow with the same tools lowers progress from 0.878 to 0.702 on ten instances; on a real wheeled dual-arm robot it 'completes a multi-stage collection-and-delivery task in each of three runs'.  
  <sub>**Model:** GPT-6-Astra (high reasoning, in Codex) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** 'Codex with a frozen GPT-6-Astra model' acts as the high-level closed-loop policy in one persistent session, issuing structured robot(method, args) calls or Python programs via python_vm against tools for observation, geometry queries (inspect_pixel, inspect_points), body/feasibility checks (preview_posture, review_approaches), bounded base velocity segments, end-effector pose requests and gripper commands; a bounded dual-arm/trunk QP tracks hand poses. No planner, staged workflow or skill library; hidden simulator poses and evaluator predicates are not exposed · **Eval:** sim+real · **Judged by:** BEHAVIOR's official evaluator (goal satisfaction computed 'regardless of the agent's final message'); restaurant: offline checks; real robot: completion reported by authors · **Trials:** BEHAVIOR-1K (R1Pro): 10 tasks x 5 instances (301, 304, 306, 308, 310) = 50 episodes, one run each; ablations: 10 shared instances (301 and 304 of five tasks); real wheeled dual-arm robot: 3 runs of one fruit-collection-and-delivery task; restaurant: qualitative case study · **Speed/cost:** real robot: 'about an hour per run' (one run 59 minutes); ablation subset: 483 model calls and 11.4 simulated minutes per episode; ablation subset: 2.31M uncached input plus output tokens per episode, plus 50.3M cached input (no dollar figure)</sub>  
  ⚠️ <sub>Authors: 'The remaining failures are mostly physical: the agent notices failed grasps quickly but recovers them in only 63% of retry sequences, and small articulated parts such as hinged lids remain difficult'; at least 256 empty grasps in 37 of 50 episodes. Canning meat stays at 0.022 and Easter eggs at 0.200. Learned-policy rows (RLC, Comet, pi0.5, G0.5) and the published RoboHarness row are transcribed from RoboHarness Table 3 with ten instances per task and their own settings, not rerun; only RoboHarness (Astra) is a same-model rerun. One run per instance; not an official BEHAVIOR Challenge submission. Slower than RoboHarness early in episodes (completes 14% vs 30% within half the step limit). Real robot: one task, three runs, about an hour each. No code release linked.</sub>  

<a id="toast-touch-as-state"></a>
- **[ToaSt: Touch as a State for Agentic Robot Manipulation](https://arxiv.org/abs/2612.10533)**
  KAIST; Physics Sim Lab · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10533)]  
  Gives frontier-model robot agents touch as a compact numeric state instead of raw tactile images. CaP agent (PyRUA-Lean): 'ToaSt improves the success rate of CaP agents over raw tactile images from 73.6% to 85.3% with GPT-6 Astra and from 78.9% to 96.7% with Claude Fable 5.2, while reducing the cost per episode by 15% and 31%'. Direct-action agent (TacTalent, GPT-6 Astra): pooled success 74.7% vision only, 86.4% raw tactile, 87.8% ToaSt (UniVTAC 95.0%, OpenViTac 83.2%) at 18% lower cost. On two live-simulation reactive tasks the CaP agent with ToaSt raises success 'from 60% to 95% and from 0% to 85%'.  
  <sub>**Model:** GPT-6 Astra (extra-high reasoning), Claude Fable 5.2 (low reasoning, CaP agent only, subset) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A trained tactile interpreter (frozen UniVTAC ResNet-18 encoder + six MLP heads) turns simulated GelSight Mini images into a compact physical state (contact, indentation, centroid, shear, slip, in-hand rotation, stiffness, roughness). In the direct-action agent (TacTalent on RoboICL) the VLM reads it as text and outputs chunks of Cartesian end-effector actions with gripper commands; in the CaP agent (PyRUA-Lean, VLA primitives excluded) the VLM writes code cells that call robo.touch() and tactile-reactive move_to / move_delta / set_gripper with an 'until' condition checked every control step · **Eval:** sim · **Judged by:** benchmark simulator success checks (UniVTAC, OpenViTac; custom reactive tasks with tilt/displacement/force failure thresholds) · **Trials:** 16 tasks (7 UniVTAC, 9 OpenViTac): 140 + 220 episodes per setting with GPT-6 Astra; Fable 5.2 on a subset of 98 + 148 episodes; reactive tasks: 2 tasks x 20 seeds per setting; ablations and unseen objects: 20 episodes per task · **Speed/cost:** VLM time per episode, CaP pooled: Astra 189 s with ToaSt vs 260 s raw tactile; Fable 5.2 310 s vs 465 s; direct-action (TacTalent, Astra) 309 s vs 358 s; per episode, CaP pooled: Astra $0.567 vs $0.666 raw tactile (-15%); Fable 5.2 $1.290 vs $1.884 (-31%); direct-action TacTalent (Astra) $2.043 vs $2.489 (-18%)</sub>  
  ⚠️ <sub>Simulation only (simulated GelSight Mini via TacEx); no real-robot experiments and no stated limitations section. The main evaluation pauses the simulation during every VLM query ('our main evaluation does not penalize this latency'); only the two reactive tasks run live. Interpreter labels come from simulator state; the rotation head is conditioned on a one-hot object identity over 12 objects. Fable 5.2 runs at low reasoning on a subset of episodes. TacTalent baseline rows partly reuse published episodes with estimated costs. Direct-action gain over raw tactile is small (+1.4 points). 8 of 61 ToaSt failures come from wrong interpreter readings. One task solvable by vision and two weight tasks were excluded. No code or project link in the paper.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="bennufork"></a>
- **[BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies](https://arxiv.org/abs/2612.07080)**
  Roboscience · *Report* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.07080)] [[Project](https://embodion.github.io/BennuFork)] [[Code](https://github.com/Embodion/BennuFork)] ![stars](https://img.shields.io/github/stars/Embodion/BennuFork?style=flat-square&label=%E2%98%85)  
  Spends the compute at development time instead of inference: forked coding-agent sessions write frozen robot controllers that call no model at run time. In a self-test on the public seed-2 layouts under the official protocol across all 54 RoboDojo task variants, BennuFork reaches a score of 86.4 and a success rate of 81.0%, above the best official entry the authors list (74.2 / 68.9% for Q0-Preview). Three rebuilt tasks also run on a physical dual-arm robot via Real2Sim2Real.  
  <sub>**Model:** coding agents (not named in the paper) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Coding agents write one controller program per RoboDojo activity at development time; a long-running trunk session per task is forked into 'sprouts' with distinct briefs, and a sprout is grafted back only if it clears a paired, interleaved, pre-registered gate. The frozen code reads only the official observation (plus a jointly trained RGB-only multi-view depth model) and makes no LLM or VLM calls at inference · **Eval:** sim+real · **Judged by:** RoboDojo's official summary script on the authors' self-test (not an official evaluation); real robot qualitative · **Trials:** seed-2 self-test: 2,100 episodes over all 54 task variants, one per layout; development: twelve rounds, about 17,000 simulator batches, 147 sprouts (31 grafted) · **Speed/cost:** no LLM or VLM call in any episode; local perception 170–190 ms for depth on three views; development: about 17,000 simulator batches over 18 days on up to 32 GPUs</sub>  
  ⚠️ <sub>Self-test on one of three official seeds, not an official evaluation; 'a few late adoptions used its layouts', and per-task numbers carry noise. One program per activity: generalizes across layouts, 'not to unseen activities'. Development used simulator state offline (reference controllers, truth logs, public demonstrations for a few tasks). Block sweeping stays weakest (20% standard, 8% randomized). Real-robot results are qualitative. The comparison table was retrieved from the leaderboard on 2026-11-03, before later agent-track entries. On the official RoboDojo leaderboard (as opened 2026-12-08), RoboScience's BennuFork* agent-track row reads Avg. (w/o Open) 80.09 / 73.38%, starred for 'Instruction-routed task-specific skills, controllers, and action graphs'.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving), [Making It Fast & Cheap](#fast)</sub>

<a id="specmotion"></a>
- **[SpecMotion: Toward Open-Ended Robot Motion Control](https://arxiv.org/abs/2612.06860)**
  Northwestern Polytechnical University, Nanyang Technological University · *Paper* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06860)]  
  Gives the VLM a motion-specification interface instead of skills or free code. With VLM-generated specifications on five open-ended task categories, goal success is 71.0% vs 28.0% for the strongest baseline interface (CoRAL), the paper's '43 percentage points'. With claude-haiku-5-5 zero-shot, it reaches 98.0% on five LIBERO tasks and 90.0% on five LIBERO-PRO tasks (FSM interface: 70.4% and 45.6%).  
  <sub>**Model:** Gemini Flash models, claude-haiku-5-5, deepseek-v4.1-flash · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** The VLM writes parameterized motion specifications (six-dimensional: controlled entities, kinematic and force attributes, temporal rules) consumed by a unified receding-horizon solver at 50 Hz; per-specification residuals drive rule-based compensation and, when that stalls, VLM reconstruction of the specifications · **Eval:** sim+real · **Judged by:** simulator checks (MuJoCo, LIBERO / LIBERO-PRO); real Franka FR3 runs recorded · **Trials:** 100 scene configurations per open-ended task category; 50 trials per LIBERO / LIBERO-PRO task (5 tasks each); 3 real-robot tasks</sub>  
  ⚠️ <sub>Authors: 'constrained by VLM specification generation capability, environmental perception speed, and physical-attribute prediction accuracy, resulting in limited adaptability to fast dynamic scenes'. LIBERO / LIBERO-PRO use only five hand-picked tasks each; different VLMs are used for different experiments (468,000 VLM calls in total).</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="manipisa"></a>
- **[Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents](https://arxiv.org/abs/2612.05002)**
  Hunan University, NTU, USTC · *Paper* · 2026-12-03 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2612.05002)] [[Code](https://github.com/Harbara-Ai/ManipISA)] ![stars](https://img.shields.io/github/stars/Harbara-Ai/ManipISA?style=flat-square&label=%E2%98%85)  
  Moves motion solving and arrival checking into a runtime so cheap planners suffice. 'Without privileged inputs, out-of-the-box ManipISA with DeepSeek Flash/high achieves a Score of 39.18 and a success rate of 32.65% on RoboDojo, surpassing the published GPT-6 Astra direct-control baseline (28.97/22.48%) and DeepSeek Flash baseline (2.99/1.92%)' at a CPS of $0.4592; with GPT-6 Astra as planner it reaches 'a success rate of 57.14% and a Score of 61.31 across the full RoboDojo task suite'. Claude Fable 5.2 gains little (Direct 53.33% vs ManipISA 54.76%, CPS rising from $5.0978 to $11.0996). DeepSeek also gets 50.00% on RoboTwin 2.0 Clean and 9.68% on RoboCasa365 (native-tool baselines 4.00% and 0.00%).  
  <sub>**Model:** DeepSeek Flash (high), Qwen3.8-Flash-Next (xhigh), GPT-6 Astra (high), Claude Fable 5.2 (high) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** ISA-style planner–runtime contract: the LLM writes code in a persistent Python session and emits explicit geometric targets (move_to pose or ordered three-point move_points, gripper command, path mode), at most one state-changing primitive per cell; the runtime solves target-preserving IK, monitors joint tracking, verifies measured arrival (≤5 mm, ≤5°) and returns fresh images and state. SAM 3 + calibrated geometry for localization; RoboDojo agent uses RGB, calibration and robot state only · **Eval:** sim · **Judged by:** benchmark evaluators (RoboDojo, RoboTwin 2.0, RoboCasa365); no task-verifier feedback to the agent · **Trials:** RoboDojo DeepSeek: 42 tasks × 10 seeds (420 scheduled, 438 execution attempts after 18 reruns); Astra / Qwen / Fable ManipISA: 42 tasks × 3 seeds; ablations 3 seeds; RoboTwin 2.0 Clean with Astra: 50 tasks × 3 trials · **Speed/cost:** token API cost per success (incl. failed episodes) on RoboDojo: DeepSeek Flash $0.4592, Qwen3.8-Flash-Next $0.6509, Claude Fable 5.2 $11.0996 (Direct $5.0978), GPT-6 Astra $17.8981 vs ≈$110.83 estimated for GPT-6 Astra GAP Direct on a ten-task subset; RoboTwin 2.0 $0.3431, RoboCasa365 $0.6042 (DeepSeek); simulator/GPU/development costs excluded</sub>  
  ⚠️ <sub>Authors: 'geometric arrival does not certify a stable grasp or successful task completion'; 'precise, contact-rich manipulation remains challenging'; 'Our evaluation is limited to simulation'; 'The current evaluation also has limits in coverage and comparability.' Most baselines are published numbers under their own protocols (ManipISA averages are weighted; Astra Direct CPS comes from a ten-task subset); frontier-planner runs use only 3 seeds. ManipISA roughly doubles CPS for Claude Fable 5.2 relative to direct control.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="world-as-interface"></a>
- **[World as Interface: Unlocking Frontier Agents for Embodied Navigation through Interactive 3D Worlds](https://arxiv.org/abs/2612.05553)**
  Tsinghua University, BIMSA · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.05553)] [[Project](https://alexhf825.github.io/world-as-interface/)]  
  Navigation, not manipulation: a frontier coding agent inspects a persistent reconstructed 3D world and points at destinations, while an analytic planner moves the robot. With GPT-6.1-Sol (low reasoning) it reaches 89.70 SR / 49.27 SPL on HM3Dv2 ObjectNav (SuperNav with the same model and budget: 74.80 / 40.92), 88.50 SR and 78.88 nDTW on RxR-CE (vs 90.43 SR and 78.47 nDTW for training-based NavGPT-3), 80.07 s-SR on GOAT-Bench and 86.40% accuracy on HM-EQA. The interactive world 'improves both SR and SPL for all three agents' (GPT-6.1-Sol, GPT-6.1-Terra, Kimi 3.1 Pro) but for Qwen3.8-27B 'reduces SR from 53.00 to 49.00'.  
  <sub>**Model:** GPT-6.1-Sol (low reasoning, Codex), GPT-6.1-Terra (Codex), Kimi 3.1 Pro (Kimi Code), Qwen3.8-27B · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Training-free navigation: a pretrained coding agent drives a programmable SDK over a continuously reconstructed 3D world (nvblox TSDF mesh from posed panoramic RGB-D at 5 Hz), panning/orbiting/zooming virtual viewpoints and pointing at pixels in rendered views; selected world coordinates go to scene.robot.navigate(), and an analytic backend (PCT traversability, A*, GPMP, Nav2 Regulated Pure Pursuit at 20 Hz) executes motion while the agent waits for a fresh observation · **Eval:** sim · **Judged by:** standard benchmark metrics in Habitat (SR/SPL/NE/nDTW, GOAT subtask/episode success, HM-EQA exact answer accuracy) under a 500-second wall-clock limit per task that counts model latency · **Trials:** HM3Dv2 ObjectNav 1,000 val episodes; RxR-CE 3,669 English val-unseen instructions; GOAT-Bench 360 episodes / 2,669 subtasks; HM-EQA 500 questions; model ablations 1,000 episodes (GPT) or 100 (Kimi, Qwen) · **Speed/cost:** mean model wait 2.91–6.40 s per call; mean runtime per episode 103.89 s (HM3Dv2) to 332.49 s (GOAT-Bench), on 30 sampled successful cases per benchmark; API-equivalent cost per episode $0.114 (RxR-CE) to $0.498 (GOAT-Bench); HM3Dv2 $0.200 vs $1.018 for SuperNav with the same model</sub>  
  ⚠️ <sub>No limitations section. Simulation only (Habitat, continuous velocity control); the reconstruction fuses posed RGB-D, and pose source is the simulator. Authors note training-based vs training-free categories 'do not imply matched model capabilities, inference budgets, or computational costs', the SuperNav comparison has 'backend differences', and several baseline numbers are copied from other papers (GOAT-Bench thresholds 0.25 m vs 1.0 m 'are not directly comparable'). Still behind NavGPT-3 on RxR-CE SR/SPL (SPL 65.22 vs 74.31). Benefits depend on the agent's interaction capability (Qwen3.8-27B gets worse).</sub>  

<a id="anchor"></a>
- **[ANCHOR: An Executive Runtime Harness for Zero-Shot Vision-Language Navigation and Mobile Manipulation](https://arxiv.org/abs/2612.02981)**
  Purdue University, Cisco · *Paper* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.02981)]  
  A verify-before-commit runtime harness for a stateless VLM planner. With Qwen3.8-27B held fixed it 'raises SR from 48.0% to 63.0%' on R2R-CE over the tool-calling AgenticNav, and removing any single gate or memory module 'reduces SR to between 28.0% and 39.0%'. With Claude Opus 5.5 on five R1Pro-adapted OmniGibson tasks it raises mean q-score 'from 26.6% to 67.3%' over RLC, the demonstration-trained 2025 BEHAVIOR Challenge winner (pi0.5-based), evaluated on identical instances.  
  <sub>**Model:** Qwen3.8-27B (R2R-CE), Claude Opus 5.5 (OmniGibson), Gemma 4-26B-A4B (backbone sensitivity) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A stateless VLM planner emits one typed semantic primitive per step (MOLMO_POINT, MAP, MOVE_NEAR, PICK, PLACE, AI_SEARCH, sandboxed CODE, ...); the harness verifies or vetoes the grounding, then geometric adapters drive Nav2, a camera-constrained whole-body IK (cuRobo), SAM 3 and GraspGen-X; task checklist and spatial/object memory are updated programmatically from outcomes · **Eval:** sim · **Judged by:** R2R-CE standard metrics in Habitat-sim (success = stop within 3.0 m); official BEHAVIOR partial-completion q-score (fraction of BDDL goal predicates satisfied) in OmniGibson · **Trials:** R2R-CE: 100-episode val-unseen split; OmniGibson: 5 author-adapted tasks x 5 randomized initial configurations</sub>  
  ⚠️ <sub>Authors: assumes a pre-built metric occupancy map with one-time room annotations and abstracts stair climbing in simulation; 'multi-second VLM inference latencies preclude high-rate reactive control'; VLM gates are 'empirical semantic filters rather than formal control-theoretic safety certificates', with possible correlated blind spots when planner and verifier share a model family; manipulation gating is mainly geometric and cannot yet open closed cabinets or drawers. Swapping to Gemma 4-26B-A4B drops SR from 63.0% to 24.0%. Sim only; the five OmniGibson tasks were modified by the authors for R1Pro reach, and nav and manipulation use different planner models.</sub>  

<a id="stagecraft"></a>
- **[Rehearse Before You Act: Closed-Loop Scene Reconstruction for Robotic Manipulation](https://arxiv.org/abs/2612.04330)**
  Colab, Beihang University · *Paper* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.04330)]  
  Rehearse-then-transfer harness: the agent builds and rehearses in its own physics sandbox before acting. On a 46-entry RoboDojo mini set it 'solves 21 of 46 instances spanning 34 task families (45.65% micro success rate, 54.02/100 mean terminal score)' and 'more than doubles the four-capability macro success rate of its base model GPT-6 Astra (from 20.36% to 44.79%)'. On paired shared successes it cuts arm-movement commands 'by 55.7%' versus Agent-as-Policy (13.2 vs. 29.8 per episode).  
  <sub>**Model:** GPT-6 Astra (high reasoning effort) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Agent writes sandboxed Python to reconstruct a task-relevant articulated OpenUSD scene from RGB plus Depth Anything 3 depth, rehearses 14-DoF bimanual joint-target segments (cuRobo / IK) in a resettable PhysX sandbox, and self-reviews; only a reviewed, velocity-checked, single-use trajectory token bound to the current observation reaches the source environment · **Eval:** sim · **Judged by:** native RoboDojo evaluator (success and 0-100 terminal score); the per-segment pre-execution review is an agent self-review · **Trials:** 46 RoboDojo entries (34 non-Open task families), one episode each at layout 0, seed 0 · **Speed/cost:** median 88.8 min per successful episode, 133.2 min per failed episode (wall time incl. tool calls, simulation and waiting)</sub>  
  ⚠️ <sub>Authors: one layout and seed per entry, so the leaderboard comparison is 'descriptive' rather than 'a strict matched-episode ranking'; the GPT-6 Astra baseline is a published leaderboard figure, not a rerun under the same protocol. Review verdicts are 'an agent self-review, not an independent collision oracle or hardware safety certificate'. Cross-episode skill reuse was not tested. The 'real-environment' comparisons count commands in the RoboDojo source simulator; no physical robot was run. Very slow (hours per episode). No dedicated limitations section.</sub>  

<a id="touchmem"></a>
- **[TouchMem: Improving Embodied Coding Agents with Tactile Memory](https://arxiv.org/abs/2612.01109)**
  Fudan University, NeoteAI · *Paper* · 2026-12-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.01109)] [[Project](https://flyingc2004.github.io/TouchMem/)]  
  Adds tactile representation, memory compression and retrieval to a code-writing VLM agent on CaP-X. On the eight-task TouchMem-Bench it 'reaches 86.3% and 77.5% average success in representation and memory evaluations', and outperforms baselines on two real Franka tasks (weight sorting, bulb tightening).  
  <sub>**Model:** GPT-6 Astra (xhigh), Claude Code (skill extraction) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** CaP-X coding agent writes manipulation code that reads tactile features; compressed contact records and reusable skills are retrieved and checked against online sensor feedback · **Eval:** sim+real · **Judged by:** ground-truth task evaluators hidden from the agent (sim); real judge not stated · **Trials:** 8 sim tasks × 30 seeds; 2 real tasks × 20 trials</sub>  
  ⚠️ <sub>Authors: tactile feedback is queried only at discrete primitive boundaries, not in continuous servo loops; the Stage 1 and Stage 2 evaluations are not a matched update-on vs update-off ablation. Benchmark built by the authors.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="scar"></a>
- **[SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation](https://arxiv.org/abs/2612.01225)**
  — · *Paper* · 2026-12-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.01225)]  
  Stage contracts plus feedback-driven refinement of executable code policies. On RoboDojo-Sim, failure restart raises macro success 'from 34.37% to 36.12%', 'setting the highest Precision success rate (35.83%)' in the authors' leaderboard comparison; on a real dual-arm task the refined policy gets '8/10 unassisted successes', up from 0/10.  
  <sub>**Model:** GPT-6 Astra (real robot) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Code policies bound to typed skill interfaces and state predicates; stage transitions need typed receipts and fresh-state checks; an episode ledger lets the agent cancel blocked tails and replan from the current scene · **Eval:** sim+real · **Judged by:** native RoboDojo task checker (sim); real judge not stated · **Trials:** RoboDojo-Sim: 6,300 initial episodes (54 configurations, seeds 0–2); real: 10 unassisted trials per version on a Cobot Magic dual-arm robot</sub>  
  ⚠️ <sub>Authors: weaker Generalization (21.67% vs 30.50% for GPT-6-Astra), randomized layouts only 11.11%, fasten_screws 2.00%. The simulation planner model is not named. Physical refinement used human input during pre-evaluation, with receipts, ledger and recovery disabled.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="hexashell"></a>
- **[HexaShell: RoboDojo agent-track entry](https://hexafuture.ai)**
  HexaFuture · *Project* · 2026-11-30 · `💬 post only`  
  [[Project](https://hexafuture.ai)] [[Code](https://github.com/HexaFuture/HexaShell)] [[Data](https://robodojo-benchmark.com/LeaderBoard)] ![stars](https://img.shields.io/github/stars/HexaFuture/HexaShell?style=flat-square&label=%E2%98%85)  
  Added to the RoboDojo sim leaderboard's agent track on 2026-11-30 at 'Avg. (w/o Open): 89.80 / 87.52%' (score / success rate), above Mibot-RUA*'s 83.94 / 79.33%. The README's own RoboDojo test under agent-track rules reports 86.2% success, score 89.0 with GPT-6.2-Astra and 74.0% / 79.0 with GPT-6-Astra, without skills.  
  <sub>**Model:** GPT-6.2 Astra, GPT-6 Astra, Claude Opus 5.5 (real robots) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Task-agnostic harness: a vision-language model writes one Python cell per turn that calls the robot API, then reads the printed results and pictures; only a thin adapter and a robot-description prompt change across robots; no trained policy or demonstration data · **Eval:** sim+real · **Judged by:** RoboDojo simulator checker (official leaderboard); the README's other results are the developers' own runs · **Trials:** official RoboDojo sim agent track (42 tasks); README's own RoboDojo test: 34 tasks, seeds 0–2, layouts 10–19, 1,020 episodes</sub>  
  ⚠️ <sub>Starred by RoboDojo: 'Hyperparameters iteratively tuned via multi-round RoboDojo evaluation replays' (over 40 thresholds, several targeting specific evaluation tasks) and 'Evaluation-tuned numerical thresholds embedded in general system prompts'. The leaderboard does not name the model behind the official number. README: 'None of the simulated results is a full official evaluation', except RoboColiseum's; its RoboDojo test uses public layouts and 30 episodes per task. The earlier HexaShell-Preview scored 46.9% / 53.2 officially. A retest found its earlier learned skill 'mostly memorized one task' (see Critiques).</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="pixel-code-policy"></a>
- **[Pixel Code Policy: Discovering Simple Visuomotor Programs from Demonstrations](https://arxiv.org/abs/2611.40331)**
  Columbia University, University of Illinois Urbana-Champaign · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40331)] [[Project](https://jianghanxiao.github.io/pixel-code-policy/)]  
  A coding agent turns about 50 demonstrations into a short pure-code visuomotor policy that runs on a CPU with no neural network at inference. On real robots it 'achieves an average success rate of 84.7% across the 15 quantitatively evaluated tasks, compared with 41.7% for π0.5'; on RoboTwin 2.0 Clean-to-Clean it averages 78.24% over 50 tasks vs 70.66% for the co-trained π0.5, and 'outperform[s] the co-trained π0.5 on 28 of the 50 tasks and tie[s] on four'.  
  <sub>**Model:** GPT-6.1 Sol (Ultra mode), GPT-6.2 Sol · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Offline, a coding agent gets 50 expert demonstrations and one task-agnostic prompt. It writes a pure-code visuomotor program in three parts: perceive (classical vision on RGB, e.g. color segmentation, template matching, optical flow), move (dense motions fit by ridge regression, kernel blending or rigid retargeting), and plan (stages plus memory). It refines the program by cross-demonstration validation with no robot or simulator, writes three candidates per task, and picks one on validation trials. The deployed program makes no agent calls and no neural-network calls: each call outputs a 16-step end-effector action chunk at 15 Hz · **Eval:** sim+real · **Judged by:** RoboTwin 2.0 benchmark success checker on the official 100 test seeds; real-robot grader not stated · **Trials:** real: 15 tasks × 20 trials (same 20 initial placements for π0.5) on ALOHA, YAM and xArm (16th task, Coffee Preparation, shown but not scored); RoboTwin 2.0: 50 tasks × 100 test seeds, Clean-to-Clean · **Speed/cost:** less than 19 ms per policy call on a CPU (AMD Ryzen 9 7950X), excluding low-level control and motion planning; generating the selected program averages 3.8 hours and 112 million tokens per task (13 ALOHA tasks), vs 7.4 hours of π0.5 fine-tuning on one GPU</sub>  
  ⚠️ <sub>No limitations section. Needs dozens of demonstrations: Small-pin Insertion reaches '0%, 50%, and 95%' with 1, 10 and 50 demos. Three candidate programs are written per task and the best is picked on validation trials. RoboTwin baselines come from 'the official leaderboard results'. Knot Tying, Toast Preparation and full Coffee Preparation use GPT-6.2 Sol instead of GPT-6.1 Sol. The failure-feedback gains (Knot Tying 0% to 55%, Pour Milk 65% to 80%) use extra human-provided feedback. The real-robot grader is not stated. Each program is task-specific. The frontier model writes code offline and never acts in the control loop.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="string"></a>
- **[STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World](https://arxiv.org/abs/2611.39251)**
  — · *Paper* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39251)]  
  'On a bimanual dexterous robot, STRING reaches 50.0% average success over ten tasks, from knotting a rope to flying a paper plane with a hair dryer, against 2.5% for the best general-purpose agent given the same demonstration and STRING World. On the four hardest tasks it reaches 43.8%, against 27.5% for the best fine-tuned policy.' The no-harness baselines GPT-6 Astra [Max], Opus 5.5 [High] and Fable 5.1 [High] score '2.5%, 2.0% and 1.0% on average'.  
  <sub>**Model:** Codex agent thread (model not named), GPT-6 Astra (no-harness baseline), Claude Opus 5.5 (no-harness baseline), Claude Fable 5.1 (no-harness baseline) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A Codex coding-agent thread (main agent plus reviewer, diagnostician and verifier sub-agents) watches one human demo, rehearses it in STRING World, a from-scratch multiphysics simulator that returns contact reactions, air impulses and solver state, and stores 'physical schemas' (roles, relations, phases, force bands as predicates over observables) as JSON records. On the bimanual robot (two YAM arms, Sharpa hands), the same harness runs subgoal by subgoal: real-time 3D reconstruction from three RGB-D cameras, re-solving the rehearsed reference trajectory on the measured scene, then a camera-checkable subgoal test with undo-and-retry. No policy network or teleoperation data. · **Eval:** sim+real · **Judged by:** real robot: 'A trial succeeds only if it reaches every subgoal'; scorer not stated (the harness itself checks subgoals by reconstruction for retries); simulated ablation is qualitative · **Trials:** 10 real tasks × 20 trials per method (STRING and three no-harness agent baselines); learned-policy comparison on the 4 hardest tasks · **Speed/cost:** real execution 52 s to 15.8 min per trial, 7.5 min on average; STRING World runs from about 19 s of wall-clock time per simulated second (harp) to about 13 min (paper plane)</sub>  
  ⚠️ <sub>Authors: 'No scene of STRING World runs in real time, and a robot rollout takes up to 16 minutes'; 'Schema transfer across tasks is shown on one pair of tasks, and how far a schema carries to new objects is not yet measured'; 'Sim-to-real still loses accuracy: the hardest tasks succeed in 25–30% of trials, with schemas checked only by camera.' The model behind the Codex thread is not named, so the harness-vs-bare-model comparison may not use the same model. Learned baselines (FACT, T-Rex and one more) are fine-tuned on 10 teleoperated + 90 human demos per task. Affiliations are not given in the paper. No cost reported.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="embodiedbrain"></a>
- **[EmbodiedBrain: 3D Visual Harness for Embodied Agents](https://arxiv.org/abs/2611.39655)**
  Zhejiang University, Shanghai Innovation Institute, Ant Group, Zhejiang University of Technology · *Paper* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39655)] [[Project](https://aim-uofa.github.io/EmbodiedBrain/)]  
  3D visual harness (memory bank, bird's-eye-view pointing) for frozen VLMs. On the SpatialWorld interaction subsets, swapping Qwen3.8-27B from the native harness to EmbodiedBrain 'raises SR from 9.3% to 86.1% on AI2-THOR and from 2.4% to 64.6% on ProcTHOR'; all eight backbones gain on ProcTHOR, 'with gains ranging from 5.5 to 62.2 percentage points'. With GPT-6-Astra it reaches 81.0 SR on the R2R-CE 100-episode subset.  
  <sub>**Model:** GPT-6-Astra (VLN, real G1), Qwen3.8-27B (ObjectNav, GOAT-Bench, EmbodiedEval, SpatialWorld), Qwen3.8-Flash-Next (HM-EQA, MT-HM3D, EXPRESS-Bench) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Frozen VLM emits JSON actions: memory edits (task progress, spatial annotations, saved images) plus a destination pointed on a bird's-eye or overhead view, which a navigation controller turns into a collision-checked path; object interactions map to simulator skills (pickup, place, open, close) or listed options · **Eval:** sim+real · **Judged by:** benchmark metrics/simulator predicates; EXPRESS-Bench scored by a Qwen3.8-Flash-Next judge; real run described qualitatively · **Trials:** R2R-CE 100-episode subset; RxR-CE 100 sampled episodes; MP3D 2,195 and HM3D-v2 1,000 ObjectNav tasks; EmbodiedEval 328 tasks; real: one long-horizon task on Unitree G1</sub>  
  ⚠️ <sub>Mainly navigation and embodied QA; interaction is high-level simulator skills, and the real Unitree G1 run is navigation only. Authors' only stated limitation: 'The policy parameters remain frozen throughout the whole agent loop.' VLN results use 100-episode subsets rather than full splits; real-world evidence is a single demonstrated task with no trial count. No low-level manipulation. Code 'will be released'.</sub>  

<a id="cats"></a>
- **[Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision](https://arxiv.org/abs/2611.38632)**
  The University of Hong Kong, ViTai Robotics · *Paper* · 2026-11-28 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.38632)] [[Project](https://iairplane.github.io/tactile_agent_page/)]  
  A GPT-5.6-sol agent turns a single human RGB-D demonstration into a locally executed program with stage-specific tactile supervisors. 'CaTS succeeds in 40/60 real-robot trials, versus 13/60 for Agent0 + D and 11/60 for Agent0', and across twenty simulated tasks 'it achieves 61.8%, compared with 43.1% for Agent0 + D and 30.6% for Agent0'. Compiling supervision locally gives an '87.8%–91.6% reduction at 200 decisions' in cumulative latency vs querying the backbone per tactile observation.  
  <sub>**Model:** GPT-5.6-sol · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** At planning time the agent reads one human RGB-D demonstration (processed by SAM3, F2G-Pose, SAM 2.1, RTMPose and GraspGen-X), adapts it into a robot stage plan, and for each stage writes a supervisor over a fixed schema of physics-grounded tactile patterns (normal/shear/torque, contact area/axis, marker flow) with bounded responses and transition conditions. Everything is compiled into a local program, checked by a schema validator. At run time an analytical tactile encoder feeds the program, which selects responses and stage transitions with no foundation-model calls · **Eval:** sim+real · **Judged by:** task success criteria shared across methods; simulation evaluated by the UniVTAC / NeoSim benchmark harness (privileged state used only by the evaluator); real-robot scorer not stated (an operator resets between trials) · **Trials:** real: 6 tasks x 10 trials per method (Franka Research 3 with GF220 visuotactile fingertips); sim: 20 tasks (8 UniVTAC, 12 NeoSim) x 90 trials per method; one frozen program per task · **Speed/cost:** program generation 252-298 s per task; local tactile decision about 0.015-0.019 ms vs 12.2-16.05 s per decision when the backbone is queried online; break-even after 17-25 decisions</sub>  
  ⚠️ <sub>The paper has no limitations section. Each task needs one human demonstration and an operator reset between trials. Simulation demos are teleoperated in the same benchmark scene used for evaluation. The Agent0 baselines are the authors' adaptations of CaP-X with the same backbone, and the published VLA baselines 'serve as reference points, not same-protocol controls'. Programs that fail the schema validator are regenerated before the robot trial. The authors supply the tactile-pattern definitions and the bounded-response schema. Real-robot success scorer not stated.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="predictive-code-worlds"></a>
- **[Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents](https://arxiv.org/abs/2611.36808)**
  The Chinese University of Hong Kong, Shenzhen et al. · *Paper* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.36808)]  
  'With a small open-weight model, Qwen3.8-Flash, and self-improvement, PCW reaches 89.4% success on 80 LIBERO-Pro tasks', whereas 'ASPIRE reaches 63.8% with the same model and 65.7% with Claude Opus 4.6'. Without self-improvement, 'writing on a code world instead of on raw perception takes the same model from 49.4% to 78.2%'; under disturbances, certified world predictions 'nearly triple success, from 11% to 29%'.  
  <sub>**Model:** Qwen3.8-Flash · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Built on ASPIRE's released code and perception/motion APIs, run in the Claude Code agent framework: the agent first writes a per-task 'code world' (measured facts, an effect model, a goal map), writes its skill on it, then adds subgoal-level world predictions that may roll the program back only if certified on faults injected during development; frozen programs query no language model at run time · **Eval:** sim · **Judged by:** benchmark success criterion (ASPIRE's) on held-out seeds never shown to the agent · **Trials:** LIBERO-Pro: 80 tasks × 50 held-out seeds; Robosuite: 7 tasks × 100 seeds; BEHAVIOR-1K: 2 tasks × 25 seeds; self-improvement capped at five rounds · **Speed/cost:** developing a task 'costs about $3.9 on average at list prices, against about $92, $50 and $15 for ASPIRE with Claude Opus 4.6, Opus 5 and Opus 5.5'</sub>  
  ⚠️ <sub>No limitations section; simulation only. The ASPIRE Claude numbers are copied from the ASPIRE paper, not rerun. PCW (89.4%) stays below ASPIRE with Claude Opus 5 (94.5%) and Opus 5.5 (98.8%). Authors: world predictions come from the same agent and 'share its blind spots'. The disturbance study covers 6 tasks.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="leap-lean-as-policy"></a>
- **[LEAP: Lean as Policy for Verifiable Robot Control](https://arxiv.org/abs/2611.36564)**
  S-Lab, Nanyang Technological University · *Paper* · 2026-11-26 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.36564)] [[Project](https://lean-as-policy.github.io/)] [[Code](https://github.com/WeichenFan/LEAP)] ![stars](https://img.shields.io/github/stars/WeichenFan/LEAP?style=flat-square&label=%E2%98%85)  
  'LEAP raises the same model from 48.0% of the LIBERO-PRO instances to 95.0%, reaches 73.8% SR on RoboDojo and 90.1% on RoboCasa365, and on three real tasks completes 13 of 15 rollouts and judges all 30 recorded trajectories correctly' (Claude Opus 5.5 throughout on LIBERO-PRO; GPT-6 Astra acting directly completes 5 of 15 real rollouts).  
  <sub>**Model:** Claude Opus 5.5, GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** LEAP-Harness: the agent queries perception as interval beliefs, writes the task's feasible set as a Lean 4 action family over a shared physical-law library, and calls a model-free solver plus an interval-arithmetic / optional Lean-kernel verifier; only admitted plans run as joint commands and the agent never emits a joint target; with no admitted plan it observes more or revises · **Eval:** sim+real · **Judged by:** benchmark scorers (RoboDojo official client, RoboCasa365, LIBERO-PRO); real robot grader not stated · **Trials:** RoboDojo sim: one seed, 10 episodes per task (420); RoboCasa365: 50 rollouts per task; LIBERO-PRO: 200 swap instances; real AgileX PiPER: 3 tasks × 5 rollouts plus 30 recorded trajectories judged</sub>  
  ⚠️ <sub>Authors: 'the proofs cover the stated models and checked points, not the physical world' (not whether beliefs contain the true scene, the robot tracks commands, or contact follows the chosen laws); 'A task can only be stated with laws the library contains'. RoboDojo uses one seed with 10 episodes per task against leaderboard baselines that were not rerun; LIBERO-PRO covers only the four swap suites. No latency or cost reported; the model driving LEAP in the real-robot comparison is not stated.</sub>  

<a id="regharness"></a>
- **[RegHarness: Regulating What Code-as-Policy Agents Keep from Steps to Skills](https://arxiv.org/abs/2611.33739)**
  Xiamen University Malaysia; Beijing Zhongke Huiling Robot Technology; Institute of Automation, CAS · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33739)]  
  With 'a single low-cost model across all run-time roles, RegHarness achieves an 87.8% success rate (158/180) on paired LIBERO-PRO trials, compared with 39.4% for RATs, and a 72.0% success rate on MolmoSpaces trials'. A 2×2 ablation 'shows that its skill refinement alone increases RATs' successful trials from 71 to 135, whereas run-time governance alone achieves 105 and RATs' native stepwise reset-and-replay mode achieves only 46'. Real Kinova Gen3: 28 of 45 vs 21 for RATs, 'a difference not significant at this sample size'.  
  <sub>**Model:** DeepSeek-Flash (provider alias deepseek-flash), Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Two-level harness around the RATs Code-as-Policy agent team: within a trial, each proposed step is tested from a reset scene with committed steps replayed, and a fixed-rule controller commits it only if the verifier and a task-long LLM auditor approve (all run-time roles on deepseek-flash); between runs, Claude Opus 5.5 in Claude Code turns logged failures into default-off revisions of skills, primitives and rules that the authors choose to enable · **Eval:** sim+real · **Judged by:** benchmark task check (LIBERO-PRO / MolmoSpaces), also read by the controller during execution; real: operator on site · **Trials:** LIBERO-PRO: 180 paired trials (60 tasks × 3 initial states), 300 over 5 states; MolmoSpaces: 200; real Kinova Gen3: 3 tasks × 15 trials · **Speed/cost:** 'takes 66 minutes on average against 50' per LIBERO-PRO trial (vs RATs); 'an estimated CNY 2.16 (US$0.32)' per trial in run-time model calls</sub>  
  ⚠️ <sub>Authors: 'Reset-and-replay is currently limited to simulation'; both levels were debugged on initial state 0, so 'the observed gain from skill refinement may be an upper estimate'; refinement 'is gated by the authors and lacks the automatic acceptance test'; the coding agent 'reads success checks, full logs and, on MolmoSpaces during design, the benchmark's ground truth'; all systems read the task check during execution. Perception uses simulator camera extrinsics and noise-free depth. All MolmoSpaces trials are in-sample. LIBERO-PRO here is the 60 Object/Goal/Spatial tasks only.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="pyrua-dex"></a>
- **[PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents](https://arxiv.org/abs/2611.33144)**
  Peking University, National University of Singapore, NVIDIA, Tongji University, University of Chicago · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33144)] [[Project](https://vme0522.github.io/PyRUA-Dex/)] [[Code](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/dex)]  
  Coding agents learn a frozen programmatic policy for dexterous bimanual tasks in simulation through parallel exploration with state resets and shared memory, then stage-wise refinement on randomized layouts. 'PyRUA-Dex achieves SOTA on the Bench2Dex leaderboard at the time of entry, with a score of 72.9, and reaches 81.0% success on DexJoCo under full randomization, ahead of every trained policy on both benchmarks'; the frozen programs 'complete 61.5% of the Full-channel episodes, 2.4 times the online agent's 25.6%'. On two real bimanual platforms the programs succeed 'in 86 of 110 and 47 of 80 trials', and fingertip tactile feedback 'raises the real-world success rate from 53% to 78%'.  
  <sub>**Model:** GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Codex CLI sessions of GPT-6 Astra (highest reasoning effort) develop one plain-Python staged program per task in simulation: in exploration eight parallel agents control the robot interactively through a primitive library generated from each robot's description (hand shaping/grasp/hold checks, arm reach, SAM 3 perception from calibrated cameras, fingertip tactile and joint-lag contact), with simulator checkpoint/reset and a shared memory, and a distilling agent condenses results into a task library and one program; in refinement one agent repairs the bottleneck stage over randomized layouts, with versions accepted only if no worse on 32 unseen validation layouts. The frozen program maps camera images, joint positions and tactile maps to joint-position targets and calls no language model at test time · **Eval:** sim+real · **Judged by:** Bench2Dex leaderboard protocol (simulator success/stage counts) and DexJoCo success; real world: authors' per-task success criteria (stopped or abandoned trials count as failures) · **Trials:** Bench2Dex: 26 tasks x 4 channels x 50 episodes (200 test episodes per task), each program evaluated once; DexJoCo: 11 tasks x 3 seeds x 50 episodes per setting (rand-obj, rand-full); exploration ablation on 5 Bench2Dex tasks; real: platform A 110 trials (20 per manipulation task, 10 per piano piece), platform B 80 trials, plus 45 trials of five new piano pieces · **Speed/cost:** test-time programs run at the control rate with no model calls; development: median 21.6 agent hours exploration and 14.8 agent hours refinement per Bench2Dex task (9.1 and 2.5 on DexJoCo); development: median 427M tokens (exploration) and 214M tokens (refinement) per Bench2Dex task; 11.7B + 6.6B tokens overall on Bench2Dex; 'every further episode of a frozen program costs no tokens'; USD not reported</sub>  
  ⚠️ <sub>Authors: 'Coding agents write motion well and sustained contact poorly'; trained policies lead on the frying pan, hand-to-hand pour and jigsaw, and DexJoCo assembly is lowest '(34.0% under object randomization)'; 'a stage that never holds remains a problem of exploration'; 'each task is learned separately'. During development agents see the simulator's stage count and can checkpoint/reset simulator state (eight resets per layout); test-time programs receive 'no simulator state, object pose, stage count or success signal'. 'No budget limits time or tokens' in development (hundreds of millions of tokens per task). A trained policy leads on 11 of 26 Bench2Dex tasks. Real-world programs are developed in a calibrated per-platform simulation refined over rounds of robot feedback (with a safety guard on the robot); no real-world comparison against trained policies. One DexJoCo task was explored three times.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="acap"></a>
- **[ACAP: Asynchronous Coding Agents for Efficient Robot Control](https://arxiv.org/abs/2611.31205)**
  S-Lab, Nanyang Technological University; University of Oxford; ACE Robotics · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31205)] [[Project](https://projects.zxhezexin.com/acap)]  
  Splits a robot across asynchronous coding agents per control group, coordinated by a lead hyper-agent, on Galaxea R1 Pro and AgileX PiPER robots. 'Across 72 real-world rollouts covering 25 task/platform settings, ACAP reduces task-balanced time cost by 28.2% compared with a single-agent Direct Policy'; on repeated trials it lowers mean 30-min-capped cost on all six tasks (−29.4%), and on Collaborative tasks 'ACAP completes ten of ten runs, compared with eight for Direct and three for Fixed.'  
  <sub>**Model:** Astra (lead xhigh, members medium; paper does not give the full model name) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** One robot run as a team of persistent coding agents: each member owns a control group (arm+gripper, torso+chassis) and runs its own observe–reason–code–execute loop issuing end-effector/joint targets; a lead 'hyper-agent' assigns work, sets event-based waits, and can take over groups for coupled actions under exclusive control ownership · **Eval:** real · **Judged by:** human annotators with task-specific rubrics (physical progress, completion); operators monitor safety · **Trials:** task-coverage: 72 rollouts over 25 task/platform settings; repeated-trial: 90 rollouts (6 tasks x 5 trials x 3 policies) · **Speed/cost:** task-balanced mean 13.67 min (ACAP) vs 19.04 min (Direct) per task over 25 settings</sub>  
  ⚠️ <sub>Authors: 'The current framework does not include a dedicated motion-level collision-checking layer.' Evaluation is about time cost vs. the authors' own single-agent and fixed-delegation baselines; no learned-policy (VLA) comparison. Progress is human-annotated; operators monitor safety. The model is named only as 'Astra'. Releases a real-world rollout dataset.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="evomisty"></a>
- **[EvoMisty: Building, Optimizing, and Evolving Capabilities on a Social Robot](https://arxiv.org/abs/2611.31341)**
  University at Buffalo · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31341)] [[Project](https://wangxiaoshawn.github.io/projects/evomisty/index.html)]  
  Coding agents build a social robot's capabilities from its documentation and verify them on hardware. 'The two agents construct 109 and 107 verified atomic capabilities, respectively. Both complete all 28 AutoMisty benchmark tasks and seven additional tasks beyond AutoMisty's capabilities.' 'Optimization improves all seven evaluated metrics across five tasks', e.g. 'dialogue response latency decreases by 52% and 71%'.  
  <sub>**Model:** Claude Opus 5.5, GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Plugin for Claude Code (Opus 5.5) and Codex (GPT-6 Astra): the agent reads Misty II documentation, writes a control program, verifies each capability on the physical robot, writes task programs from the capability and skill libraries, and optimizes them on user-specified metrics · **Eval:** real · **Judged by:** agent-written automatic checks plus human checks for anything seen or heard; optimisation metrics measured by the authors on held-out data · **Trials:** 28 AutoMisty tasks + 7 new tasks on one physical Misty II; attempts per task not stated</sub>  
  ⚠️ <sub>Authors: 'the applicability of EvoMisty to other robot platforms remains to be validated'; 'Capability verification and task completion checks still rely on human observation and feedback'. Tasks are mostly speech, display and base motion, with no manipulation. The AutoMisty baseline was rerun by the authors. Code 'coming soon'.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="supernav-1-5"></a>
- **[SuperNav-1.5: Structured Spatial Memory For Agentic Navigation Systems](https://arxiv.org/abs/2611.29912)**
  Zhejiang University · BYD New Technology Research Institute · Shenzhen University · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.29912)] [[Project](https://zju3dv.github.io/SuperNav-1.5/)] [[Code](https://github.com/zju3dv/SuperNav)] ![stars](https://img.shields.io/github/stars/zju3dv/SuperNav?style=flat-square&label=%E2%98%85)  
  Object-goal navigation, not manipulation: a frontier MLLM (GPT-5.6-terra) builds and reuses its own structured spatial memory and hands routes to a geometric executor. On Habitat-GS multi-object episodes it reaches 52.00 SR / 0.2494 SPL vs 34.00 / 0.1388 for SuperNav and at most 4.00 SR for learned navigators (OmniNav, NaVid, Uni-NaVid, StreamVLN); on HM3D-OVON val-unseen 80.00 SR vs 73.33 for SuperNav (3600 s group). Swapping in KIMI-k3-256k or GLM-5.3-flash gives 85.00 and 82.50 SR vs 82.50 on a 40-task ablation.  
  <sub>**Model:** GPT-5.6-terra (high reasoning effort), KIMI-k3-256k (ablation), GLM-5.3-flash (ablation), GPT-6.1-sol (embodied QA) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Frontier MLLM agent makes tool calls to create, update, search and inspect map-grounded memory nodes on an agent-built area-segmented occupancy map, and picks a map marker or memory node as the destination; a geometric executor plans with A* and runs primitive actions; the agent ends each episode with an explicit Stop · **Eval:** sim+real · **Judged by:** benchmark metrics in simulator (SR/SPL, 1 m threshold); real robot qualitative only · **Trials:** HM3D-OVON val-unseen 120 episodes; Habitat-GS 150 single- and 150 multi-object episodes; Demand-Bench 200 episodes; each episode run once; ablations on 40 tasks; real Unitree Go2: qualitative demonstrations, no trial counts</sub>  
  ⚠️ <sub>Navigation only. Authors: the occupancy map and geometric navigation depend on accurate LiDAR or depth and odometry; sensor errors or drift may distort the geometry. Real-robot results on a Unitree Go2 are demonstrations with no reported trial counts or success rates. Latency and cost not reported. Infrastructure failures are retried.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="gemini-4-hydrogen"></a>
- **[Gemini 4 Hydrogen: a faster model for general purpose robotics](https://developers.googleblog.com/gemini-hydrogen-for-robotics/)**
  Google DeepMind · *Blog* · 2026-11-17 · `💬 post only`  
  [[Code](https://github.com/google-deepmind/robotics-antigravity-plugin)] [[Post](https://developers.googleblog.com/gemini-hydrogen-for-robotics/)] ![stars](https://img.shields.io/github/stars/google-deepmind/robotics-antigravity-plugin?style=flat-square&label=%E2%98%85)  
  A general-purpose fast Gemini 4 model that replaces Gemini Robotics ER 2 for embodied reasoning and ships a Robotics plugin for Google Antigravity (I2RT YAM, SO-ARM101, FR3 Duo, YAM Pro). On Artificial Analysis Robotics 0.1, 'Hydrogen scores 58', similar to Argon at a lower cost per token; a new arm is 'calibrated and ready for tasks in about 10 minutes'.  
  <sub>**Model:** Gemini 4 Hydrogen (gemini-4-hydrogen) · **Interface:** Plain-language goal + camera view; the model plans, writes and runs control code (Google Antigravity Robotics plugin, MuJoCo, Gemini API); can also drive arms directly from images. Low-level controller not described. · **Eval:** real · **Speed/cost:** 'faster' (qualitative only); 'lower cost per token' than Argon (no figure)</sub>  
  ⚠️ <sub>Vendor blog; no success rates, trial counts or latency figures. The AA score is Google-reported. Antigravity requires a paid Google AI Pro or Ultra subscription.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="forceharness"></a>
- **[ForceHarness: Turning Force into Action and Physics for Frozen Frontier Models](https://arxiv.org/abs/2611.21099)**
  Show Lab, NUS · *Paper* · 2026-11-16 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.21099)] [[Project](https://showlab.github.io/ForceHarness)]  
  Gives API-only frozen models force sensing without demos or finetuning, on a Franka FR3 with no wrist F/T sensor. Real robot: GPT-6 Astra goes from 2/60 without force to 54/60, GPT-6.1 Sol reaches 47/60. ForceBench: Astra and Sol 87.5% (Fable 75.0%) vs 35.31% for the best trained policy; HiddenPhys: Astra 87/140 → 135/140, matching the hand-written expert at 136/140.  
  <sub>**Model:** GPT-6 Astra, GPT-6.1 Sol, Claude Fable 5.2 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** One tool call per turn picking a self-terminating force primitive (move_until_contact, push, insert, screw, …) run by admittance control on the stock impedance controller; a physics translation layer returns mass, friction, contact height with uncertainty · **Eval:** sim+real · **Judged by:** human operator (real); ForceBench public evaluator; HiddenPhys code check on final state · **Trials:** real: 6 tasks × 10 episodes per condition; ForceBench 8 tasks × 10; HiddenPhys 7 tasks × 20 seeds · **Speed/cost:** 'Model queries add seconds between primitives'; cuts Astra's cost per episode by 45% (HiddenPhys)</sub>  
  ⚠️ <sub>Authors: 'Model queries add seconds between primitives and preclude reactive coordination, a fixed menu limits new motion laws, and our ablations run only in simulation.' Primitive menu, physics estimators and per-task instructions are hand-written; ForceBench tools were tuned on 8 of 10 seeds; HiddenPhys gives object poses as noisy text (privileged state). Code to be released on publication.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="reins"></a>
- **[Reins: Frontier Multimodal Models Driving Real Robot Arms on Long-Horizon Tasks, Zero-Shot](https://arxiv.org/abs/2611.16632)**
  — · *Paper* · 2026-11-12 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.16632)]  
  Targets the 'blind while the arm moves and while it thinks' problem. GPT-6.1 Sol succeeds in 88% of real episodes with no task-specific code; without the harness it fails every shell game and takes 8× as long. Three frontier models perform alike but differ in tracking a scene that changes while the actor thinks. Also builds a sim-ready twin of the scene for continual learning.  
  <sub>**Model:** GPT-6.1 Sol, GPT-6 Astra, Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** 3D perception tools plus atomic actions that report contact and grip; actions chained in one call with per-step conditions; a second 'narrator' instance watches the cameras continuously · **Eval:** real · **Trials:** 5 real long-horizon tasks (dual-arm)</sub>  
  ⚠️ <sub>Code to be released on publication.</sub>  

<a id="amp1"></a>
- **[On Agentic Manipulation Policies](https://arxiv.org/abs/2611.09892)**
  Apple · *Paper* · 2026-11-06 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2611.09892)] [[Project](https://apple-aiml-research.github.io/ml-amp/)] [[Code](https://github.com/apple-aiml-research/ml-amp)] ![stars](https://img.shields.io/github/stars/apple-aiml-research/ml-amp?style=flat-square&label=%E2%98%85)  
  Reference harness that runs unchanged on single-arm, bimanual, and mobile manipulation with no grasp/push/place skills. Zero-shot 85.6% on RoboLab-120 (vs 49.2% leading VLA, 42.9% leading WAM); 104/108 real-world successes. AMP1+ adds a persistent notes/code memory that lifts RoboDojo from 26.4% to 84.1% after practice.  
  <sub>**Model:** Claude Opus 5.5 (main real-world), Gemini 4 Argon, 13 models incl. 6 open-weight · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Python in a persistent interpreter; SDK for sensing, a segmented scene model, and timed TCP waypoints (harness does IK + limit checks) · **Eval:** sim+real · **Judged by:** benchmark checkers (sim); experimenters (real) · **Trials:** 108 real trials over 12 tasks × 3 robots · **Speed/cost:** avg 34.8 model calls per RoboLab episode</sub>  
  ⚠️ <sub>Authors: 'AMPs are not yet practical, as the robot spends much of each episode waiting for the model.' Quasi-static scenes only; no mid-trajectory revision. Proposed fix is to distill AMP experience into fast local controllers.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="dimure"></a>
- **[DiMuRe: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution](https://arxiv.org/abs/2611.04226)**
  Beijing Institute of Technology · *Paper* · 2026-11-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.04226)]  
  A recovery layer for program-based robot-use agents, plus LIBERO-Disturb, a benchmark of mid-execution disturbances for both program agents and VLAs. On 801 disturbed Encore cases, Local DiMuRe reaches 77.65% complete-task success vs 58.68% for the original program under the same physical-step allowance; Full DiMuRe reaches 81.90% with terminal MLLM replanning, an additional step allowance and early handoff.  
  <sub>**Model:** DeepSeek V4.1 Flash (terminal replanning) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Diagnosis selects reuse of the robot-use agent's task program, predefined recovery skills (including bounded GraspVLA grasping), or, after the program exits, MLLM-generated corrective code from images and execution feedback; each recovery is locally verified · **Eval:** sim · **Judged by:** LIBERO-Disturb task checks · **Trials:** 801 scheduled disturbed Encore cases (30 fixed Encore programs × 3 reset seeds)</sub>  
  ⚠️ <sub>Authors: current evidence is limited to simulation; Full's extra allowance and early handoff mean its gain over Local cannot be attributed to MLLM replanning alone; Encore and VLA evaluations use different disturbance versions and protocols, so they are not directly comparable.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="openrua"></a>
- **[OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies](https://arxiv.org/abs/2610.02459)**
  — · *Paper* · 2026-10-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.02459)]  
  An off-the-shelf coding agent, with no bespoke primitives, reaches 99.0% on CaP-Bench and 87.0% on LIBERO-PRO. Emergent behaviour: the agent writes its own metric-perception code in 96.8% of episodes and its own motion-control clients in 95.9%.  
  <sub>**Model:** Claude Code + Claude Opus 5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Zero-abstraction: terminal access to native ROS 2 plus its docs only; perception becomes file I/O, manipulation becomes coding · **Eval:** sim · **Judged by:** benchmark checkers</sub>  
  ⚠️ <sub>Secondary critiques note the simulator is paused while the agent thinks, episodes take ~100 turns, and baselines are copied from original papers. The OpenRUA team also published retests of RoboDojo leaderboard entries (see Critiques).</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="rapid"></a>
- **[RAPID: Robot Agentic Programming from Demonstrations](https://arxiv.org/abs/2609.30249)**
  — · *Paper* · 2026-09-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.30249)] [[Project](https://yuyaoliu.me/projects/rapid)]  
  From one visual human demonstration, infers a testable spec, primitives, and an environment, then generates, verifies, and refines robot programs. Covers 8 contact-rich nonprehensile tasks (sim and a real Franka) plus LIBERO-Pro.  
  <sub>**Model:** coding agent · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Object-centric relational programs whose primitives are trajectory-optimization programs · **Eval:** sim+real</sub>  

<a id="aquacap"></a>
- **[AquaCap: A Training-Free Underwater Embodied Agent with Code-as-Policy](https://arxiv.org/abs/2609.23133)**
  Sun Yat-sen University · Dalian University of Technology · *Paper* · 2026-09-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.23133)]  
  Closed-loop code-as-policy for an underwater ROV with no training, using only onboard camera images and robot state. 'AquaCap achieves an overall SR of 66.43%, outperforming U0 by 19.29 percentage points' in simulation; real ROV grasping and transport are demonstrated.  
  <sub>**Model:** DeepSeek-V4-Pro (policy), DeepSeek-V4-Flash (coding), Qwen3.7-Flash (VLM) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Policy agent plans condition-aware stages; coding agent writes control programs over high-level ROV / arm APIs; failure-aware memory drives replanning and code revision · **Eval:** sim+real · **Judged by:** task-specific success criterion (lift held, transport within distance) · **Trials:** Sim: 20 Stonefish tasks; real: 10 grasping + 10 transport trials</sub>  
  ⚠️ <sub>Authors: 'Execution efficiency, however, remains a key bottleneck'; controls the ROV only through high-level APIs, not thruster dynamics; real-world success is much lower than in sim.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="agent-as-policy"></a>
- **[Agent as Policy for Robotic Manipulation](https://arxiv.org/abs/2609.12541)**
  — · *Paper* · 2026-09-11 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2609.12541)] [[Project](https://agent-as-policy-2026.github.io/)] [[Code](https://github.com/agent-as-policy-2026/agent-as-policy)] [[Data](https://huggingface.co/datasets/Agent-as-Policy/agent-as-policy)] ![stars](https://img.shields.io/github/stars/agent-as-policy-2026/agent-as-policy?style=flat-square&label=%E2%98%85)  
  A general agent drives a physical robot through the whole task, including dynamic and deformable ones (dice flipping, targeted throwing, bimanual towel folding, assembly from human video). At least 80% success on 7 of 8 task configurations. Reusing saved procedures shortens execution over repeated trials.  
  <sub>**Model:** general-purpose agent · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Agent reads visual evidence, writes programs, issues motion commands, revises on physical outcomes · **Eval:** real · **Judged by:** authors</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="gta-2"></a>
- **[GTA-2: A Multi-VLM Framework for Synthesizing Robot Manipulation Skills via Grounded Task Axes](https://arxiv.org/abs/2609.09808)**
  — · *Paper* · 2026-09-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.09808)] [[Project](https://gta2-project.github.io/)]  
  Zero-shot 73.9% average on 14 real-robot tasks, 31.4 pp above the strongest baseline (π0.5 and two Code-as-Policies variants); targeted human feedback raises it to 90.7%.  
  <sub>**Model:** Gemini 3.1 Pro (all agents) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Four VLM agents build task-axis skills: keypoints/axes, controller compositions, scene parameters · **Eval:** real · **Judged by:** authors · **Trials:** 14 real tasks</sub>  

<a id="push-t-agentic"></a>
- **[Revisiting the "Push-T" Robot Manipulation Task with Agentic Robotics](https://arxiv.org/abs/2608.18227)**
  UC Berkeley · *Paper* · 2026-08-18 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2608.18227)]  
  A demonstration-free code-as-policy for Push-T, built by Claude Code with Fable 5. The state controller reaches 100.0% success (vision controller 97.2%) vs 62.5% for the LeRobot Diffusion Policy checkpoint over 200 seeds, at 120.1 vs 223.7 mean steps. A self-generated curriculum extends it to Push-A–Z (99.4% overall) and to simulated Franka (vision 89.8%) and UR5e (vision 98.5%).  
  <sub>**Model:** Claude Code with Fable 5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Coding agent writes, runs and revises a state-machine / MPC controller and vision pipeline offline in simulation; the generated code is the runtime policy (no LLM in the 10 Hz loop) · **Eval:** sim · **Judged by:** gym_pusht coverage threshold (simulator checker) · **Trials:** Push-T: 200 seeds; Push-A–Z: 25 episodes per letter (650) · **Speed/cost:** about 9.5 million output tokens, approximately $1,500–$2,000 API cost, approximately 221 hours in auto mode</sub>  
  ⚠️ <sub>Authors: the agent may exploit simulator-specific state or contact behaviour unavailable on real robots; 'Claude is computationally expensive and sensitive to the prompt.' State controllers use privileged ground-truth state. Simulation only; development took ~221 h under human interaction.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="step-stl"></a>
- **[STeP: Signal Temporal Logic for Precise Specifications for Action Generation with Vision Language Models](https://arxiv.org/abs/2607.18580)**
  University of Maryland, College Park · *Paper* · 2026-07-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2607.18580)]  
  'On LIBERO-PRO, STeP retains 54%-89% success across five of six evaluated perturbation settings', against 12%–26% for CaP-Agent0 (copied from CaP-X); on LIBERO-Constrained it reaches 80% safe success vs 14% for SmolVLA.  
  <sub>**Model:** GPT-5.4 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** GPT-5.4 (System 2) formalizes the instruction as a Signal Temporal Logic spec over a fixed predicate / skill library; RRT + MPC (System 1) enforces it; an online STL monitor recalls System 2 with a history log to replan · **Eval:** sim+real · **Judged by:** simulator checker (LIBERO / LIBERO-PRO); not stated (real) · **Trials:** LIBERO-Constrained: 49 task–constraint instances; replanning: 20 trials</sub>  
  ⚠️ <sub>Authors: 'To resolve objects and their locations in LIBERO we read privileged simulator state'; a fixed predicate library limits generalization; LIBERO-PRO baselines are not re-run.</sub>  

<a id="spark-bt"></a>
- **[Sequential Planning via Anchored Robotic Keypoints](https://arxiv.org/abs/2606.30613)**
  Case Western Reserve University · *Paper* · 2026-06-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2606.30613)] [[Project](https://cwru-aism.github.io/spark-page/)]  
  With one open-weight 27B planner at 4-bit, no practice on the evaluated tasks and no ground-truth poses, SPARK reaches 75.1% mean success on six LIBERO-PRO position and task settings and 69.7% on the held-out language and object settings. On hardware it completes 150 of 220 trials (68.2%) across 11 task-platform settings on three robots; on CaP-Bench it scores 65.1% vs 68.3% for CaP-Agent0's three-model ensemble.  
  <sub>**Model:** Qwen3.8-27B (4-bit, local; sim main table), Gemini 3.5 Flash (hardware), gemini-3.1-pro-preview (ablation) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** The LM writes a YAML behavior tree over a fixed skill library from SAM3 masks, 3D keypoints and the instruction; each step is re-anchored to the current scene and verified, with local recovery before asking for a new plan · **Eval:** sim+real · **Judged by:** benchmark checkers (sim); hardware trials · **Trials:** 50 episodes per task on LIBERO-PRO; 20 trials per task-platform on hardware (220 total)</sub>  
  ⚠️ <sub>In the headline run the benchmark's success check is read after each attempt to decide retries; with the robot's own checks only, it scores 67.5%. LIBERO tasks were used to develop the controllers and skills. Lowest on the goal suite (66.7%). Hardware cells with 20 trials vary by about ±20 points.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="project-fetch-2"></a>
- **[Project Fetch: Phase two](https://www.anthropic.com/news/project-fetch-phase-two)**
  Anthropic (Frontier Red Team) · *Report* · 2026-06-18 · `💬 post only`  
  [[Post](https://www.anthropic.com/news/project-fetch-phase-two)]  
  Re-runs the 2025 Phase One robodog tasks (human teams with and without Claude, Opus 4.1) with Claude Opus 4.7 working alone: 'Opus 4.7 was 37.7 times faster than Team Claude-less and 18.9 times faster than Team Claude.' Its attempts at autonomous ball retrieval 'were poorly controlled and (again, like our human participants) not successful.'  
  <sub>**Model:** Claude Opus 4.7 (Claude Code, adaptive thinking, max effort) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Claude Code on a laptop plugged into an off-the-shelf robot quadruped writes and runs the code to connect sensors, detect the ball and attempt autonomous fetching; a researcher only enters the first prompt and approves commands and task transitions · **Eval:** real · **Judged by:** researchers (timed completion, qualitative success) · **Trials:** 3 trials per task · **Speed/cost:** 'Claude Opus 4.7 alone completed tasks in 9 minutes 35 seconds' (the four tasks every team completed)</sub>  
  ⚠️ <sub>Only the tasks that needed no physical controller were run. Authors: 'None of the tasks tested low-level robotic control'; Claude 'still struggled with using the robot to precisely move the beach ball'; a researcher with more robotics experience completed autonomous fetching. Mythos Preview was excluded from the comparison. Speed-up versus human teams, not a success-rate benchmark.</sub>  

<a id="coenv-coex"></a>
- **[CoEnv: Code-Driven Exploration in Real-to-Sim Digital Twins for Multi-Arm Manipulation](https://arxiv.org/abs/2604.05484)**
  USTC · CUHK-Shenzhen · Fudan · SJTU · Shanghai AI Lab et al. · *Paper* · 2026-04-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2604.05484)] [[Project](https://faceong.github.io/CoEnv/)]  
  On five real multi-arm tasks with up to three heterogeneous robots, 'CoEx reaches 70% average success, against 50% for the same system without the code agent'; a π0.5 policy fine-tuned on agent-generated rollouts is also reported.  
  <sub>**Model:** Claude Code (code agent), GPT-5.6 Sol (planner) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Claude Code writes a complete multi-arm program, runs it in a real-to-sim digital twin and refines it against privileged-state checks, checkpoint predicates and rendered views; verified joint trajectories are replayed on hardware after collision checks · **Eval:** sim+real · **Judged by:** twin verifier (privileged state) during exploration; task milestones on the real robots · **Trials:** 10 per agent per task, 5 real tasks</sub>  
  ⚠️ <sub>Authors: 'Real-world execution is open-loop replay, so residual pose offsets remain a main source of failure'; programs query privileged simulator state; rigid objects, fixed bases, static scenes; evaluation is modest in scale.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="cap-x"></a>
- **[CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation](https://arxiv.org/abs/2603.22435)**
  UC Berkeley · NVIDIA · Stanford · CMU · *Paper* · 2026-03-23 · `💻 code / results` · 🏷️ ICML 2026 (per catalogs)  
  [[Paper](https://arxiv.org/abs/2603.22435)] [[Project](https://capgym.github.io/)] [[Code](https://github.com/capgym/cap-x)] ![stars](https://img.shields.io/github/stars/capgym/cap-x?style=flat-square&label=%E2%98%85)  
  CaP-Gym environment + CaP-Bench. Finding: performance rises with human-crafted abstractions and falls as they are removed, but scaling agentic test-time compute (multi-turn, execution feedback, visual differencing, skill synthesis) closes much of the gap. Introduces training-free CaP-Agent0 and CaP-RL (RL with verifiable rewards, sim→real).  
  <sub>**Model:** 12 models incl. Gemini 3 Pro, GPT-5.2, Claude Opus 4.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Programs that compose perception and control primitives at varying abstraction levels (CaP-Gym) · **Eval:** sim+real · **Judged by:** benchmark checkers</sub>  
  ⚠️ <sub>Authors propose a hybrid in which agents handle logic and recovery while VLAs handle fine motor control.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="unimanip"></a>
- **[UniManip: Open-World Robotic Manipulation via Agentic Operational Graphs](https://arxiv.org/abs/2602.13086)**
  Nanyang Technological University · *Paper* · 2026-02-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2602.13086)] [[Project](https://henryhcliu.github.io/unimanip)]  
  A small general VLM orchestrates an explicit operational graph with closed-loop verification and recovery. It reaches 0.83 task success in cluttered scenes (RoboEXP 0.39, no-graph variant 0.40) and 0.94 on the VLA benchmark vs 0.71 for the strongest baseline. On LIBERO-Pro it scores 0.77/0.85 on Object Pos/Task, against π0.5's 0.17/0.01.  
  <sub>**Model:** Qwen3-VL-4B · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A VLM builds and updates an Agentic Operational Graph over tool calls; a scene graph supplies affordances and a safety-aware planner synthesises collision-free trajectories; the VLM verifies outcomes and repairs locally or replans · **Eval:** sim+real · **Judged by:** benchmark checkers (sim); trial success criterion on hardware (object in receptacle, no e-stop or intervention) · **Trials:** 10 trials per task and method on the Galaxea A1 (80 in clutter); 15–20 per task in cross-embodiment tests</sub>  
  ⚠️ <sub>Authors: failures are dominated by grasping (0.16 of all trials, from single-view depth noise) and embodiment kinematics. π0.5 beats it on LIBERO-Pro Goal Pos (0.38 vs 0.33).</sub>  

<a id="faea"></a>
- **[Demonstration-Free Robotic Control via LLM Agents](https://arxiv.org/abs/2601.20334)**
  — · *Paper* · 2026-01-28 · `📄 peer-reviewed` · 🏷️ IROS 2026  
  [[Paper](https://arxiv.org/abs/2601.20334)]  
  Frontier Agent as Embodied Agent: 84.9% LIBERO, 85.7% ManiSkill3, 96% MetaWorld, approaching VLAs trained on fewer than 100 demos per task, with zero demonstrations. One round of human feedback raises LIBERO to 88.2%.  
  <sub>**Model:** Claude Agent SDK (unmodified) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Software-engineering agent loop applied unchanged to manipulation · **Eval:** sim · **Judged by:** benchmark checkers</sub>  
  ⚠️ <sub>Uses privileged environment state. Authors scope the claim to 'tasks dominated by deliberative, task-level planning'.</sub>  

<a id="alrm"></a>
- **[ALRM: Agentic LLM for Robotic Manipulation](https://arxiv.org/abs/2601.19510)**
  TII · *Paper* · 2026-01-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2601.19510)] [[Project](https://tiiuae.github.io/ALRM/)]  
  Agentic framework plus a 56-task simulation benchmark with linguistically varied instructions. Claude-4.1-Opus is the top closed model under both modes.  
  <sub>**Model:** 10 LLMs; best closed: Claude-4.1-Opus; best open: Falcon-H1-7B · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** ReAct loop in two modes: Code-as-Policy (writes control code) and Tool-as-Policy (iterative tool calls) · **Eval:** sim · **Judged by:** benchmark checkers</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

**Cross-listed here:**

- ↪ **[MobileRUA](#mobilerua)**: MobileRUA: An Agent Framework for Household Mobile Manipulation <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[SpecRUA](#specrua)**: SpecRUA: Speculative Robot-Use Agents <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Robota-RSI](#robota-rsi)**: Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[HexaShell + VLA Monitor hybrid](#hexashell-vla-monitor)**: Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[R²SI](#r2si)**: R$^2$SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RUAcc-3D](#ruacc-3d)**: RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[RoboDeliberator](#robodeliberator)**: RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[e2RUA](#e2rua)**: e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Code as DAgger](#code-as-dagger)**: Code as DAgger: Teaching Robot Policies to Recover through Agentic Coding <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Thinking Faster (bicycle G1)](#thinking-faster)**: Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[SHARD](#shard-jailbreak)**: Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[Fast-RUA](#fast-rua)**: Fast-RUA: Post-Training a Real-Time Robot-Use Agent <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[ADLIB](#adlib)**: ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Agentic Policies: A Tutorial](#agentic-policies-tutorial)**: Agentic Policies: A Tutorial <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[OpenCaP audit (What Does the Success Rate Hide?)](#opencap-audit)**: What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[APRO](#apro)**: Measuring Agentic Physical Reasoning <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[EmbodiVerse](#embodiverse)**: EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[KARD (KnowinAgent-for-RoboDojo)](#kard)**: KnowinAgent-for-RoboDojo Technical Report <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Robo-bench (Vals AI)](#vals-robo-bench)**: Robo-bench <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[GigaEvo-Robotics](#gigaevo-robotics)**: GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[HHH Robots](#hhh-robots)**: Helpful, Honest, and Harmless Robots <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[CaAP](#caap)**: CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[LabApprentice](#labapprentice)**: LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Harness²](#harness-squared)**: Harness$^2$: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[HardwareRSI](#hardware-rsi)**: Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Grounded RSI](#grounded-rsi)**: Grounded Recursive Self-Improvement of Robot Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboMite](#robomite)**: RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RALLY](#rally)**: Structuring Robotic Harnesses Through Adversarial and Collaborative Play <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Mibot-RUA](#mibot-rua)**: Mibot-RUA (Mibot_RSI): RoboDojo agent-track entry <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[STAGE](#stage-vla-cap)**: Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[SEEK](#seek)**: SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Skeptic](#skeptic)**: Skeptic: Grounding Failure Diagnosis for Robot Skill Discovery <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[MARGIN](#margin)**: MARGIN: A Risk-Aware Agent for Robot Program Refinement <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[DeCoNav-Act](#deconav-act)**: DeCoNav-Act: Benchmarking Collective Physical Capability in Multi-Robot Mobile Manipulation <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RESET](#reset-one-demo)**: RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Paper context for LLM quadruped navigation](#paper-context-quadruped)**: Does Research-Paper Context Improve LLM-Generated Quadruped Navigation? An Exploratory Simulation Study <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[RoboARC](#roboarc)**: RoboARC: Physical Puzzles for Robotic Manipulation under Spatial Constraints <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Real2Worlds2Real](#real2worlds2real)**: Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RUIBench](#ruibench)**: RUIBench: What Makes a Good Robot-Use Interface? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RoboUniverse-10K](#robouniverse-10k)**: RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Astra on Codex (Robocurve)](#codex-vs-inspect-robots)**: Why is Astra better on Codex for robotics? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Contact Harness](#contact-harness)**: Contact Harness: Enabling VLM Agents to Perform Contact-Rich Manipulation <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[Waddle-1](#waddle-1)**: Waddle-1: a robot-use agent that directs local lower-level policies <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[γ-Scape](#gamma-scape)**: $γ$-Scape: An Agent-Centric World for Mobile Embodied Intelligence <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[EmbodyAgent](#embodyagent)**: EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[UniCraft](#unicraft)**: Alignment Drives Reuse: Learning Generalizable Robot-Use Agents from Heterogeneous Experience <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboTeam](#roboteam)**: RoboTeam: Benchmarking Vision-Based Multi-Agent Control of Many Robot Arms in Real Time <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[When the World Is the Test Suite](#world-is-the-test-suite)**: When the World Is the Test Suite: Agentic Intelligence for the Physical World <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[JustRUA](#justrua)**: JustRUA: A Controlled Study of GPT-6 Robot-Use Agents <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[uni-robot-agent](#democratizing-rua)**: Democratizing Robot-Use Agents: A Unified Harness with Open Models <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[robo-agent-bench](#robo-agent-bench)**: robo-agent-bench <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[SO-101 Bench](#so101-bench)**: SO-101 Bench: Accessible Spatial Manipulation <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Recursia](#recursia)**: Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[SCOPE](#scope-program-edits)**: SCOPE: Selective Certification of Program Edits for Embodied Heuristic Learning <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Astranomy](#astranomy)**: Astranomy: An Empirical Study of GPT-6 Astra as a Native Robot Policy <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[LADDER](#ladder)**: LADDER: A Long-Horizon Robot Manipulation Benchmark <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Real2Gym](#real2gym)**: Real2Gym: Building Gyms from Videos, Bringing Skills to Robots <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[HuGo](#hugo)**: HuGo: LLMs as Whole-Body Policy Code Designers for Humanoid Loco-Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[GPT-Policy](#gpt-policy)**: In-Context Robot Learning with VLM Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[EMERGE-Policy](#emerge-policy)**: EMERGE-Policy: A Robot Mind Emerges Beyond a Single Policy <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[ASPIRE](#aspire)**: ASPIRE: Agentic /Skills Discovery for Robotics <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[NovaPlan](#novaplan)**: NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>

</details>

<a id="orchestrated"></a>
## 🎛️ Frontier Model over a Learned System 1 / System 0

*The general model supervises, steers, or edits the output of a learned low-level controller (a VLA, a world-action model, or a whole-body tracker). This is where the 'is System 1 still needed?' question is decided.*

<details open><summary><b>35 entries</b> + 21 cross-listed</summary>

<a id="edit-weight-space"></a>
- **[Large Language Models Can Edit Robot Policies in Weight Space](https://arxiv.org/abs/2612.14417)**
  POSTECH; Seoul National University of Science and Technology · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.14417)]  
  An LLM System 2 repairs or repurposes a deployed RL locomotion policy by directly editing its weights while it keeps running. 'EDIT restores locomotion in 30 of 32 fault cases without interrupting the robot's operation. The median recovery time including language model inference is 36 seconds. In contrast, gradient-based fine-tuning performed under the same conditions succeeds in at most two cases.' Fable 5.2 recovers 32/32; on new behaviours (backward, half speed) Opus 5.5 reaches the target in 10 of 16 runs; fault edits match the analytical compensation with 'median cosine similarity 1.00'.  
  <sub>**Model:** Opus 5.5, Fable 5.2, Sonnet 5.5, Haiku 5.5, GPT-6.2-Astra, GPT-6.2-Sol, GPT-6.1-Terra · **Below it:** trained by the agent · **Interface:** System 2 (an LLM, medium effort by default) receives the robot description, state/action specs, the MLP equations and weights, reward/success criteria and closed-loop state-action-reward records, analyses them in an isolated numpy/scipy Python environment (no simulator state access), and writes edited weights for System 1, a 2x64 tanh MLP locomotion policy trained with SAC or PPO; System 1 keeps controlling the robot while edits are prepared, and System 2 can observe each deployed candidate for 1-60 s or revert. · **Eval:** sim · **Judged by:** predefined criteria on simulator returns/velocities: sustained recovery (>=90% of lost reward in a 10 s window, mean score >=0.90 until t=600 s); new-behavior speed/direction criteria · **Trials:** Online Edit: 48 cases (8 seed-0 policies on 4 Gymnasium MuJoCo v5 robots x 4 fault + 2 new-behavior tasks), 600 s robot-time runs; replication on 16 more policies (96 cases); Offline Edit: 64-episode budget, scored on 100 held-out episodes · **Speed/cost:** Opus 5.5 median 36 s from alarm to sustained recovery (Fable 5.2 26 s; GPT-6.2-Astra 32 s); median 21 s to first deployment for Opus 5.5; estimated USD 0.27 per Online Edit run for Opus 5.5 (Haiku 5.5 0.01, Sonnet 5.5 0.12, Fable 5.2 0.82, GPT-6.1-Terra 0.03, GPT-6.2-Sol 0.13, GPT-6.2-Astra 0.25)</sub>  
  ⚠️ <sub>Authors: 'our experiments are limited to simulated locomotion with compact two-hidden-layer MLP policies'; 'on physical robots, certain state components and task rewards cannot be measured directly from onboard sensors'; and 'gradient-based fine-tuning matches or outperforms it when sensor information is lost or the robot's body and dynamics change substantially'. Faults are synthetic sign reversals/offsets with known analytical fixes; System 2 sees reward records and the reward function. The simulated robot keeps running during LLM inference (600 s robot time), but no hardware. Fable 5.2 Table 1 numbers come from the paired ablation runs; one run per case.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="preflight"></a>
- **[PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies](https://arxiv.org/abs/2612.12919)**
  Meituan, Tsinghua University · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.12919)]  
  A training-free interface where an agent picks where a frozen VLA should approach and for which phase and action indices, and an adapter injects that into the VLA's action sampling. With GPT-Astra-Medium it reports '472/500 (94.4%) on RoboTwin, 283/540 (52.4%) on RoboDojo, and 240/320 (75.0%) on RoboCasa365'; the same frozen checkpoints alone score 45.20%, 10.00% (pi0.5) and 35.63% under the same 10-pair protocol, and equal-time native resampling adds only +1.17 to +3.30 points. In the strictly paired 3-pair runs with the lighter Terra reviewer, gains are about one success (RoboTwin 63 vs 62, RoboDojo 19 vs 15, RoboCasa365 31 vs 30).  
  <sub>**Model:** GPT-Astra-Medium (paper's name), Terra (paper's name) · **Below it:** frozen learned policy · **Interface:** At scheduled review intervals a multimodal reviewer reads RGB (and frame history), uses tools such as SAM 2 masks and calibrated depth, and emits a structured reference (target, frame, task phase, action-index range, guidance switch); a policy-specific adapter turns it into waypoint inpainting (LingBot-VLA, RoboTwin), an FK spatial-cost gradient on joint actions (pi0.5, RoboDojo) or a differentiable point cost (XR1, RoboCasa365) applied to the frozen VLA's action sampling before a short action prefix runs; guidance is bypassed when rejected or gated off. No privileged object poses or rewards · **Eval:** sim · **Judged by:** benchmark simulator success checks (RoboTwin, RoboDojo, RoboCasa365), run by the authors · **Trials:** 10 pairs per task/configuration: RoboTwin 50 tasks (500), RoboDojo 54 configurations (540), RoboCasa365 32 composite tasks (320); separate 3-pair strictly paired runs with Terra (125 / 161 / 96 valid pairs); 16-state best-of-six resampling diagnostic · **Speed/cost:** reviewer p50 1.9 s (RoboTwin), 14.5 s (RoboDojo), 8.2 s (RoboCasa365); mean episode wall time 128.4 / 295.6 / 204.2 s vs 22.5 / 38.0 / 35.0 s for the native VLA; token counts reported (e.g. 2,765,402 input tokens over 6 RoboDojo episodes); no dollar cost</sub>  
  ⚠️ <sub>Authors: 'single-round aggregate differences remain within baseline stochasticity' in the paired RoboCasa365 comparison; 'Geometric validity does not guarantee manipulation success'; 'fixed heuristic phase gates and benchmark-specific adapters restrict zero-shot portability across embodiments'; external reviewers add 'inference latency and service dependencies'. The +39 to +49 point gains appear only with GPT-Astra-Medium at 10 pairs, while the Terra paired runs show +0.80 to +2.48 points. Leaderboard comparisons are against other groups' official numbers, not the same protocol; RoboDojo results are the authors' 10-episode-per-configuration runs, not an official submission. Models are named only as 'GPT-Astra-Medium' and 'Terra'. Episodes take about 6-8x the native wall time. Simulation only; no code link.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="hexashell-vla-monitor"></a>
- **[Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation](https://arxiv.org/abs/2612.12633)**
  ZIONEER Robotics · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.12633)]  
  Adds a stateful execution harness to HexaShell so a frontier coding agent alternates geometric tools with a frozen VLA for contact stages, with a VLM Monitor deciding when grasp and release handoffs are safe. On 50 RoboCasa365 tasks it reports '85.60% success with adapted skills and 66.13% without task-specific notes' (30 episodes per task), and 85.95% / 66.56% over 39 episodes; published HexaShell scores are 85.6% and 59.3%, and the XR1 leaderboard entry 57.4%. Adapted skills cut mean VLA calls by 15.5% and control steps by 11.1%.  
  <sub>**Model:** GPT-6 Astra · **Below it:** frozen learned policy · **Interface:** Extends HexaShell: one code-writing planner (gpt-6-astra, xhigh reasoning) writes Python cells calling perception, geometric motion primitives and a bounded run_vla tool that runs the frozen Xiaomi-Robotics-1 (XR1) VLA on three RGB views plus robot state for local contact stages (grasp, extraction, placement); inside that tool a visual Monitor (gpt-6-astra, medium reasoning) checks capture vs verified extraction and approves release before explicit gripper-opening completion; handoffs use RGB and proprioception, not simulator contact truth; position memory and optional task-skill notes · **Eval:** sim · **Judged by:** RoboCasa365 evaluator at episode termination (authors' runs); Monitor judgments are not independently labelled · **Trials:** RoboCasa365 RC50 (18 atomic-seen, 16 composite-seen, 16 composite-unseen tasks): 30 retained episodes per task per condition (seeds 20-49, 1,500 per condition); overlapping 39-episode extension (1,950); pretrain scenes with a local seeded reset · **Speed/cost:** mean episode wall time 403.56 s with skills, 467.65 s without; Monitor latency 42-45 s per episode; about 0.98-1.13M planner input tokens and 5.3-6.4k output tokens per episode; no dollar figure</sub>  
  ⚠️ <sub>Authors: the study 'does not independently isolate the VLA, Monitor, memory, or two-stage handoff contribution, nor establish superiority over native HexaShell'; 'skills contain prepared task knowledge, including notes for composite-unseen tasks'; 'Local physical outcomes lack independent labels'; 'The study concerns simulation and does not establish real-robot transfer.' The leaderboard comparison uses different scene/reset protocols (local pretrain scenes vs HexaShell's pretrain50) and is 'score context, not a verified leaderboard placement'. Infrastructure errors were replaced in place (339 error-resume slots without skills, 153 with). No code link.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="loopvln"></a>
- **[LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation](https://arxiv.org/abs/2612.08956)**
  Nanjing University, Institute of Automation (CAS), University of the Chinese Academy of Sciences, Beihang University, FiveAges · *Paper* · 2026-12-05 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.08956)] [[Project](https://yangning-k.github.io/LoopVLN/)] [[Code](https://github.com/Yangning-k/LoopVLN_Code)] [[Data](https://huggingface.co/Njoker/LoopVLN_S1)] ![stars](https://img.shields.io/github/stars/Yangning-k/LoopVLN_Code?style=flat-square&label=%E2%98%85)  
  A frontier VLM plans subgoals and a small trained navigation VLA carries each out in closed loop, so the VLM is called far less often. On OpenNav-100 with GPT-6.1 Sol it reaches '77.7% success rate (SR), outperforming our strongest baseline by 6.0 percentage points while reducing high-level VLM calls by 69.2% (3.2x) and median episode time by 8.9x', with baselines re-run on the same backbone; it reports 74.3% SR on full R2R-CE val-unseen and 72.1% zero-shot SR on RxR-CE English-1,000. On a Unitree G1 it 'completes all 30 trials across three real-world scenes', vs 96.7% for MIP and 86.7% for LightNav-0.  
  <sub>**Model:** GPT-6.1 Sol, Gemini 4 Argon (alt. backbone), GPT-5.5 (alt. backbone), Qwen3.5-397B-A17B (alt. backbone) · **Below it:** frozen learned policy · **Interface:** Outer loop: a frozen VLM (GPT-6.1 Sol, medium reasoning) chooses navigation tools such as ADVANCE (with a sub-instruction and optional pixel marker), SURVEY and BACKTRACK. Inner loop: a Qwen3.5-4B VLA fine-tuned with LoRA on R2R subgoal segments (with perturbed rollouts, DAgger relabeling and completion supervision) emits chunks of up to four discrete actions (0.25 m forward, 30-degree turns, DONE) from fresh views, for up to 48 actions per call; the harness monitors each step and returns an execution report on completion, interruption or budget exhaustion · **Eval:** sim+real · **Judged by:** Habitat VLN-CE success metric (within 3 m of goal) for simulation; real-world success criterion not detailed beyond terminal navigation error · **Trials:** OpenNav-100 (100 R2R-CE episodes) x 3 runs; full R2R-CE val-unseen (1,839 episodes); RxR-CE English-1,000 subset; Unitree G1: 3 scenes x 1 instruction x 10 trials per method (30 for LoopVLN) · **Speed/cost:** median episode time 66.8 s on OpenNav-100 vs 596.2 s for HarnessVLN; 6.9 high-level VLM calls per episode vs 22.4; real robot mean active episode 3.8 min vs 11.9 min for MIP; about $0.070 API cost per episode (control run; excludes local GPU serving)</sub>  
  ⚠️ <sub>Authors: SPL is lower than Qwen-RobotNav-8B (58.0% vs 66.6% on R2R-CE); multi-floor routes (27%) and mid-route deviations (30%) are the largest failure groups; 'Future work will address multi-floor environments and dynamic obstacles on physical robots.' The System 1 VLA is trained on R2R data, so R2R-CE results are not zero-shot. Real-world test repeats one instruction per scene ten times; S1 and the harness run on an off-board server over Wi-Fi. Comparisons with published results use different protocols. Navigation, not manipulation.</sub>  

<a id="genie-master-harness"></a>
- **[Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work](https://arxiv.org/abs/2612.06958)**
  AGIBOT, Peking University, Beihang University, SJTU, Tongji University · *Paper* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06958)]  
  An agent harness over co-designed, guidance-conditioned learned policies for persistent multi-robot work. 'Across six real-world tasks, Genie Master-Harness achieves 78.67% macro-averaged success versus 38.83% for a VLM-based Dual-system baseline' (Human Orchestration with the same policies: 81.00%). It reaches 60.38% on LIBERO-Pro and, on RoboDojo, '56.42% mean success across five dimensions and an overall score of 61.90'.  
  <sub>**Model:** GPT-5.6 Sol (via Codex), GPT-6 Astra (capability-composition study), Qwen3.8-VL-27B (success and error detection) · **Below it:** frozen learned policy · **Interface:** A coding agent (by default Codex running GPT-5.6 Sol) invokes robot capabilities and guides fine-tuned action policies through the Embodied Execution Protocol (EEP), passing subtask instructions plus spatial cues, object references and detailed language; Qwen3.8-VL-27B reports success and errors back; retained task state, asynchronous reflection and memory carry over across trials · **Eval:** sim+real · **Judged by:** human evaluators (real-world SR and TC); benchmark evaluators (LIBERO-Pro, RoboDojo authors' evaluation summary) · **Trials:** real: six tasks with randomized layouts, averaged across groups of trials; capability composition: 100 trials per configuration; LIBERO-Pro: ten trials per task and condition</sub>  
  ⚠️ <sub>Authors: 'remains limited by action-policy competence and guidance quality'; mistaking an unfinished operation for success advances tasks prematurely; 'Tightly synchronized manipulation still requires local controllers or coordinated policies'; stale memories can affect later decisions; experience 'does not guarantee improvement in every round'. RoboDojo numbers come from the authors' evaluation summary, compared with leaderboard entries.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="agenthoi"></a>
- **[AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction](https://arxiv.org/abs/2612.07435)**
  National University of Defense Technology, Honor Robotics · *Paper* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.07435)] [[Project](https://agenthoi.github.io/)]  
  An agent composes measured latent behaviors of a frozen humanoid-object controller with newly written reward prompts into state-feedback programs, and keeps those that pass a fixed verifier. 'Across four tasks without predefined callable skills, AgentHOI achieves 79.0% held-out success, against 69.9% for staged reward programs' (Floor 90.0, Shelf-30 77.0, Shelf-50 90.7, Lift-table 58.3; 9/12 runs registered a program). On a real humanoid, acquired programs place boxes on both levels of a shelf.  
  <sub>**Model:** GPT-6 Astra · **Below it:** frozen learned policy · **Interface:** For a skill missing from the library, the language model (gpt-6-astra) proposes programs in a fixed schema: graphs whose nodes hold catalog latents or new reward functions (turned into latents by a forward-backward reward prompt) and whose edges are guards on measured support, clearance, velocity and posture. The programs run in closed loop, selecting latent prompts for one frozen interaction behavior foundation model (29-joint humanoid, joint-position targets at 50 Hz from proprioception and object pose). Proposals are revised between trials from reports of which verifier criteria failed, in paused simulator copies; a program is registered only if it passes a hand-written verifier fixed before generation · **Eval:** sim+real · **Judged by:** hand-written task verifier fixed before generation (simulator state); held-out states scored separately; real-robot results are demonstrations without reported success rates · **Trials:** acquisition: 4 tasks x 3 runs, up to 5 rounds of at most 3 proposals, scored on held-out states; controller comparison: 3 blocks of 100 randomized trials per task; Rack-4 reuse: 10 layouts · **Speed/cost:** 3.3 language-model calls and 74 rollouts per acquisition run on average</sub>  
  ⚠️ <sub>The language model acts between trials in paused simulator copies, not at control rate; skills are acquired in simulation with privileged state and transferred. Without the fixed verifier, 'the language model writes its own success check' and Shelf-30, Shelf-50 and Lift-table 'drop by 5 to 13 points'. Lift-table reaches only 58.3% held-out, and 3 of 12 runs register no program. Hardware runs use a 200 Hz motion-capture system for box and pelvis poses and are shown as demonstrations with no success rates or trial counts. All acquisition baselines are the authors' reimplementations with the same model; code 'soon'. No limitations section.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="care-vla"></a>
- **[CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning](https://arxiv.org/abs/2612.05148)**
  SGIT AI, Xi'an Jiaotong University, HIT, NWPU, Baidu, Zhejiang University of Technology · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.05148)]  
  Step-level experience retrieval for a frozen planner over a frozen VLA. 'On LIBERO-Pro and RoboTwin C2R, CARE-VLA achieves success rates of 80.3% and 61.6%, exceeding the published Harness VLA results with the corresponding Codex planners by 8.1 and 3.6 percentage points' (Harness VLA with Claude Code: 82.4% / 58.4%; π_RLinf alone 50.0% on LIBERO-Pro). On a real Franka it reaches '85.0% success, compared with 73.3% for Harness VLA and 53.3% for the fine-tuned π0.5 policy'; it 'reduces average primitive executions by 8.9%' on LIBERO-Pro episodes both methods solve.  
  <sub>**Model:** GPT-5.5 via Codex CLI (medium on LIBERO-Pro, xhigh on RoboTwin C2R and real robot) · **Below it:** frozen learned policy · **Interface:** Training-free add-on to Harness VLA: at each primitive decision boundary a read-only step-level bank (context, next primitive, outcome, before/after images) is filtered by execution context, ranked by Qwen3-Embedding-0.6B text and SigLIP2 image similarity, and up to three primitive-diverse records go into a Memory Card for the frozen planner, which picks Harness VLA primitives executed by a frozen VLA (π_RLinf on LIBERO-Pro, LingBot-VLA on RoboTwin C2R, fine-tuned π0.5 on the real robot) or analytic implementations · **Eval:** sim+real · **Judged by:** benchmark checkers; real-robot judging not described · **Trials:** LIBERO-Pro: 8 suites × 10 tasks × 10 seeds (800 episodes); RoboTwin C2R: 50 tasks × 5 seeds (250); Franka Research 3: 3 pick-and-place tasks × 20 trials per method · **Speed/cost:** retrieval core 93.2 ms per decision (decision-weighted mean over 10,553 decisions); planner latency not reported</sub>  
  ⚠️ <sub>Authors: 'Effectiveness depends on memory coverage and retrieval quality; future work will study adaptive retrieval and reliable memory updates.' The bank is built offline from reference episodes of the same tasks (non-evaluation seeds) and stays read-only, so there is no improvement during evaluation. Harness VLA baselines are copied from the Harness VLA paper rather than rerun; Harness VLA with Claude Code still scores higher on LIBERO-Pro (82.4%). Real-robot tasks are three simple pick-and-place tasks with a task-specific fine-tuned π0.5.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="pat-local-agent"></a>
- **[PAT: A Local Physical Agent That Teaches Its Own VLA](https://arxiv.org/abs/2612.04896)**
  Northeastern University, University of Georgia, Rutgers University, CUHK · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.04896)] [[Project](https://lukelin-web.github.io/pat-website/)]  
  Distills a GPT-5.5 orchestrator into local Qwen3.8-27B, then self-bootstraps π0.5 on its own successes under that orchestrator. 'PAT significantly outperforms the VLA alone by up to 21.5 pp'; on RoboLab-120 'self-bootstrapping also boosts overall agent success from 26.4% to 33.3%' (π0.5 alone 23.9%, zero-shot Qwen3.8-27B orchestrator 10.8%). On RoboVoLo PAT reaches 33.9% vs teacher GPT-5.5 36.8% and π0.5 alone 12.4%. Real robot: 'PAT significantly outperforms PAT (frozen VLA) over the three tasks together (55.0% against 33.3%)'.  
  <sub>**Model:** GPT-5.5 (teacher orchestrator), Qwen3.8-27B (distilled local orchestrator; also zero-shot success judge) · **Below it:** trained by the agent · **Interface:** VoLo Full hierarchy: a VLM orchestrator reads camera images, hands π0.5-DROID one subgoal sentence at a time, judges completion and can call grasp/place tools (segmentation, pointing, grasp generation, motion planning). Orchestrator distilled (LoRA) from 2,080 GPT-5.5 calls in 526 successful episodes into Qwen3.8-27B; π0.5 then fine-tuned on its own tool-free successful episodes under the distilled orchestrator, labelled with the orchestrator's subgoals · **Eval:** sim+real · **Judged by:** benchmark success checks (Isaac Sim, MuJoCo, SAPIEN); episode selection by simulator or zero-shot Qwen3.8-27B; real robot: human operator, systems run in random order with operator blind to which · **Trials:** RoboLab-120: 120 tasks × 3 episodes (also a 10-per-task run); eight benchmarks in three simulators; real dual-arm UR3 (right arm): 3 cube tasks × 20 episodes per system · **Speed/cost:** median orchestrator call 5.38 s (PAT) vs 7.25 s zero-shot Qwen3.8-27B on 1× L40S; GPT-5.5 API 4.99 s (RoboVoLo); Qwen3.5-9B distilled variant 1.89 s; no cloud API at collection or deployment</sub>  
  ⚠️ <sub>No dedicated limitations section. Distilled orchestrator is in-domain on four benchmarks (33 Robolab-Vague tasks used for distillation); one self-bootstrapping round per simulator; on DOMINO gains are small (13.2% π0.5 alone → 14.5%). GPT-5.5 teacher still beats PAT on RoboVoLo (36.8 vs 33.9). Orchestrator calls take ~5–6 s; real robot spends 'about a fifth waiting for the orchestrator'. Real-robot tasks are simple cube pick-and-place sequences.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast), [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="wasd"></a>
- **[WASD: Writing Agents Steer Dreams](https://arxiv.org/abs/2612.02446)**
  Georgia Tech, UC Riverside, U Toronto, U Michigan · *Paper* · 2026-12-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.02446)] [[Project](https://wasd-tasl.github.io/)]  
  Steering a WAM by editing its imagined future raises recovery success on LIBERO-Recover 'from 52.2% to 67.0%' for OpenWAM and 'from 42.7% to 61.4%' for Cosmos, matching oracle guidance (66.4%) with 'over 40 times fewer tokens than an agent harness'; editing language instead is 15.3 points worse. WASD-Tune reaches 71.8% vs 50.1% for naive post-training. On a real Franka, WASD-Zero succeeds 48/60 vs 9/60 for the WAM alone.  
  <sub>**Model:** GPT-6 (high reasoning), Gemini 3.1 Flash (real-robot image edits) · **Below it:** frozen learned policy · **Interface:** The agent reads and rewrites the world action model's imagined future frames (once before and once during execution); the WAM (OpenWAM or Cosmos) produces the actions · **Eval:** sim+real · **Judged by:** LIBERO checker (sim); real outcomes judged from final camera frames without the method label · **Trials:** LIBERO-Recover: each failure start run 10 times; real: 3 tasks × 20 trials per method · **Speed/cost:** median 7 agent calls and 164 s per episode; median 30.2k tokens per episode vs 1.30M for OpenWAM + Harness and 10.06M for GPT-as-Policy</sub>  
  ⚠️ <sub>Authors: 'guidance alone cannot compensate for missing specific execution skills'; Goal-suite failures stay hardest even with oracle guidance; the task gate is calibrated per task on a small split; 13–15% of individual outcomes flip across machines. No dedicated limitations section.</sub>  

<a id="insync"></a>
- **[InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning](https://arxiv.org/abs/2612.04415)**
  UC Berkeley, UCSF, Duke University · *Paper* · 2026-12-01 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2612.04415)] [[Project](https://InSync-robotics.github.io)] [[Code](https://github.com/InSync-robotics/InSync)] [[Data](https://huggingface.co/insync-robotics)] ![stars](https://img.shields.io/github/stars/InSync-robotics/InSync?style=flat-square&label=%E2%98%85)  
  RL post-trains a small open VLM planner over a frozen VLA/WAM using turn-level world-state consistency rewards. On RoboLab-120 vague instructions, 'InSync improves the base Qwen-3.5-4B model from 13.9% to 30.3%' on frozen π0.5 (π0.5 alone 17.8%; VoLo with Claude Opus 4.6 29.5%), and with Cosmos3-Nano-Policy 'reaches 40.8%, 12.2 points above the native 8B Cosmos3 reasoner and 6.6 points above GRPO'. The π0.5-trained planner transfers zero-shot to Cosmos3-Nano-Policy, 'from 20.6% to 35.8%'. On EB-ALFRED it reaches 83.7% (GPT-6-Astra 89.0%, GPT-5.6 78.3%).  
  <sub>**Model:** Qwen3.5-4B (RL-trained planner), Gemma-4-E4B-it (RL-trained planner, EB-ALFRED), GPT-6-Astra (reference, EB-ALFRED), GPT-5.6 (reference, EB-ALFRED) · **Below it:** frozen learned policy · **Interface:** System 2 VLM planner sees current exterior + wrist images (plus up to five previous exterior frames), outputs free-form reasoning then a language command; frozen π0.5 or Cosmos3-Nano-Policy executes action chunks, planner re-queried every 150 control steps (10 s robot time). On EB-ALFRED it emits sequences of predefined symbolic skills. Trained with GRPO plus a rule-based world-state verifier giving turn-level inconsistency penalties (training only; no privileged state at inference) · **Eval:** sim · **Judged by:** benchmark success checkers (RoboLab, LIBERO-PRO, EmbodiedBench); rule-based world-state verifier only shapes training reward · **Trials:** RoboLab-120: all 120 tasks with vague instructions, 3 trials per task (planner RL-trained on 23 of them, 97 held out); LIBERO-PRO: 40 tasks per perturbation (task, position) × 10 initial states; EB-ALFRED: 300 validation episodes · **Speed/cost:** planner queried every 150 control steps (10 s of robot time); InSync 'uses 11% fewer training FLOPs than GRPO over the same 150 steps'; reaches GRPO's best SR 'with 3.9× ... fewer training FLOPs'</sub>  
  ⚠️ <sub>Authors: 'our experiments rely on privileged simulator world states for verification during training. While similar feedback could potentially be obtained from real-world sensor observations, we have not explored this setting'; verifier covers only predefined inconsistency types; language commands are interpreted differently by different System 1 policies. Simulation only, vague-instruction RoboLab set (not the default leaderboard protocol), 3 trials per task. On LIBERO-PRO 'the SR differences between the trained planners remain small' and under task perturbation 'no planner outperforms π0.5 directly executing the perturbed instruction (24.8%)'. Zero-shot Qwen3.5-4B planner (13.9%) is below π0.5 alone (17.8%).</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="compass"></a>
- **[COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields](https://arxiv.org/abs/2611.37941)**
  Shanghai Jiao Tong University, Xiaomi Robotics · *Paper* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.37941)] [[Project](https://compass-field.github.io)]  
  'On four real-world bimanual tasks, COMPASS improves the average success rate from 6.7% to 76.7%' over the frozen base policy. With the same robot, policy and VLM, an online GPT-6 Astra agent queried at every chunk 'fails in all 60 trials on our robot, as nearly every trial hits the 20 min limit'.  
  <sub>**Model:** GPT-6 Astra (medium, Codex CLI), GPT-6.1 Sol, GPT-6 Luna, Gemini 4 Argon, Claude Opus 5.5, Qwen3.8-27B · **Below it:** frozen learned policy · **Interface:** Before execution, a GPT-6 Astra agent compiles the instruction and initial head-camera image into a stateful 'task field' (a potential over the policy's action space plus a stage/memory ledger with transition predicates); at run time the field, not the agent, checks each action chunk from a frozen visuomotor policy (XR1 or π0.5), keeps progressing chunks, corrects deviating ones and advances stages from measured feedback; no VLM queries in the control loop · **Eval:** real · **Judged by:** per-task success criteria on the real robot (trial stops at 20 min or an unrecoverable error); scorer not stated · **Trials:** 4 real bimanual tasks (two ARX X5 arms) × 15 layouts, one trial per layout; 585 real-robot trials in total including ablations · **Speed/cost:** field compiled once per layout (GPT-6 Astra 339±55 s); online-agent baseline about 25 s per query; $1.437 per compilation with GPT-6 Astra vs $17.87 per trial for the online agent</sub>  
  ⚠️ <sub>Authors: 'The field is compiled from the initial layout, so large scene changes such as a displaced object require recompilation'; perception errors can shift compiled goals; 'each task requires a policy capable of the local contact'. Policies are post-trained on task demonstrations, and the agent writes a per-task skill document after briefly exploring on the robot. The online-agent failure is attributed to latency under the 20-minute limit. One trial per layout. The frontier model never sees feedback at run time, so this sits at the edge of the list's closed-loop scope.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="dex-s0"></a>
- **[Dex-S0: A Hand-Object Interaction Controller to Map Coarse Behaviors into Fine-Grained Actions](https://arxiv.org/abs/2611.38281)**
  Amazon FAR · *Paper* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.38281)] [[Project](https://dexs0.com)]  
  A learned hand-object interaction controller turns coarse skill-plus-trajectory commands from GPT-6 Astra or Claude Opus 5.5 into dexterous multi-finger actions in closed loop. 'With GPT-6 Astra and Claude Opus 5.5, Dex-S0 raises success from 48% to 88% on pick-and-place tasks and from 3% to 63% on tasks that require high precision and tool use such as spraying and toasting.' On a real Sharpa Wave hand, 'Through Dex-S0, GPT-6 Astra succeeds in at least four of five trials on every task', while executed directly 'It succeeds once in five trials on the tomatoes and never on the two tool use tasks.'  
  <sub>**Model:** GPT-6 Astra, Claude Opus 5.5 · **Below it:** frozen learned policy · **Interface:** At each agentic step the model sees head and wrist RGB-D images, finger proprioception and a task description with advice. It answers with a skill token from a fixed set (reach, grasp, press, release, ...) and wrist poses 1 s and 2 s ahead. The interpolated 2 s trajectory seeds the denoising of Dex-S0, a flow/diffusion transformer conditioned on the skill token, cropped wrist depth and finger proprioception, trained on about 50-100 demos per skill. The robot executes the first 0.5 s and the agent is queried again. Agent-alone baseline: the model also sets finger joint angles and the trajectory runs directly · **Eval:** sim+real · **Judged by:** simulation: DexSuite environment success check at any step (episode ends when the agent says done or at the step limit); real robot: scorer not stated · **Trials:** sim: 4 DexSuite tasks x 10 zero-shot episodes per agent and condition, plus iterative in-context learning with 3 runs of up to 20 episodes per agent and condition; real: 5 tasks x 5 trials, GPT-6 Astra only, with and without Dex-S0 · **Speed/cost:** 'Each decision step takes on the order of 15 seconds'; each step executes 0.5 s of motion</sub>  
  ⚠️ <sub>Authors: 'agentic models are bottlenecked by inference latency. Each decision step takes on the order of 15 seconds, making closed-loop reactive control impractical for time-sensitive tasks'; 'The objects seen at test time are the same as those seen during training, so Dex-S0 cannot yet pick any object or use any spray bottle.' Dex-S0 is trained per skill on task-specific demonstrations (scripted-oracle rollouts in simulation, about 50 teleoperated play demos per skill on the real robot). In simulation the hand floats on a 6-DoF wrist. The agent gets task advice in its prompt. Real-robot results use 5 trials per task and GPT-6 Astra only.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="stage-vla-cap"></a>
- **[Stage by Stage: Coordinating Vision-Language-Action Policy and Code-as-Policy for Long-Horizon Manipulation](https://arxiv.org/abs/2611.35981)**
  USTC, Shanghai AI Laboratory, Shanghai Jiao Tong University, Differential Robotics · *Paper* · 2026-11-26 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.35981)] [[Code](https://github.com/embodied-manipulation/stage-robotics)] ![stars](https://img.shields.io/github/stars/embodied-manipulation/stage-robotics?style=flat-square&label=%E2%98%85)  
  'STAGE achieves 80% average success on LIBERO-PRO and 65% on RoboCasa365, outperforming the strongest non-RSI agents by 5.0 and 28.1 percentage points'; with the same VLM and VLA it improves over RPent-Hybrid 'from 54% to 80% on LIBERO-PRO and from 21.88% to 65% on RoboCasa365'.  
  <sub>**Model:** GPT-6 Astra (low), GPT-5.6 Sol (medium) · **Below it:** frozen learned policy · **Interface:** A GPT-6 Astra VLM planner defines stages (fixed instruction + completion criterion), reviews a fresh observation every 40 action steps and chooses continue / advance / recover; within a stage it interleaves a frozen VLA (RLinf π0.5 on LIBERO-PRO; XR-1 or RLDX-1 on RoboCasa365) with Code-as-Policy programs over the RPent analytic primitive library, keeping VLA context across handoffs within a stage · **Eval:** sim · **Judged by:** benchmark's native evaluator, independent of planner-declared completion · **Trials:** LIBERO-PRO: 10 tasks × 5 seeds per suite (Long Task, Long Swap); RoboCasa365: 16 tasks × 5 seeds per Composite split · **Speed/cost:** RoboCasa365 Composite Unseen: 72.74 planner requests and 30.3 min per task; 13,758 output tokens per task; no dollar cost reported</sub>  
  ⚠️ <sub>Simulation only. Authors flag a trade-off between timely planner intervention and VLM inference cost, and say remaining failures are 'driven primarily by low-level contact and grasping bottlenecks and visual disambiguation'. Gains depend on component capabilities (+5.00 points over RPent-Hybrid with GPT-5.6 Sol). Published baselines are copied with different trial counts and protocols. LIBERO-PRO covers only the two Long suites.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="x-harness"></a>
- **[Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778)**
  Google; Emory University; USC; University of Florida; University of Chicago; UC Santa Barbara; Ohio State University; UAB · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.34778)] [[Code](https://github.com/google-research/x-as-policies)] ![stars](https://img.shields.io/github/stars/google-research/x-as-policies?style=flat-square&label=%E2%98%85)  
  Seven controlled, one-factor-at-a-time studies of policy-harness design 'across eight simulation benchmarks, six VLMs, and 15 VLA/WAM checkpoints'. Frontier VLMs predict 3D gripper poses poorly, so the composed X-Harness recipe has the VLM write closed-loop code around a frozen VLA/WAM, 'lifting base policies up to +42.8 points across memory, reasoning, and domain shifts' (VLABench π0.5 25.5 → 68.3 with Opus 5.5); LIBERO-PRO pooled 58.6 → 95.4 (Opus 5.5 over π0.5).  
  <sub>**Model:** Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, Gemini 4 Argon, Gemini 3.8 Flash, Gemini 3.5 Flash-Lite · **Below it:** frozen learned policy · **Interface:** VLM writes closed-loop Python policy code on training episodes, evolved over up to 8 gated rounds and then frozen; code calls perception tools, motion primitives and a frozen VLA/WAM via language sub-goals; at test time the VLM is called never (Offline), on failure triggers (Semi-online) or per sub-goal (Full-online) · **Eval:** sim+real · **Judged by:** each benchmark's own success check (sim); real: replay on held-out recordings plus live chunk checks · **Trials:** over 470,000 rollouts across eight simulation benchmarks; at least 20 test episodes per cell · **Speed/cost:** Offline code runs at native control rate (16.7–25 Hz) vs 0.5–10 Hz for in-loop VLM designs; '$95.6K in logged VLM API list-price spend' for the study; evolution needs '350k–440k tokens, and 1.1–1.5 GPU-hours per task'</sub>  
  ⚠️ <sub>No dedicated limitations section. Training-time failure reports can include simulator diagnostics (ground-truth poses, oracle masks), never at test time and not on RoboDojo. Code is evolved per task on 5–40 training episodes, so this is not zero-shot. Baselines were rerun by the authors and sometimes differ from official leaderboards. Real-robot validation is mostly replay of held-out recordings, with no physical success table.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques), [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="next-manip"></a>
- **[Next-Manip: On-Demand Agent-Policy Collaboration for Robotic Manipulation](https://arxiv.org/abs/2611.32533)**
  HKUST (Guangzhou); Tencent; NTU; HKUST · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32533)]  
  Decouples when to call the frontier agent from the agent itself. On 12 RoboDojo tasks 'Next-Manip achieves 59.58% success and a Score of 67.88', above published standalone Astra (14.83%) and Simate (38.56%) and leaderboard leader Q0-Preview (53.50%); RMBench 94.4% vs 67.9% for EventVLA and 64.4% for local Astra. Real world: 'raising the average success rate from 28.75% to 77.50%' over policy-only π0.5.  
  <sub>**Model:** GPT-6 Astra (medium), GPT-6 Luna (Decisions API, classifier) · **Below it:** frozen learned policy · **Interface:** A lightweight GPT-6 Luna classifier (Agent Invocation Controller) allocates each action chunk to either GPT-6 Astra acting directly or a learned policy (Simate VLA on RoboDojo, EventVLA on RMBench, fine-tuned π0.5 on the real arm); both execute the first ten actions per chunk; compact task references from demonstrations guide both · **Eval:** sim+real · **Judged by:** benchmark native success criteria (sim); real: recorded operator labels · **Trials:** RoboDojo: 12 representative tasks × 20 trials; RMBench: 9 tasks × 20 trials; real xArm7: 4 tasks × 20 trials · **Speed/cost:** 28.80 Astra calls per episode on RoboDojo, '62.5% fewer than the 76.72' with Astra alone; Luna classifier input cost below 1% of Astra's</sub>  
  ⚠️ <sub>Authors: 'Next-Manip adopts frozen models as executors, and its performance is therefore constrained by their capabilities.' RoboDojo uses a 12-task subset chosen by Astra leaderboard strata; locally reproduced baselines and ablations use 5 trials per task while Next-Manip uses 20; leaderboard baselines were not re-run. Real-world policy is fine-tuned per task on 50 demonstrations.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="atomic-policy"></a>
- **[Atomic Policy: Composing Atomic Manipulation Skills with Agentic Reasoning](https://arxiv.org/abs/2611.32813)**
  Purdue University · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32813)] [[Project](https://aaronzkd.github.io/atomic-policy/)]  
  Composes learned atomic skills under VLM planning and checking. Replanning matters on dependent phases: on simulated Tabletop success 'falls from 64.0% to 17.8% without replanning'. On real OOD Crossword 'both end-to-end baselines obtain zero task score, while Atomic + MolmoBot and Atomic + π0.5 reach 72.5 and 60.0'. In a controlled comparison with zero-shot gpt-6-astra emitting end-effector displacements, 'Direct control reaches 98.0% success on Push 5 Blocks, compared with 86.3% for Atomic Policy, whereas Atomic Policy reaches 60.0% success ... on Tabletop, compared with 52.0%'.  
  <sub>**Model:** gpt-6-astra, gemini-3.8-flash, claude-opus-5.5, gemini-2.5-flash, Qwen3-VL-235B · **Below it:** frozen learned policy · **Interface:** A VLM estimates symbolic state and goal, a PDDL solver builds a skill plan, and an agentic harness steers each learned phase skill (diffusion policy, MolmoBot or π0.5) with language and MolmoPoint visual points; a separate VLM checker verifies each phase and triggers replanning · **Eval:** sim+real · **Judged by:** benchmark success checks (sim); real: task score from completed grasp/place steps (scorer not stated) · **Trials:** sim: 50 seeded episodes (direct-control comparison), 200 rollouts per configuration on MolmoSpaces; real Franka Panda: 3 tasks × 20 trials (10 ID, 10 OOD) per method · **Speed/cost:** real: checker queried every 128 control steps; authors note VLM and pointing inference 'adds latency'</sub>  
  ⚠️ <sub>Authors: 'The phase set, PDDL domain, and checker prompts are specified manually for each task family, and demonstrations require phase and point annotations. Execution depends on the accuracy of the VLM and pointing model, whose inference also adds latency.' Real-robot results are 10 trials per task and condition. Planner/checker VLM differs by task (gemini-3.8-flash on Push 5 Blocks and MolmoSpaces, gpt-6-astra on Tabletop and real robot).</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="boundary-aware-policy"></a>
- **[Boundary-Aware Policy Learning for Agent-Orchestrated Robot Manipulation](https://arxiv.org/abs/2611.32238)**
  University of Electronic Science and Technology of China; Shanghai AI Laboratory; Tongji University; Shanghai Innovation Institute · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32238)] [[Project](https://kaipengfang.github.io/bapl-agentic-manip)]  
  Makes the policy's handoff boundary wide and explicit so the agent hands over only contact segments. Versus Harness VLA, the system is '26.4 percentage points higher on RoboTwin 2.0 under the official randomized configuration (C2R)' (98.4% vs 72.0%) and '28.4 percentage points higher on average on RoboDojo' (69.2% vs 40.8%). Swapping the agent with the policy fixed: 'the four other language models reach 67.7% to 85.0% without retraining the policy, compared with 98.7% for Claude Opus 5.5'.  
  <sub>**Model:** Claude Opus 5.5, GPT-6.1 Sol, GPT-6 Astra, Kimi K3.1 Pro, DeepSeek-V4.1-Flash, GPT-6.1 Terra (data collection) · **Below it:** frozen learned policy · **Interface:** Claude Opus 5.5 (high effort) acts only through registered tools (images, SAM 3 segmentation, pixel-to-world, motion-planner end-effector moves, gripper) and hands over to a π0.5 policy trained only on contact segments from diverse start poses, following a short handoff protocol that describes the policy's boundary; the policy is later retrained on curated successful system rollouts · **Eval:** sim+real · **Judged by:** benchmark success checks (RoboTwin 2.0, RoboDojo official implementation); real: single qualitative episode · **Trials:** RoboTwin 2.0: 50 tasks × 10 episodes per setting; RoboDojo: 26 Gen/Mem/Open tasks × 10 episodes · **Speed/cost:** agent-direct trials take a median 18.2 min (RoboTwin 2.0) and 32.8 min (RoboDojo), with LLM inference 93.0% and 86.5% of total time; self-improvement cuts time per episode by 37.5% on average; $1.53 per episode for Claude Opus 5.5 (high) on the 30-task subset; self-improvement cuts API cost by 41.3%; collecting the self-improvement data cost about $1,013</sub>  
  ⚠️ <sub>Authors: data curation discards suboptimal rollout segments, and 'the handoff protocol describes the boundary only by rules'. Real-robot deployment is a single qualitative episode ('we leave a quantitative evaluation on real robots to future work'). RoboDojo results exclude the long-horizon and precision subsets; RoboDojo needed a hand-written scripted expert to collect contact-segment data. Tasks are explored before evaluation and notes merged into a frozen memory.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="skillharness"></a>
- **[SkillHarness: Execution-Aware Coordination with Plug-and-Play Skills for Long-Horizon Traversal](https://arxiv.org/abs/2611.32186)**
  Fudan University; Lenovo Group Limited; Nanyang Technological University; Shanghai Jiao Tong University · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32186)]  
  An LLM-guided harness picks and admits learned locomotion skills for multi-terrain traversal. In Isaac Sim the harness check gives '90% (45/50), compared with 24% (12/50) without Harness'; on the physical robot with refined rules 'the robot completed all ten trials at every N', versus 5/10, 1/10, 0/10 and 0/10 without the harness. SkillHarness completed all ten trials in each of eight route conditions where MGDP and REAL fell to 20–60% at K=5.  
  <sub>**Model:** DeepSeek V4.1 Flash (non-thinking), Gemma 4 E2B (local monitor) · **Below it:** frozen learned policy · **Interface:** Event-triggered harness: a local Gemma 4 E2B monitor triggers asynchronous DeepSeek V4.1 Flash planning, which proposes navigation and locomotion-skill switches; proposals pass geometric feasibility and execution-phase admission checks before a library of perceptive-RL locomotion skills executes them · **Eval:** sim+real · **Judged by:** route success criteria (clear all obstacles in order, permitted contacts only, stop within tolerance before deadline); scorer not stated · **Trials:** physical robot: 8 route conditions × 10 trials; ablation N=2–5 terrain types × 10 trials per setting; Isaac Sim ablation: 50 trials per setting · **Speed/cost:** Gemma monitor median 1.289 s per classification; estimated US$0.00234 per planning request (10,000 input / 100 output tokens) vs US$0.021 for GPT-6.1 Sol</sub>  
  ⚠️ <sub>No dedicated limitations section. The MGDP and REAL baselines run in MX simulation while SkillHarness runs on the physical robot, and the authors note the structured and unstructured routes were not matched in difficulty. Harness rules were refined from the five failed simulation trials before the physical tests. Robot platform is not named in the text.</sub>  

<a id="roboharness-zero"></a>
- **[Body and Soul: Decoupling Robotic Brain and Policy with RoboHarness-Zero](https://arxiv.org/abs/2611.30550)**
  Polyadic Research Group; CUHK-Shenzhen; HKUST; NVIDIA; Xiaohongshu · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30550)] [[Project](https://odessey159.github.io/roboharness-zero/)] [[Code](https://github.com/polyadic-research/roboharness0)] ![stars](https://img.shields.io/github/stars/polyadic-research/roboharness0?style=flat-square&label=%E2%98%85)  
  A task-agnostic VLM supervision harness around frozen VLAs. 'On 200 RoboCasa365 scenes, RoboHarness-Zero with GPT-6 Astra raises the success rate of frozen Xiaomi-Robotics-1 from 57.5% to 70.5% and preserves 90.4% of its standalone successes (104/115) while rescuing 37 of 85 failures' (GPT-6.1 Sol: 63.0%; a no-VLM reissue control: 56.5%). On a 50-scene subset the same rules 'add 8 to 10 percentage points to each of four other frozen policies'.  
  <sub>**Model:** GPT-6 Astra, GPT-6.1 Sol · **Below it:** frozen learned policy · **Interface:** Frozen VLA controls by default; at checkpoints the VLM sees camera views and robot state, judges progress, rewrites the instruction on stalls and, as a fallback, runs short generated code over generic motion primitives before handing back; fixed supervision rules with a thin per-policy adapter and auto-profiled skill configuration · **Eval:** sim · **Judged by:** RoboCasa365 environment success predicate · **Trials:** Xiaomi-Robotics-1: 200 paired scenes; four other policies: 50-scene shared subset · **Speed/cost:** average 71 VLM requests per episode; 'waiting for responses consumes 87% of episode wall time'</sub>  
  ⚠️ <sub>Authors: 'We developed the harness with Xiaomi, so the higher rescue rate on Xiaomi could reflect either Xiaomi's capabilities or design choices informed by that policy'; transfer evidence is '50 simulated scenes per new policy and one competing harness'; 'Recovery remains a bottleneck'. Development episodes cover 47 of 50 tasks and 10 eval scenes match development scenes. Simulation only.</sub>  

<a id="agent-on-guard"></a>
- **[Agent on Guard: Self-Improving Runtime Intervention for Robust Robotic Manipulation](https://arxiv.org/abs/2611.30101)**
  USTC; LeapWing AI; MBZUAI; Institute of Automation, CAS · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30101)]  
  A programming agent decides when to intervene on a frozen robot policy and when to hand back. 'On RoboDojo-Sim, AoG achieves a success rate of 50.57% and a task score of 57.26, exceeding the strongest evaluated baseline by 11.22 percentage points and 10.68 points' (frozen VPP2 alone 32.26%; GPT-6 Astra agent alone 22.48%), and 'reduces end-to-end episode latency by 80.4% and online token consumption by 85.1% relative to the GPT-6 Astra agent'. RoboCasa365: Xiaomi-Robotics-1 57.4% → 69.6%.  
  <sub>**Model:** GPT-6 Astra, GPT-6.1 Sol · **Below it:** frozen learned policy · **Interface:** GPT-6 Astra (xhigh) watches a frozen policy (VPP2 WAM on RoboDojo-Sim, Xiaomi-Robotics-1 on RoboCasa365, fine-tuned π0.5 on the real robot) on a shared physical clock, takes over with Python recovery programs and hands back; over 5 self-improvement rounds it revises intervention rules, recovery programs and handover conditions; both models stay frozen · **Eval:** sim+real · **Judged by:** benchmark success criteria and Score (RoboDojo-Sim, RoboCasa365); real: full task completion without human intervention (judge not named) · **Trials:** RoboDojo-Sim: 42 tasks × 50 episodes; RoboCasa365: 50 tasks × 50; real AgileX PiPER: 3 tasks × 20 trials · **Speed/cost:** 20.2 min end-to-end per episode vs 103.0 for the GPT-6 Astra agent (dev set); 1.204M online tokens per episode vs 8.096M for the GPT-6 Astra agent, excluding self-improvement cost</sub>  
  ⚠️ <sub>No limitations section; labelled a LeapWing AI technical report. 'The initial harness underperforms the standalone policy' before self-improvement. The harness is evolved per benchmark and policy–agent pair; whether self-improvement episodes are disjoint from test scenes is not stated. The GPT-6 Astra baseline matches Zhang et al.'s published run exactly (likely copied, not stated). The world keeps running while the agent reasons; no privileged simulator state.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="jil-wam-calibration"></a>
- **[Calibrating World Action Models: From Adaptive System 2 Takeover to Self-Evolution](https://arxiv.org/abs/2611.30188)**
  Central South University; ACE Robotics; University of Sydney; UC San Diego · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30188)]  
  Calls the frontier agent only when the WAM's calibrated confidence drops. At a 30% agent-call budget on RoboTwin 2.0 JiL lifts Fast-WAM from 39.8% to 74.5% ('cutting Fast-WAM failures on RoboTwin 2.0 by 57.6% ... vs. 16.3% for random calls'), against 88.4% for the GPT-6 Astra agent in full control; on Kairos it reaches 89.8%, 'surpassing even the 100% pure GPT-6-Astra agent'. Distilled standalone WAMs gain '+13.1% to +24.7% with zero agent calls'. Real world: JiL System 1 & 2 82.0% and 86.0% vs base WAM 44.0% and 50.7% and full Astra 89.3%.  
  <sub>**Model:** GPT-6 Astra · **Below it:** frozen learned policy · **Interface:** A judgment token on a frozen world action model (Fast-WAM, LingBot-VA, Kairos) predicts chunk success; below threshold, a GPT-6-Astra-based RGB-D agent takes over and executes modular actions (grasp, re-grasp, place, sweep) from the live state, handing back when confidence recovers; successful takeovers are distilled into a repair WAM that runs with zero agent calls · **Eval:** sim+real · **Judged by:** benchmark success checks (RoboTwin 2.0, LIBERO-Plus); real-world scorer not stated · **Trials:** RoboTwin 2.0 full (50 tasks, Clean and Random) and LIBERO-Plus full; real AgileX Piper: 3 tasks × 50 trials per method · **Speed/cost:** judgment token 1.6 ms per chunk; mean episode time 31.4 s (JiL System 1 & 2) vs 94.6 s for full GPT-6 Astra and 16.8 s for the base WAM (RoboTwin 2.0, Fast-WAM)</sub>  
  ⚠️ <sub>No dedicated limitations section. All two-system baselines share the same base WAM, agent and 30% chunk-level budget, but the GPT-6 Astra agent's tool stack is described only briefly (RGB-D 3D pose estimation plus modular manipulation actions). Real-world evaluation uses three tasks on one arm; who scored success is not stated.</sub>  
  <sub>↪ also in: [The Incumbent: Dual-System VLAs](#dual-system), [Making It Fast & Cheap](#fast)</sub>

<a id="mfm-vla"></a>
- **[Ground, Guide, Act: Improving VLA Spatial Generalization with Multimodal Foundation Models](https://arxiv.org/abs/2611.31452)**
  University of Science and Technology of China · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31452)] [[Project](https://tom-zgt.github.io/MFM-VLA)]  
  'Across LIBERO-PRO, ALOHA-Sim-PRO, RoboCasa365, and real-world chemistry tasks, MFM-VLA improves success rates by 14.9, 74.0, 3.6, and 30.9 percentage points, respectively, over the corresponding base VLA' (LIBERO-PRO π0.5 54.9% to 69.8%). Zero-shot GPT-6 Astra control reaches only 3.5% on matched LIBERO-PRO episodes.  
  <sub>**Model:** GPT-6 Astra · **Below it:** jointly trained · **Interface:** GPT-6 Astra, queried sparsely, provides target grounding, two-view 3D estimates and grasp verification; analytic controllers execute free-space motion; a fine-tuned VLA (π0.5 / π0) keeps fine-grained manipulation; a calibrated router chooses direct VLA or MFM-assisted execution · **Eval:** sim+real · **Judged by:** benchmark environments in sim; real-world judge not stated · **Trials:** LIBERO-PRO 8,000 episodes (50 inits per task); ALOHA-Sim-PRO 50 episodes per condition; RoboCasa365 2,500 episodes; real: 11 glassware tasks × 20 trials per setting</sub>  
  ⚠️ <sub>Router needs calibration data; RoboCasa365 Composite-Unseen stays at 2.4%; requires calibrated RGB cameras; relies on a proprietary MFM (GroundingDINO in its place drops assisted success from 73.6% to 16.4%). The VLA is fine-tuned with dense geometric captions and recovery data.</sub>  

<a id="waddle-1"></a>
- **[Waddle-1: a robot-use agent that directs local lower-level policies](https://waddlelabs.ai/research/introducing-waddle)**
  Waddle Labs · *Project* · 2026-11-20 · `💬 post only`  
  [[Project](https://waddlelabs.ai/research/introducing-waddle)] [[Data](https://robocurve.org/)]  
  Announced on X as Waddle Labs' first robot-use agent, controlling bimanual robots zero-shot on unseen tasks. Robocurve measures it at 81.4% on RoboDojo-RC Tier 1, the top score, ahead of GPT-6.2 Astra (65.7%) and the Dream-1 world action model (59.5%). A System 2 over System 1 design: 'agents that combine the capability of reasoning models and the efficiency of reactive policies'.  
  <sub>**Model:** a set of cloud LLMs (not named) · **Below it:** frozen learned policy · **Interface:** Cloud LLMs decompose the goal, write control code and call lower-level policies that run locally on the robot; skills go into a shared library · **Eval:** real · **Judged by:** Robocurve human grader (not blinded) · **Trials:** 120 attempts (RoboDojo-RC Tier 1) · **Speed/cost:** 7.4 min per attempt (Robocurve); $2.46 per attempt at a planned $20/hr</sub>  
  ⚠️ <sub>Robocurve: a 'full system' with 'one chat per task, a 10-minute limit and no call cap', while single LLMs get 40 model calls, so not like-for-like. LLMs and the lower-level policy type are not disclosed; no paper. Preview API by request.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="trip-tripwire"></a>
- **[Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance](https://arxiv.org/abs/2611.27182)**
  University of Massachusetts Amherst · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27182)]  
  Event-driven harness where the agent writes its own interrupt programs while a pretrained policy runs. On RoboHD (168 RoboCasa365 scenes with a reactive human avatar), with Xiaomi-Robotics-1 'TRIP halves the rate of human contact with the strongest policy, raising safety from 61.3% to 81.3%, without sacrificing task success (38.7% vs. 31.0%)' versus a turn-based harness with the same agent. Real robot (xArm 7, π0.5): 'TRIP succeeds in 25 of 40 trials across two disturbance conditions … compared with 5 of 40 for the turn-based harness and 1 of 40 for the policy alone.'  
  <sub>**Model:** GPT-6.1-sol, GPT-6 Astra, Claude Opus 5.5, Qwen3.5-9B (tripwire VLM) · **Below it:** frozen learned policy · **Interface:** The agent calls a frozen VLA/WAM (or direct base/arm/gripper commands) and attaches a 'tripwire': a sandboxed, stateful Python monitor run every control step that can query a compact VLM (Qwen3.5-9B) plus depth and timers, and halts the call and wakes the agent with a reason when it fires · **Eval:** sim+real · **Judged by:** RoboCasa365 task check + geometric capsule-box human-contact check (sim); task outcome with no contact with the person (real) · **Trials:** sim: 168 RoboHD scenes x 1 episode per method/policy (+ same scenes without person); real: 2 tasks x 10 setups x 3 conditions per method · **Speed/cost:** real robot: tripwire check 0.24 s avg vs agent turn 4.3 s avg; sim pauses physics, ~12 min wall-clock per 1.5 min robot time; '$0.2–0.3 in API calls' per TRIP episode with GPT-6.1-sol; spend cap $0.40/episode</sub>  
  ⚠️ <sub>Authors: 'The person is simulated: an avatar that plays motion-capture clips under a scripted controller, with no collision body.' 'The physics pauses while the agent and the tripwire’s VLM compute, so the robot’s time excludes their latency.' 'Due to high (10×) API costs, only Xiaomi-Robotics is tested with the current state-of-the-art agentic model, GPT-6 Astra.' Real-robot disturber is one of the authors; base policies are single-task π0.5 trained on 100 demos each. Claude Opus 5.5 (40-scene supplement) touched the person in 17/40 vs 9/40 for GPT-6.1-sol.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="reasoning-on-call"></a>
- **[Reasoning on Call: Efficient Agentic Robot Control for Long-Horizon Robot Manipulation](https://arxiv.org/abs/2611.26341)**
  Wuhan University / Zhongguancun Academy / Samsung · *Paper* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.26341)]  
  Event-triggered frontier-agent intervention over a world-action-model policy. On RMBench, 99.6% average success vs 75.6% for GPT-as-Policy and 71.9% for Direct Control, using 65.3% fewer tokens than GPT-as-Policy; 98.1% vs 83.0% for MemoryWAM, the strongest policy-only baseline. Real robot: 73.3% vs 30.0% for the policy alone.  
  <sub>**Model:** GPT-6.1 Sol (xhigh), FastWAM (low-level) · **Below it:** frozen learned policy · **Interface:** A trained task-state monitor triggers the agent only on events; the agent approves a prefix of the FastWAM action chunk, makes local EEF/gripper corrections, takes over directly, or revises the next subtask · **Eval:** sim+real · **Trials:** RMBench 9 tasks (30 trials/task vs agents, 100 vs policies); real SO-ARM101: 3 tasks × 10 trials · **Speed/cost:** monitor 2.77 Hz overall; 288.3 tokens/episode vs 830.3 (GPT-as-Policy) and 1845.1 (Direct Control) on RMBench</sub>  
  ⚠️ <sub>Authors: failures are mostly difficult grasps that agent intervention can't rescue, 'highlighting agent capability as a remaining bottleneck'. Agent baselines use GPT-6 Astra while RoC uses GPT-6.1 Sol. The agent model on the real robot is not stated.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="a2-vla"></a>
- **[A$^2$-VLA: Adapting Vision-Language-Action Policies to New Tools through Agentic Affordance Discovery](https://arxiv.org/abs/2611.25656)**
  Shanghai Jiao Tong University · *Paper* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.25656)]  
  'Our method achieves 86.1% success in simulated cross-tool trajectory retargeting based on affordances. On three real-robot tool-use tasks, A$^2$-VLA improves task success by 30.7 percentage points over $\pi_{0.5}$.' On unseen tools, real-robot mean success is 35.3% for A²-VLA, 25.0% for GPT-6 Astra controlling the wrist end-effector directly (Agent-Only), 4.7% for π0.5 and 47.3% for a Human Oracle.  
  <sub>**Model:** GPT-6 Astra · **Below it:** jointly trained · **Interface:** A GPT-6 Astra agent reconstructs the scene and each new tool in simulation, writes and refines affordance-extraction skills (kept in a reusable library) through simulated retargeting tests, and passes encoded functional-region features as conditioning to a fine-tuned π0.5 VLA, which executes on the real robot · **Eval:** sim+real · **Judged by:** task-specific success criteria (simulated retargeting checks; real-robot judge not stated) · **Trials:** sim: 80 / 60 / 80 episodes per task; real: 3 tool-use tasks, 50 episodes per task for VLA methods and 20 for GPT-6 Astra direct control (Agent-Only)</sub>  
  ⚠️ <sub>Authors: 'Our method is currently limited to tool-transfer problems that can be addressed effectively through retargeting', and 'the VLA may fail to follow correct affordance guidance, leading to task failure.' Agent-Only gets 20 real episodes per task versus 50 for VLA methods. The abstract's 30.7-point gain does not match Table 3's unseen-tool means (35.3 vs 4.7). No latency, cost or code reported.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="interactvla"></a>
- **[InteractVLA: Turning VLAs into Interactive Tools for Agentic Robotic Manipulation](https://arxiv.org/abs/2611.22584)**
  — · *Paper* · 2026-11-17 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.22584)] [[Project](https://lingwupro.github.io/InteractVLA/)]  
  Instead of treating the VLA as an opaque language-only primitive, makes System 1 geometrically steerable and inspectable by the agent. Reports 99.4% LIBERO-Plus, 48.62% RoboDojo, and 89.4% RoboCasa365, with recursive self-improvement.  
  <sub>**Model:** vision-language agent · **Below it:** frozen learned policy · **Interface:** Two-way geometric interface: agent-specified EEF targets steer a flow-based VLA via test-time gradient guidance; generated action chunks and reprojections are shown back to the agent · **Eval:** sim · **Judged by:** benchmark checkers</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="atlas"></a>
- **[ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video](https://arxiv.org/abs/2611.39194)**
  UC Berkeley · NVIDIA · HKU · Stanford · *Project* · 2026-11-13 · `📝 preprint` · 🏷️ Best Demo, CoRL 2026 Agentic Robotics Workshop  
  [[Paper](https://arxiv.org/abs/2611.39194)] [[Project](https://atlas-humanoid.github.io/)]  
  Humanoid whole-body tasks from one human video, no robot demos or task-specific sim training. Real trash pickup goes from 0% to 88% (last 8 attempts) within 38 attempts. In Isaac Lab, online model-based RL reaches 83% apple lift vs 58% bias estimator / 13% model-free RL / 4% no learner. The arXiv report (2611.39194) names Claude Opus 5.5 as the agent: 'On real-robot floor picks of three objects, online correction raises success from 25% to 63%', and on SIMPLE one human video serves three tasks at 29, 28 and 30 of 30 episodes.  
  <sub>**Model:** Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, GPT-6.2 Astra, Qwen3-VL-32B · **Below it:** frozen learned policy · **Interface:** Agent writes a task spec once from 1 human video + 1 prompt; harness edits the end-effector reach; frozen ScaleBFM whole-body tracker (System 0) follows the edited motion; a fast learner adds a residual · **Eval:** sim+real · **Judged by:** authors · **Trials:** 38 real attempts (trash pickup)</sub>  
  ⚠️ <sub>Authors: 'The learned dynamics model is specific to one task step and session, so it does not yet scale across tasks' and 'Grounding from phrases and depth is also not yet precise enough for fine-grained interactions'. SIMPLE baseline scores are copied from the SIMPLE paper, not rerun. Real-robot sessions 'differ in contact and target calibration', so 'these runs compare deployed configurations'. The robot judges its own attempts for retries (Qwen3-VL-4B judge). The agent answers once per task and is not in the per-step loop. The venue comes from the project page; the arXiv comment names none.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="harnesspai"></a>
- **[HarnessPAI: An Evolving Harness for Physical AI](https://arxiv.org/abs/2609.29166)**
  — · *Paper* · 2026-09-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.29166)] [[Project](https://darwin-agent.github.io/HarnessPAI/)]  
  Argues that the action-model training recipe erodes perception and reasoning. Works across arms, household robots, a robot vacuum, and a legged agent. The converged programs also become cheap expert data for fine-tuning VLAs and WAMs.  
  <sub>**Below it:** frozen learned policy · **Interface:** Code as the evolvable interface that organizes underlying action primitives: open-loop program within a rollout, closed-loop evolution across rollouts · **Eval:** sim+real</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="hugo"></a>
- **[HuGo: LLMs as Whole-Body Policy Code Designers for Humanoid Loco-Manipulation](https://arxiv.org/abs/2609.30594)**
  UC Berkeley · *Paper* · 2026-09-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.30594)] [[Project](https://iconlab.negarmehr.com/HuGo/)]  
  An LLM writes the high-level policy as code on top of a frozen whole-body controller for a Unitree G1, with no rewards or demonstrations, and refines it from its own rollouts. Best-of-N selection lifts the mean success rate across five tasks and two low-level policies 'from 43.9% to 79.1% from N=1 to N=10'. The best policies transfer zero-shot to hardware at 93.3% (PBT) and 66.7% (LBX), and refinement on hardware raises the worst-transferring policy from 20% to 90%.  
  <sub>**Model:** gpt-5.4 · **Below it:** frozen learned policy · **Interface:** The LLM writes closed-loop high-level policy code that reads numeric observations every timestep and outputs commands to a frozen whole-body tracking policy (rl_isaac at 50 Hz, sonic at 10 Hz); it refines the code from rollout trajectories and video frames · **Eval:** sim+real · **Judged by:** simulator task checks; hardware trials on a Unitree G1 · **Trials:** 100 held-out initial states per task in sim; 15 hardware trials per policy; 10 trials per hardware refinement candidate · **Speed/cost:** code runs at the controller rate; obtaining a policy takes a few hours, mostly simulated rollouts; ≈$1.1 per generated and refined policy, ≈$11 for best-of-10</sub>  
  ⚠️ <sub>Single generated policies vary widely, so best-of-10 selection is needed. The LLM misdiagnoses contact failures on the box-lifting task without a geometry hint. Observations are numeric state (motion capture on hardware), not images. Neither low-level policy maintains grasp force.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="emerge-policy"></a>
- **[EMERGE-Policy: A Robot Mind Emerges Beyond a Single Policy](https://arxiv.org/abs/2608.29896)**
  — · *Paper* · 2026-08-30 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2608.29896)] [[Project](https://emerge-policy.github.io/EMERGE-Policy/)] [[Code](https://github.com/EMERGE-Policy/EMERGE-Policy)] ![stars](https://img.shields.io/github/stars/EMERGE-Policy/EMERGE-Policy?style=flat-square&label=%E2%98%85)  
  Treats models, including action models, as skills called inside a multi-agent orchestration, with verification and branch-stack recovery. No additional fine-tuning.  
  <sub>**Below it:** frozen learned policy · **Interface:** Graph of a main agent plus sub-agents (perception, monitoring, verification, memory); heterogeneous model backends exposed as Operational / Imagination / Evaluation skills · **Eval:** sim+real</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="gemini-robotics-2"></a>
- **[Gemini Robotics 2 brings whole-body intelligence to robots](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)**
  Google DeepMind · *Blog* · 2026-07-30 · `💬 post only`  
  [[Post](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/)]  
  Whole-body humanoid control. Reported success includes 74.2% general pick-and-place and 89.6% precise insertion on Franka Duo, and 36–92% on multi-finger tasks, which the page says 'remains challenging'. On-Device 2 adapts to new bi-arms with fewer than 200 examples.  
  <sub>**Model:** Gemini Robotics ER 2, Gemini Robotics 2 (VLA), Gemini Robotics On-Device 2 · **Below it:** jointly trained · **Interface:** ER 2 plans, monitors, and coordinates; the VLA emits motor commands; an on-device VLA runs locally · **Eval:** real</sub>  
  ⚠️ <sub>Vendor blog; numbers not independently reproduced.</sub>  
  <sub>↪ also in: [The Incumbent: Dual-System VLAs](#dual-system)</sub>

<a id="harness-vla"></a>
- **[Harness VLA: Steering Frozen VLAs into Reliable Manipulation Primitives via Memory-Guided Agents](https://arxiv.org/abs/2607.08448)**
  — · *Paper* · 2026-07-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2607.08448)] [[Project](https://harnessvla.github.io/)]  
  Keeps a learned System 1 only for the local contact-rich phases and lifts everything else to the planner. +38.6 pp on LIBERO-Pro and +25.4 pp on RoboCasa365 over the strongest baselines; 58.4% on RoboTwin C2R; real dual-Franka demos.  
  <sub>**Model:** LLM coding agent · **Below it:** frozen learned policy · **Interface:** Frozen VLA exposed as a retryable contact-rich primitive, plus analytic primitives for grounding, staging, transport, and release · **Eval:** sim+real · **Judged by:** benchmark checkers</sub>  
  ⚠️ <sub>AMP1 notes that orchestration methods like this are capped by the reliability of the VLA they delegate to.</sub>  

<a id="novaplan"></a>
- **[NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119)**
  Robotics and AI Institute · CMU · Brown · UPenn · UIUC · Harvard · *Paper* · 2026-02-23 · `📄 peer-reviewed` · 🏷️ CoRL 2026  
  [[Paper](https://arxiv.org/abs/2602.20119)] [[Project](https://nova-plan.github.io/)]  
  Zero-shot, no task-specific training or demos, on a Franka Research 3. In Block Stacking NovaPlan 'succeeds in seven out of ten trials'; FMB assembly is shown as a qualitative boundary case.  
  <sub>**Model:** GPT-5.2 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** GPT-5.2 decomposes the task, picks among candidate Wan2.2 / Veo3.1 video rollouts, verifies execution and proposes recovery (incl. fingertip poking); object flow or human-hand flow from the chosen video becomes robot trajectories · **Eval:** real · **Judged by:** human · **Trials:** 10 per task · **Speed/cost:** about 40 s per macro-action planning; about 90 s per macro-action including execution</sub>  
  ⚠️ <sub>Authors: tabletop rigid objects, single fixed camera, 10 trials per task; video models often fail to generate corrections; 'we give no formal safety guarantee and would not deploy NovaPlan unsupervised'.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="gemini-robotics-1-5"></a>
- **[Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342)**
  Google DeepMind · *Paper* · 2025-10-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2510.03342)] [[Post](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world/)]  
  ER 1.5 as orchestrator cuts planning failures from 25.5% (generic Gemini 2.5 Flash orchestrator) to 9%. The VLA writes language thinking traces before acting.  
  <sub>**Model:** Gemini Robotics-ER 1.5 (orchestrator), Gemini Robotics 1.5 (VLA) · **Below it:** jointly trained · **Interface:** ER model sends step-level natural-language instructions to a 'thinking' VLA · **Eval:** real</sub>  
  ⚠️ <sub>Vendor evaluation.</sub>  
  <sub>↪ also in: [The Incumbent: Dual-System VLAs](#dual-system)</sub>

**Cross-listed here:**

- ↪ **[AgentMimic](#agentmimic)**: AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[R²SI](#r2si)**: R$^2$SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboVerify](#roboverify)**: RoboVerify: A Self-Verification Framework for Agentic Robotics <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[RA-RT](#ra-rt)**: RA-RT: Robot Agents in Real Time via Learned Asynchronous Skill Scheduling <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Harness²](#harness-squared)**: Harness$^2$: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[WB-RSI](#wb-rsi)**: WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboMite](#robomite)**: RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RoboEvo²](#roboevo2)**: RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[AA-Robotics-Sim](#aa-robotics-sim)**: Can language models drive a humanoid robot? Introducing AA-Robotics-Sim v0.1 <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Paper context for LLM quadruped navigation](#paper-context-quadruped)**: Does Research-Paper Context Improve LLM-Generated Quadruped Navigation? An Exploratory Simulation Study <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[ReWeave](#reweave)**: ReWeave: Emergent Physical Task Topologies for Embodied Harness Optimization and Cross-Task Meta-Distillation <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[EvoTER](#evoter)**: EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[H2E](#h2e)**: What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[GR00T 2 (Agentic)](#gr00t-2-agentic)**: GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation <sub>(listed under [The Incumbent: Dual-System VLAs](#dual-system))</sub>
- ↪ **[SO-101 Bench](#so101-bench)**: SO-101 Bench: Accessible Spatial Manipulation <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Astranomy](#astranomy)**: Astranomy: An Empirical Study of GPT-6 Astra as a Native Robot Policy <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[LADDER](#ladder)**: LADDER: A Long-Horizon Robot Manipulation Benchmark <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[DualManip](#dualmanip)**: DualManip: Agentic Dynamic Manipulation via Dual-Path Semantic Reasoning and Geometric Adaptation <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[Claude on robotics](#anthropic-robotics)**: How Claude performs on robotics tasks <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[InSight](#insight-steerable-vla)**: InSight: Self-Guided Skill Acquisition via Steerable VLAs <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[Butter-Bench](#butter-bench)**: Butter-Bench: Evaluating LLM Controlled Robots for Practical Intelligence <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>

</details>

<a id="self-improving"></a>
## 📈 Getting Better Without Weight Updates

*Memory, practice, skill libraries, and in-context learning: the general model improves across episodes while its weights stay frozen (or it trains a separate policy for you).*

<details open><summary><b>42 entries</b> + 37 cross-listed</summary>

<a id="robota-rsi"></a>
- **[Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents](https://arxiv.org/abs/2612.13193)**
  NVIDIA · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.13193)] [[Project](https://robota-ai.github.io/robota-rsi/)]  
  A coding agent self-improves one shared robot harness with model weights fixed. 'On 34 RoboDojo configurations, Robota-Harness raises Opus 5.5 success from 9.1% to 49.4%' (pretrained harness 38.5%); transferred unchanged, it lifts GPT-6.2 Astra from 40.0% to 65.3%, Kimi K3.1 Pro from 5.6% to 25.3% and the open PEAR model from 2.1% to 24.4%. On LIBERO-Long Opus 5.5 rises from 56% to 80% on unseen initial states; on ten RoboWild tasks post-training from Robota-Harness reaches mean final progress 0.488 vs 0.293 from scratch after 30 updates.  
  <sub>**Model:** Claude Opus 5.5, GPT-6.2 Astra, Kimi K3.1 Pro, Qwen3.8-27B-PEAR (open), Qwen3.8-27B (open, LIBERO only) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A frozen controller model emits one native tool call per decision (JSON-schema skills such as carry(object, target) or stand_up, or run_program for a Python program); each skill runs perception (SAM 3 segmentation, Depth Anything 3 + RoMa depth from RGB with known camera poses), cuRobo reachability/planning, verification and bounded recovery in code and returns a compact ok/refused/failed result. An Opus 5.5 coding agent (max reasoning effort) revises the shared strategy and tool library from execution traces in three stages: pre-training across 27 RoboDojo tasks, consolidation into native skills, and per-task post-training of a copy; model weights never change · **Eval:** sim+real · **Judged by:** simulator native success criteria (RoboDojo, LIBERO, RoboWild evaluator terms); real-robot runs are demonstrations without reported success counts · **Trials:** RoboDojo: 34 configurations x 10 episodes = 340 per system on development layouts; LIBERO-Long: 10 tasks x 5 unseen initial states (50 paired episodes); RoboWild: 10 tasks, 4 episodes per update x 30 updates, 40 final test episodes per initialization; real dual-arm YAM: Mahjong Kong and Logo Assembly demos (no trial counts) · **Speed/cost:** Opus 5.5 + Robota-Harness 6.81 min per episode on the 101 layouts both learned harnesses solve (pretrained harness 10.12 min); 5.19 vs 12.65 min without harness on 28 jointly solved layouts; estimated USD 0.690 model cost per episode (pretrained harness 1.266) on the 101 shared successes; USD 0.519 vs 1.372 without harness on 28 shared layouts; USD 4 per-episode budget</sub>  
  ⚠️ <sub>Not the official RoboDojo evaluation: 15 of 42 tasks were excluded after the authors' physics review, and evaluation uses layouts 'seen during development'; leaderboard agents in their Table 1 are recomputed on the same 34 configurations. Pre-training compares traces with 'stronger task-specific reference runs from earlier task-specific RSI runs on matched layouts'. Consolidation turned 30 previous successes into failures (Build Tower 2/10 to 0/10). RoboWild native success stays low (6/40, 15.0%) and all repeats use one authored scene. Settings differ in serving route, termination procedure and budgets (Astra: 100 model calls, 90 min, USD 50 per episode; its pretrained setting four hours). Perception relies on known camera poses and external models. Real-robot results are demonstrations only, after real-to-sim post-training. No limitations section. Code 'coming in two weeks' per the project page.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="agentmimic"></a>
- **[AgentMimic: Cross-Embodiment Transfer for Humanoid Whole-Body Control with Agentic Weight Editing](https://arxiv.org/abs/2612.12289)**
  University of Southern California · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.12289)] [[Project](https://agentmimic.github.io/)]  
  Agents transfer G1 whole-body controllers to the Unitree H2 by editing 7.1% of the original weights. 'Without any training on the H2, AgentMimic raises the normalized tracking return of SONIC from 0.16 under direct transfer to 0.80, above policies trained on the H2 such as TRACE (0.76) and SuperMimic (0.71)' (Table 2: 0.795 vs 0.758 / 0.708; Any2Any 0.503; single-LLM-agent variant 0.687). SuperMimic G1→H2: 0.122 → 0.781; SONIC G1→R1: 0.432 → 0.725 (SuperMimic trained on R1 0.695); Booster T1 0.056 → 0.382 on validation motions. The edited SONIC runs on a physical H2.  
  <sub>**Model:** Claude Sonnet 5.5, Claude Opus 5.5, Claude Fable 5.2 (higher reasoning effort, once edits stop improving) · **Below it:** trained by the agent · **Interface:** Four LLM agents (network, study, edit, sim-to-real) sharing a log inspect a whole-body tracking controller pretrained on the Unitree G1 (SONIC or SuperMimic), test pre-registered claims about its layers in MuJoCo, and write weight edits as short programs (changed weights, inserted layers fitted in closed form, plus leg PD-gain rescaling) with no gradient-based training; the edited controller is the policy on the H2, R1 or Booster T1 · **Eval:** sim+real · **Judged by:** MuJoCo tracking reward (SuperMimic's normalized return) and an automatic fall test (root height off by >0.25 m or tilt error >0.8) on a held-out motion set the agents never saw; real H2 runs are shown qualitatively · **Trials:** tuning set 190 motion clips; held-out test set of 67,953 motions, each under nominal and randomized physics, evaluated once; validation ablations over 1,800 rollouts; one agent run per setting; real-H2 trial counts not reported · **Speed/cost:** 1,549M agent tokens for the final SONIC→H2 controller (0.77 return reached within 216M tokens)</sub>  
  ⚠️ <sub>Authors: each transfer 'uses a large number of tokens and depends on proprietary language models whose outputs are not deterministic, so we report one agent run per setting'; 'Weight edits cannot overcome the physical limits of the target robot, such as joint torque limits'; progress 'slows once the agents run out of new ideas' and the harness 'scales poorly in parallel'. Baselines were evaluated only in simulation; the real-H2 results are demonstrations without reported trial counts or success rates. Leg PD gains are also changed (reported as a gain change). On the G1 itself the edits raise return only from 0.693 to 0.707; from random weights the agent abandoned the network for a hand-designed controller (0.479). Swapping in the edited decoder under a frozen HuGe VLA drops HumanoidArena success from 65.0% (G1) to 25.0% (H2).</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="r2si"></a>
- **[R$^2$SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024)**
  Tsinghua University; Manifold AI; Xi'an Jiaotong University · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.11024)]  
  Recursive harness revision for one shared robot agent across tasks, weights fixed. 'On RoboDojo, the complete iteration process raises the initial system's Score from 56.69 to 70.85, with 63.13% success'; on eight Open tasks held out of revision 'Score rises from 55.00 to 69.13, with 60.00% success'. The published GPT-6 Astra agent baseline is 27.63 / 20.36%. In RoboCasa365 with retrieval and policy calls off, the final library 'raises success from 62% to 72% on ten tasks'.  
  <sub>**Model:** GPT-6 Astra (Robot Agent; high effort, extra-high for the first two decisions), Recursion Agent model not named, reactive policy model trained by the authors on official RoboDojo data (frozen) · **Below it:** frozen learned policy · **Interface:** A Robot Agent (GPT-6 Astra) writes Python cells via python(checklist, code) against a shared library (16 entries, 35 public methods) of perception, geometric-control and robo.policy tools; each cell returns a receipt (outputs, errors, per-call results, native steps, fresh views). robo.policy delegates bounded local motion to a frozen RoboDojo-trained reactive policy. Each episode retrieves one demonstration (from 3,500 simulated + 1,800 real) compiled into a 16-image reference package; same-instruction references also get a joint-record digest. A Recursion Agent reviews episode records and edits the shared Skills, Memory rules, tool implementations, demonstration presentation and execution settings, keeping an edit only after comparing versions on selected development tasks; model weights stay fixed · **Eval:** sim · **Judged by:** RoboDojo official client scoring (authors' own evaluation, not an official leaderboard run); RoboCasa365 success = returned score of at least 100 · **Trials:** RoboDojo held-out layouts: 46 non-Open variants (12 standard + 12 randomized Generalization, 8 Precision, 8 Long-Horizon, 6 Memory) plus 8 Open tasks held out of revision; episodes per variant not stated. RoboCasa365 transfer: 10 tasks on a single Franka Panda (trial count not stated)</sub>  
  ⚠️ <sub>Authors: 'These are system-level comparisons: tools, context, policy access, and execution settings can differ. They do not isolate the effect of recursive improvement'; harness and reasoning schedule both changed, so 'the 14.16-point increase therefore measures their combined effect'; SimplEvo's 75.32 / 69.63% is higher, 'We therefore make no overall leaderboard-leading claim.' Gains are task-dependent: removing manipulation guidance raises Precision by 17.08, Open transfer dips to 40.31 mid-development, and drawer opening regresses in RoboCasa365. RoboCasa transfer needs interface adaptation. Retrieves same-instruction demonstrations (with joint-record digests) and uses a reactive policy the authors trained on official RoboDojo data. The paired ablation control (68.09) is a separate panel from the main 70.85. Episode counts per variant are not given. The paper's Table 2 lists its earlier public release 'R2SI-preview', 'listed on the official leaderboard as WorldScape-R2SI', at 45.93 / 37.31% (GPT-6 Astra); the preview is described in a Manifold AI technical report (r2si.worldscape.io/report.pdf, 24 October 2026). The leaderboard's WorldScape-R²SI row (as of 2026-12-09) reads Avg. (w/o Open) 45.93 / 37.31% (46.58 / 39.35% with Open).</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="code-as-dagger"></a>
- **[Code as DAgger: Teaching Robot Policies to Recover through Agentic Coding](https://arxiv.org/abs/2612.10332)**
  Peking University, Robotera, Tsinghua University, Anqing Normal University · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10332)] [[Project](https://shunkaizhou.github.io/code-as-dagger/)]  
  'Across six RoboDojo tasks under Clean and Random conditions, our method improves average task success from 25.7% to 59.3% and recovery success from 23.3% to 52.0% compared with an expert-trained π0.5' (Ours+, 60k updates; 51.3% at the baseline's 20k updates). The trained policy completes 28 of 30 trials on three unseen task combinations. On real AgileX Piper arms, adding 1,000 simulated recovery trajectories per task raises average success from 52% to 70% (Stack Blocks 44% → 64%, Stack Bowls 60% → 76%).  
  <sub>**Model:** GPT-6 Astra (xhigh, via Codex) · **Below it:** trained by the agent · **Interface:** Per task, a Codex agent (GPT-6 Astra, xhigh) reads the instruction, expert demonstrations and ten failed π0.5 rollout videos, then writes and refines in simulation one program that executes the task, injects parameterized perturbations (object or robot-state offsets) and performs recovery from scene state (object geometry and poses, robot state, contacts); frozen once nominal and recovery success reach 95%, it generates 1,000 recovery trajectories per task and condition that are mixed with expert demonstrations to fine-tune one shared π0.5, which is the deployed policy (no agent calls at deployment) · **Eval:** sim+real · **Judged by:** RoboDojo benchmark criteria (Score and full-task success, incl. terminal robot configuration) in simulation; real-world success on matched layouts (grader not stated) · **Trials:** sim: 6 RoboDojo tasks × Clean/Random × 25 episodes (seed-2 layouts) = 300 per policy; recovery: 300 perturbed states per policy; 3 unseen task combinations × 10 episodes; real: 2 tasks × 25 rollouts per method on a dual-arm AgileX Piper · **Speed/cost:** no agent calls at deployment; frozen program generates a rollout in about one minute vs 20 minutes per direct-agent rollout; program construction about $1,000–$3,000 in API charges and 5–15 hours per task; direct agent execution about $20 per rollout</sub>  
  ⚠️ <sub>Authors: 'constructing it still requires substantial time and tokens', and physical-robot use 'requires reliable scene resets, and manual resets can still take a lot time'. Only 6 of RoboDojo's tasks, one layout seed (seed 2), 25 episodes per task and condition, not the official 42-task evaluation; recovery tests sample perturbations from the same agent-designed error types used for collection. The teacher program reads simulator object poses, geometry and contacts; the deployed π0.5 does not. Ours+ trains 3× longer than the baseline (60k vs 20k updates; the authors say longer baseline training gave no change). Make Toast stays at 16.0% / 8.0%.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="patch-dont-retrain"></a>
- **[Patch, Don't Retrain: Can LLM Agents Program the Weights of a Complex Robot Policy?](https://arxiv.org/abs/2612.10458)**
  — · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10458)]  
  Agents repaired three grasping failures in a SmolVLA policy (padding-noise jitter, wrong face pair, position overshoot), changing 0.5% of the weights without backpropagation. 'These edits subsequently raised the held-out success from 15/60 to 49/60 episodes while reducing action jitter about fourfold' (0.85 → 0.21); the padding patch alone took held-out success to 29/60.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** trained by the agent · **Interface:** A lead Claude Opus 5.5 agent (in T3 Code) launches parallel builder sub-agents that probe a 450M-parameter SmolVLA (SO-101 arm, MuJoCo) and write Git-style weight patches (structural zeroing, rank-one routing, state-dependent feed-forward units) with no gradients, new demonstrations or explicit conditional logic; independent checker agents try to refute each claim on unseen placements, a lead promotes patches after one held-out test, and the patched SmolVLA is the policy · **Eval:** sim · **Judged by:** simulator task check (block lifted 5 cm and held 1 s) on held-out placements; metrics fixed before the first edit; checker agents and the lead (not humans) decide which patches are promoted · **Trials:** held-out: 30 placements with shadows on and off (60 episodes) per promotion candidate, one seed; selection: 20 training + 40 fresh placements; run used about 1.1K simulated episodes and 22.7M tokens over four days (66 candidate patches, ten kept) · **Speed/cost:** about 22.7M tokens and 1.1K simulated evaluation episodes over four days</sub>  
  ⚠️ <sub>Authors: 'The study is exploratory: it establishes feasibility on one checkpoint and one task family'; the agent 'could not make the policy reach outside its workspace' and showed 'no clear evidence' of improving a cup-by-handle grasp; 'Edits seem to repair skills the policy partly has, not add new ones'; accumulated patches made some earlier gains worse. One seed; the lead reused the held-out set across rounds to choose branches. No comparison yet with fine-tuning, LoRA or DAgger under the same budget (planned). The abstract mentions 'a small exploratory hardware trial', but the paper gives no hardware setup or counts. The model ran at 4 Hz on the authors' GPUs. No affiliations are given in the paper.</sub>  

<a id="cleo-robot-dev"></a>
- **[Cléo: From Robot-Use To Robot-Dev Agents](https://arxiv.org/abs/2612.07934)**
  UC Berkeley, CMU, Magenta Labs · *Report* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.07934)] [[Project](https://cleo.blog)]  
  Proposes 'robot-dev agents': the frontier agent reasons during development and the robot runs a fast learned policy, with zero task-specific human demos. In simulated pickup, the agent-trained Qwen3.6-35B-A3B policy 'succeeds 84.3% of the time, above Astra controlling the robot directly (65.7%)'; with privileged simulator state Astra reaches 100%. Real demos include air hockey, ping-pong juggling, pin insertion and six-arm cup stacking.  
  <sub>**Model:** GPT-6 Astra, Claude Opus 5.5 · **Below it:** trained by the agent · **Interface:** A frontier coding agent rebuilds the real scene in simulation, writes controllers or runs RL as a teacher, trains a student policy (post-trained π0.5, or Qwen3.6-35B-A3B emitting NAT-style action tokens) and iterates sim and real DAgger loops; at deployment the agent is out of the loop and a fine-tuned Qwen3.8-27B picks skills asynchronously for the System 1 policy · **Eval:** sim+real · **Judged by:** authors (sim success checks; real-robot trials) · **Trials:** pickup: 70 sim trials per version, 60 real trials per checkpoint (30 per difficulty group) · **Speed/cost:** policy about 45 ms per inference on an RTX 5090; decision model about 140 ms per decision; Astra acting directly needs 74 s of model inference per successful sim pickup vs about 0.3 s for the VLA</sub>  
  ⚠️ <sub>Authors: deformables such as rope and paper are hard to simulate, so sim policies may not transfer; tasks such as tying a shoelace or folding a box cannot be solved zero-shot even in simulation without reference videos or human guidance. Real-world results are mostly demonstrations; the report is a static version of a web page.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="snowball"></a>
- **[Robots Should Not Start Over](https://arxiv.org/abs/2612.05284)**
  Nanjing University, Ant Group, Zhejiang University, Imperial College London, NTU · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.05284)] [[Project](https://robbyant-research.github.io/Agentic-SnowBall/)]  
  A memory agent turns execution records into conditional, revisable experience for a frozen VLM that controls the arm through end-effector commands. 'SnowBall achieves an average success rate of 56.50% on RoboDojo' (Score 62.91; pooled 1,167/2,100), 'while fixed libraries raise task-averaged success on held-out settings from 27.3% to 35.5%'. On a real Franka it 'succeeds in 30/40 trials (75%), compared with 17/40 (42.5%) for Native Codex' with the same frozen GPT-6 Astra; DROID π0.5 / π0 succeed only on duck placement (19/20, 18/20) plus two π0.5 apple pushes. A Piper library raises produce sorting 'from 11/20 to 14/20 on UR and from 7/20 to 9/20 on ARX'.  
  <sub>**Model:** GPT-6 Astra (execution VLM, high reasoning on Franka), GPT-6.1 Sol (memory agent, simulation profile) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Frozen execution VLM emits end-effector pose targets and gripper commands (single bounded move_eef, or staged plan_motion with preview then execute_plan up to observation boundaries); host motion planner converts to joint commands and returns images, measured state and execution receipts. A separate memory agent turns records into conditional cases and knowledge entries with applicability conditions and evidence links, retrieved and revised across episodes; calibrated RGB-D point queries for targets · **Eval:** sim+real · **Judged by:** RoboDojo native evaluator (first terminal verdict; withheld from both models and the library); real-world task success criteria on Franka (judge not stated) · **Trials:** RoboDojo: 50 rounds × 42 tasks (2,100 episodes), library empty at the start of each round; held-out reuse: 4 tasks × 3 seeds (480 episodes per condition); Franka: 4 tasks × 10 trials per agent, 20 per DROID policy; cross-embodiment: 20 trials per target and condition · **Speed/cost:** up to 150 execution-VLM and 100 memory-agent calls per RoboDojo episode; 3.66–18.23M tokens per episode in the library ablation; on Franka total tokens fall 52–63% from the first to the tenth success</sub>  
  ⚠️ <sub>No limitations section. RoboDojo runs use calibrated RGB-D (simulator depth) and a library shared across the 42 tasks within each round; the execution VLM decides when to close the trace. Leaderboard comparison rows 'use their reported protocols'. Without geometric tools pooled success falls from 52.4% to 29.4%. Real-world tests are small (10 trials per task), use task-specific decision budgets (30–100), and DROID policies were not fine-tuned on these tasks.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="agentic-hill-climbing"></a>
- **[Agentic Hill Climbing: Test-Time Policy Optimization for Robot Learning](https://arxiv.org/abs/2612.05579)**
  NTU, SJTU, UCL, SUFE · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.05579)] [[Project](https://agentic-ttpo.github.io/)]  
  Frontier agents fix one action chunk per failure in simulation, then the policy is RL-trained on the corrected rollouts and deployed alone. Standalone success: Fast-WAM on LIBERO-Plus 'from 66.4% to 89.4%, 11.3 points above SFT', π0.5 reaches 91.3% on LIBERO-Plus, RoboCasa 'from 61.5% to 74.0%', RoboTwin 2.0 (R) 49.5% → 56.5%. Real robot: 'the updated policy succeeds in 66.7% of the trials (20/30), against 13.3% (4/30) for continued SFT'. Search success rises with depth for all eight agents; 'Claude Fable 5.2 is the best agent at every search depth and saturates at 94.5%'. Training on agent-takeover trajectories instead hurts (40.7% vs 81.3%).  
  <sub>**Model:** GPT-6.1 Sol (main simulation results), GPT-6.2 Astra (real robot), Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Haiku 5.5, GPT-6.2 Sol, GPT-6.1 Terra · **Below it:** trained by the agent · **Interface:** For each failed rollout of a foundation policy (π0.5 or Fast-WAM), the agent diagnoses the earliest error, picks an anchor step and edits one action chunk in a simulator it builds through an agentic harness; the policy resumes in closed loop, a binary agentic rubric accepts or rejects, and accepted rollouts train the policy with Flow-GRPO plus KL. On the real robot the agent builds a local MuJoCo contact scene and writes a replacement program compiled into 32 six-channel position targets. Deployed policy runs with no agent · **Eval:** sim+real · **Judged by:** native benchmark success criteria for reported results (rubric agreed with them on all 7,000 validation rollouts); real robot: human operator · **Trials:** LIBERO-Plus (4 suites), RoboCasa (24 tasks), RoboTwin 2.0 Randomized (50 tasks); search scaling on a 200-condition LIBERO-Plus panel (65 failures); real NexArm: 6 tasks, 70 failed rollouts searched, evaluation on 30 matched initial arrangements · **Speed/cost:** no agent at deployment; search 212–933 s wall-clock per failed rollout (single-chunk edit); single-chunk edit total API cost $14.3 (LIBERO-Plus), $19.2 (RoboCasa), $29.0 (RoboTwin 2.0) vs $51.4 / $125.7 / $40.4 for agent takeover; scaling panel up to $169.1 (Claude Opus 5.5, J=16)</sub>  
  ⚠️ <sub>Authors: 'The policy does not yet absorb everything the agent discovers. Across rounds, agentic-search success keeps rising while standalone success saturates, and without KL regularization the policy forgets what it had learned.' Optimization runs on the test tasks themselves. On the real robot the simulation covers only the edited segment, edits are executed physically and judged by an operator, and evaluation reuses the 30 initial arrangements of the retained corrections. OpenVLA-OFT+ and SRPO numbers are taken from their papers.</sub>  

<a id="agentic-data-curation"></a>
- **[Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates](https://arxiv.org/abs/2612.06252)**
  UC Berkeley, NVIDIA · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06252)]  
  The frontier agent is the robot learning engineer, not the policy: it closes the 'teacher–student performance gap' between privileged scripted demonstrators and the policies trained on their data. Average success on the eleven single tasks 'rises from 34.5% with the benchmarks' published data and training recipes to 98.0%' (privileged code 99.1%), and 'from 63.5% to 94.7% on the 15 tasks of two multi-task VLA suites' (SmolVLA on LIBERO-Long 33.4% → 93.6%; π0.5 on five RoboTwin 2.0 tasks 96.8%). Policies trained in simulation digital twins transfer zero-shot: '20 of 20 real trials on Insert Plate and 19 of 20 on Tape in Drawer'.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** trained by the agent · **Interface:** A Claude Opus 5.5 coding agent in a sandboxed workspace writes and edits privileged graph-as-policy teacher code, collects demonstrations (with noise injection / state disturbances), trains the student policy (BC-RNN, BC-Transformer, Diffusion Policy, ACT, SmolVLA, π0.5), evaluates on development scenes, runs node-aligned failure analysis and refines code, data mix and training recipe under a budget ledger; the frontier model is not in the deployed control loop · **Eval:** sim+real · **Judged by:** simulator success on held-out scenes (200 per single task, 50 per task in multi-task suites); agent sees only the success rate of at most 3 (5 for multi-task) held-out submissions; real robot: 20 trials per task (judge not stated) · **Trials:** 25 tasks on nine benchmarks (13 experiments; 11 single tasks + 2 multi-task VLA suites); one improvement run per task; real: 2 bimanual tasks × 20 trials · **Speed/cost:** agent working time per single-task run 0.24–2.62 h (13.73 h total), excluding waiting for data collection and training; budget cap 10 h; API cost per single-task run $8.18–$154.36 at list prices; $661.75 total over the 11 single-task runs</sub>  
  ⚠️ <sub>Authors: 'we study tasks with a fixed scene distribution and do not address generalization to new objects, layouts or environments'; 'we ran Agentic Data Curation once per task, and how consistent the results are across repeated runs requires further work'; 'most of our results are in simulation, and only two tasks were evaluated on a real robot'; multi-task suites 'have at most ten tasks'. Teacher code reads privileged simulator state; the 98% stopping target and repair guides are hand-provided. No code/project link on arXiv despite 'We release all code, data and checkpoints'.</sub>  

<a id="kard"></a>
- **[KnowinAgent-for-RoboDojo Technical Report](https://arxiv.org/abs/2612.01893)**
  — · *Report* · 2026-12-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.01893)]  
  With a fixed VLM and no demonstrations or weight updates, 'the RSI version of KARD with GPT-6 Astra achieves a mean score of 87.60/100 (82.8% success rate) from a median of two practice episodes' across 270 local RoboDojo episodes, and reuses standard-layout skills unmodified on 11 of 12 randomized variants. It reaches 95.0% on 10 RoboTwin 2.0 tasks and lifts open-weight Qwen3.8-Flash-Next on RoboDojo from 31.4 to 36.8.  
  <sub>**Model:** GPT-6 Astra (xhigh), Qwen3.8-Flash-Next (open-weight comparison) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A coding agent controls both arms through short Python programs with immediate outcome checks; a local agent handles fine contact alignment under step and motion limits; skills and helpers are edited during scored practice, then frozen · **Eval:** sim+real · **Judged by:** authors' local evaluation with RoboDojo progress scores (not an official leaderboard submission) · **Trials:** 270 RoboDojo episodes (54 task variants × 5 layouts); RoboTwin 2.0: 60 episodes on 10 tasks; physical trial counts not given · **Speed/cost:** RoboTwin 2.0 mean wall time 11.6 min per episode; mean API cost $1.53 per RoboDojo episode; $0.53 per RoboTwin 2.0 episode</sub>  
  ⚠️ <sub>Local evaluation, not an official leaderboard result; it predates RoboDojo's 14 November 2026 agent-track rules and averages five dimensions including Open (the official agent track uses four). Authors: RGB-only gives no contact-force signal; multi-turn execution 'still takes minutes per episode'; failures from premature completion under occlusion, jamming in tight insertions and pose drift. Physical trials shown only as representative traces.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="gigaevo-robotics"></a>
- **[GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots](https://arxiv.org/abs/2612.02290)**
  Cognitive AI Systems Lab, MIRAI, FusionBrain Lab, NUST MISIS, Lomonosov Moscow State University · *Paper* · 2026-12-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.02290)] [[Project](https://gigaevo-robotics.github.io/)]  
  Evolutionary code-as-policy: coding agents refine whole robot controllers from paired rollouts and keep a cross-task skill library, then freeze them. Reports '98.36% success across 90 MIKASA-Robo-VLA tasks and 99.63% on RoboMME Original', 'a mean task-level Q-score of 0.689 across the 14 reported BEHAVIOR-1K tasks', and frozen RoboCasa365 planners that 'complete 43 of 90 trials of individual kitchen tasks in new kitchens'. On a real Cobot Magic, juice transfer succeeds '9/10 (90%)' and table cleanup '4/10 (40%)'.  
  <sub>**Model:** GPT-6 Astra (high; recorded BEHAVIOR radio run), Claude Opus 5.5 (medium; radio reference profile), coding-agent model for other campaigns not stated · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Coding agents mutate complete closed-loop controller programs between rollouts (MAP-Elites quality-diversity archives, paired parent-child evaluation on matched layouts, intra-task memory cards, cross-task library of skills, insights and planners); the frozen controller runs on RGB/RGB-D and proprioception with no test-time LLM calls, calling services such as SAM 3, GraspGenX and cuRobo · **Eval:** sim+real · **Judged by:** benchmark evaluators using privileged simulator state (sim); physical outcomes counted by the authors, with operator-supervised attempts for RoboChemist · **Trials:** MIKASA-Robo-VLA: 90 tasks x 50 seeds; RoboMME Original: 800 test layouts x 3 policy seeds; RoboMME-Plus: 800 slots; RoboCasa365: 10 episodes per condition; BEHAVIOR-1K: 5- or 10-layout development panels; real: Cobot Magic 10 trials per task, RoboChemist 10 attempts per strategy, SO-101 one demonstration · **Speed/cost:** RoboChemist development: 202.550M (Bootstrap), 252.028M (Services) and 1787.342M (Ported, incl. estimated reference-planner cost) total tokens incl. cached input</sub>  
  ⚠️ <sub>Authors: evolved controllers 'remain sensitive to changes in object appearance, geometry, physical properties, and environmental configurations' (RoboMME-Plus demo-only: 112/800, 14.00%; RoboCasa composite tasks 9/60 in new kitchens); BEHAVIOR results are on development layouts, not a held-out evaluation; eight of nine RoboCasa atomic new-kitchen batches had been used for finalist selection; controllers are task-specific, and MIKASA does not measure zero-shot acquisition; physical strategies were hand-adapted using robot recordings before counted trials; the shell game is a single physical trial. The coding-agent model is named only for the radio campaign.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="caap"></a>
- **[CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation](https://arxiv.org/abs/2611.40563)**
  Harbin Institute of Technology, Soochow University · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40563)] [[Project](https://hollow2003.github.io/CaAP-ProjectPage/)] [[Code](https://github.com/hollow2003/CaAP)] ![stars](https://img.shields.io/github/stars/hollow2003/CaAP?style=flat-square&label=%E2%98%85)  
  Code-as-policy agent that can pause its own program mid-execution and keeps lessons and tools between trials. 'On LIBERO-PRO, CaAP achieves 53.9% average zero-shot success, about three times that of the strongest code-based baseline, CaP-Agent0 (18.0%), and 10.3 percentage points above the strongest evaluated vision-language-action baseline.' 'After 15 online adaptation trials per task, validation-based program selection raises the average success rate to 73.1%', and under the same DeepSeek model and an approximately 34-rollout cap 'our reproduction of ASPIRE reaches 45.2%, versus 73.1% for CaAP'.  
  <sub>**Model:** DeepSeek-V4.1-Flash-1017 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Multi-turn code-as-policy agent: each turn emits a Python block over perception (SAM 3, Molmo), geometry, IK and motion-primitive APIs, run in a persistent namespace. The code opens capture windows that a 'Witness' VLM call summarises after the block ends, and it can call handoff(reason, diagnostics) to stop and return control with scene and state kept. Between trials, LoreCraft updaters write declarative lessons (Lore) and reusable Python tools (Craft). After 15 online trials, validation selects a program that is frozen and evaluated with no model calls · **Eval:** sim+real · **Judged by:** LIBERO-PRO environment success predicate, hidden from the agent ('ever-success' if it holds at any step, 'final success' at execution end); the outcome label goes only to the memory updaters after a trial. Real robot: qualitative, scorer not stated · **Trials:** LIBERO-PRO: 60 tasks (6 splits x 10) x 50 evaluation seeds = 3,000 zero-shot rollouts; adaptation uses 15 online trials (seeds 51-65) plus about 19 validation rollouts per task, with the frozen program evaluated on seeds 1-50; CaP-Bench: 7 Robosuite tasks x 25 seeds; ablations: 30 tasks x 10 seeds; real robot: one multi-stage pouring task, trial count not stated · **Speed/cost:** about $2.3 per task for 34 rollouts (adaptation + validation) vs about $22.9 reported for ASPIRE with Opus 4.6; the frozen program makes no model calls at evaluation</sub>  
  ⚠️ <sub>The paper has no limitations section. The headline 53.9%/73.1% figures are 'ever-success' (the predicate holds at any step); final success zero-shot is 49.6%, and Goal-T zero-shot final success is only 17.2%. Published baselines use other models and protocols ('These are cross-model comparisons; ASPIRE with the stronger Opus 5.5 achieves 98.9% using 175.9 rollouts per task'). Online adaptation uses 15 trials per task on the target task plus validation rollouts, and the VLA baselines are trained on LIBERO demonstrations. The real-robot result is a single qualitative pouring demo with no trial count. Latency is not reported, and there is no wall-clock limit per trial.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="labapprentice"></a>
- **[LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)**
  University of Notre Dame · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40568)]  
  Wetlab coding-agent harness in which Claude Opus 5.5 builds and reuses an agent-written skill store, using unmodified lab instruments as step-level verifiers. 'Agent-and-robot time fell by 22–59% from the first to the last run of each repeated task, and single empty-store controls of pouring and splitting took 1.6–3.5 as long as the runs they repeated.' A final four-hour hydrogel workflow 'ran 13 of the 14 stored tools' and produced gels with 'conductivities of 0.71 and 1.12 S/m', against 0.71 S/m for a gel made by hand.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Each run is a fresh Claude Opus 5.5 coding-agent session (high reasoning effort). The agent reads an agent-written skill store (tools, skills, notes, bench layouts), writes and runs Python that drives a Kinova Gen3 through a ROS 2 motion server with fixed safety checks, operates unmodified instruments (balance stream, hot-plate knob and display read by camera, potentiostat via the vendor toolkit), and logs a claim, an instrument reading and a verdict for each step. Before finishing, it writes what the next run should reuse back into the store. Model weights stay fixed · **Eval:** real · **Judged by:** a human operator labels each of 19 success criteria from the instrument records (balance, hot-plate display, cameras, potentiostat) after each run; the agent's own claim-before-check verdicts guide execution but are not the score · **Trials:** 18 real runs on one bench: 5 tasks (Pour, Heat, Split, Calibrate, Hydrogel), with target or layout changed between runs, plus one empty-store control for each of the 4 repeated tasks; each condition run once · **Speed/cost:** agent-and-robot time per run from 8:40 (Pour-3) to 88:21 (Hydrogel-1); reasoning and programming dominate (e.g. 18:17 of Pour-1's 21:22); API cost $2.30-$36.21 per run (Table 2); first-to-last-run cost fell by 22-74%</sub>  
  ⚠️ <sub>Authors: 'Each condition was run once, so each control ratio rests on a single pair of runs, and the controls ran after the runs with the store. The study used one bench, one operator and one model.' Split runs met 2/3 criteria in runs 1-3, and the Split control met 1/3. The operator stopped the Calibrate control after it cracked a mold. The operator carries out refills, vessel exchanges and cable changes on request. Runs take tens of minutes and cost up to $36.21. In one run the agent labeled the reference crops of its own display classifier.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="harness-squared"></a>
- **[Harness$^2$: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846)**
  Tsinghua, PKU, Beihang, SJTU, Nankai, Galbot · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.41846)] [[Project](https://galaxygeneralrobotics.github.io/Harness-2/)]  
  On eight fine-grained RoboDojo tasks, Harness² 'raises average success to 69.0% from 38.5% for the best previous performance per task'; GPT-6 Astra alone in direct control scored 0% on all eight. On a real bimanual ARX X5 with no real demonstrations it succeeds 9/10, 9/10 and 5/10 on plug_in_charger, insert_key and fill_egg_holder, vs 2/10, 0/10 and 5/10 for π0.5 post-trained on 100 teleoperated demos per task.  
  <sub>**Model:** GPT-6 Astra (xhigh) deploys the harness, Claude Opus 5.5 (high) builds it · **Below it:** trained by the agent · **Interface:** A coding agent, guided by one task-independent method note, trains per-stage visuomotor skills (from RL experts) and visual localizers in simulation; the VLM calls them as tools and judges stage progress from camera images · **Eval:** sim+real · **Judged by:** RoboDojo's official success checks (sim); real-robot judge not stated · **Trials:** 8 RoboDojo tasks × 165 episodes (188 for fill_egg_holder); real: 10 trials per task on 3 tasks · **Speed/cost:** about 25 s per VLM call; plug_in_charger median 31 calls and 1,049 s (direct control: 80 calls, 1,956 s); real trials 100–219 s</sub>  
  ⚠️ <sub>Authors: needs a task simulator and object CAD models to train object-specific localizers, so it is limited to known geometry; asynchronous reasoning is open; not validated across embodiments. Eight-task subset only, and the baseline table caption says 150 episodes per task vs 165 for Harness².</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="wb-rsi"></a>
- **[WB-RSI: Recursive Self-Improvement for Humanoid Whole-Body Manipulation through World-Model Planning and Active Perception](https://arxiv.org/abs/2611.41697)**
  Zhejiang U, Tsinghua, HKUST, USC, SJTU, Shanghai AI Lab · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.41697)] [[Project](https://ytydt-reuz.github.io/WB-RSI-Website/)]  
  An evolving harness lets a frozen frontier model improve humanoid loco-manipulation across deployment rounds without weight updates. 'On a physical Unitree G1 humanoid, WB-RSI achieves 90% mean success across five whole-body loco-manipulation tasks', vs 81% for the strongest agentic baseline (Cybo-Waiter); in simulation the frozen harness cut foundation-model calls by 85.7%.  
  <sub>**Model:** GPT-6.1 Sol (sim default), GPT-6 Astra, Kimi K3.1 Pro (HighSpeed on hardware), DeepSeek V4 Pro · **Below it:** frozen learned policy · **Interface:** An agentic orchestrator issues whole-body command blocks to a frozen whole-body controller (SONIC), scheduling skill reuse, world-model planning and active perception; verified experience is consolidated into memory and skills between rounds · **Eval:** sim+real · **Judged by:** RGB-D measurements and postcondition checks (sim); physical measurements (real) · **Trials:** sim ablations on 10–60 layouts; real: 5 tasks × 20 trials on a Unitree G1 · **Speed/cost:** world-model planning cut multi-step LLM token cost by 54.4% in the full-task ablation</sub>  
  ⚠️ <sub>No dedicated limitations section. Simulation uses a fixed-base G1 with contact proxies; sim ablations use 10–60 layouts; world-model planning adds video-prediction overhead; open-weight backbones used about twice the tokens of GPT-6.1 Sol.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="hardware-rsi"></a>
- **[Why Stop at Software? Recursive Self-Improvement Reaches Robot Hardware](https://arxiv.org/abs/2611.39816)**
  Tongji University, Shanghai Innovation Institute, Robotscale AI · *Paper* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39816)]  
  A closed-loop manipulation agent that redesigns its own hardware as well as its control code. 'Within a budget of 30 attempts per task, the agent completes 33 of 36 tasks. It completes 3 with its original hardware and 30 after redesign', and 'more efficient designs and practice cut the control steps a task takes by a median of 22%'. On a physical arm it designed printed gripper sleeves after a failed box lift and then lifted the box.  
  <sub>**Model:** GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** One agent (GPT-6 Astra at high reasoning effort in the Codex CLI) operates the robot and, from execution feedback, redesigns its mechanisms and sensors as CadQuery part programs; a builder checks each part and assembles the design in MuJoCo for the next attempt · **Eval:** sim+real · **Trials:** HardwareRSI-Bench: 36 simulated tasks across eight classes, budget of 30 attempts per task; four task families of three; one physical box-lift demonstration</sub>  
  ⚠️ <sub>Benchmark and tasks are the authors' own and simulated; the real-robot result is a single box-lift demonstration. The success checker and a limitations section are not given in the paper's text.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="grounded-rsi"></a>
- **[Grounded Recursive Self-Improvement of Robot Agents](https://arxiv.org/abs/2611.39595)**
  Shenzhen University, USTC · *Paper* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39595)] [[Code](https://github.com/Fibonaccirabbit/GroundedRSI)] ![stars](https://img.shields.io/github/stars/Fibonaccirabbit/GroundedRSI?style=flat-square&label=%E2%98%85)  
  Tests how far a harness-only agent climbs a six-level scale of physical recursive self-improvement: L3 yes ('Kept harnesses pass 18 to 42 more of 99 held-out episodes than the starting harness'), L4 'one promoted step whose advantage is not resolved over runs' (pooled '+63 [40, 86]' evaluator, run-level permutation p = 0.15), L5 'not shown'. What is learned is 'mainly request economy, not body knowledge': kept harnesses 'need 14 to 26% fewer requests', while a human-written body description adds only +6, and a Reflexion-style baseline falls by 18.  
  <sub>**Model:** DeepSeek-flash (executor, thinking 'high'; also perception VLM, inner and meta proposer), DeepSeek-V4-pro (proposer, v2/v3 runs), Qwen3.6-35B-A3B (alternate executor, 8-bit, llama.cpp) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Frozen LLM in the Pi coding-agent kernel scripts calls to nine low-level MCP tools (scene measurement, VLM query on the camera image, robot state, joint-space and straight-line gripper-tip moves, open/close/home) on a simulated six-axis arm; a proposer rewrites only the harness text (number-free rules, facts that must cite a measured tool result), kept after a static gate and paired validation; at the meta level the proposer's method text is itself rewritten · **Eval:** sim · **Judged by:** checker reading MuJoCo ground truth, hidden from the agent; gains measured on two held-out sets of task families (skill sequences) the procedure never sees · **Trials:** Per harness: 33 held-out tasks x 3 repeats (99 episodes) on each of the evaluator and final sets; 12,528 episodes recorded in all · **Speed/cost:** mean 52 s per evaluator episode under H0; 52 and 56 s under the two kept v3 harnesses; budget of 14 model requests per episode</sub>  
  ⚠️ <sub>Authors: all grounding is in simulation, with no real-arm experiment; one embodiment and one family of self-designed tabletop tasks; executor mainly one model, and the learned harness did not transfer to Qwen3.6-35B-A3B (-8 [-14, -2]); single-run ablations; the procedure versions and the robot-agnostic meta-gate were designed by the authors between runs, some after seeing held-out results; 'unsafe' is defined narrowly as table contact; API models limit reproducibility. All seven held-out table contacts came from improved harnesses, via a finger part the tools do not report. The 14-request budget was chosen to leave room to improve.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="rally"></a>
- **[Structuring Robotic Harnesses Through Adversarial and Collaborative Play](https://arxiv.org/abs/2611.37676)**
  UC Berkeley, Simon Fraser University, Seoul National University · *Paper* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.37676)] [[Project](https://rally-robot.github.io/)]  
  'With Alice as an adversary, RALLY raises zero-shot success for ASPIRE (+19.9%), RHO (+15.0%), and GaP (+13.7%) on LIBERO-Pro, LIBERO-Plus, and LIBERO-MAX'; as a collaborator, policies refined on one task reach 62.8% average success on the suite's other tasks vs 11.7% without Alice. 'Sonnet 5.5 with RALLY is more robust than Fable 5.2 without Alice (82.6% versus 71.1%)', and on a real Franka the simulation-refined policies 'succeed in 92.5% of trials across four new tasks, while the harness alone fails in every trial'.  
  <sub>**Model:** Claude Sonnet 5.5, Claude Fable 5.2, Claude Opus 5.5, Claude Haiku 5.5, GPT-6.1 Sol, GPT-6 Luna · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Harness-agnostic two-player refinement: an existing code-policy harness (Bob: ASPIRE, RHO, GaP or the authors' RALLY-Bob) writes and repairs a code policy over perception and control tools; Alice, a second LLM agent, reads the policy code and traces and builds adversarial scene variations or related practice tasks in simulation; the final policy runs frozen with no runtime LLM calls · **Eval:** sim+real · **Judged by:** LIBERO-Pro / LIBERO-Plus / LIBERO-MAX and RoboTwin 2.0 success predicates on held-out scenes or tasks unseen by Alice; real robot grader not stated · **Trials:** 40 LIBERO tasks with 15 development scenes, evaluated on held-out perturbation cases; cooperative: 9 other tasks × 15 initial scenes per suite; RoboTwin 2.0: 14 tasks × 100 scenes; real Franka: 20 trials per condition · **Speed/cost:** Sonnet 5.5 + Alice $7.62 per task vs $22.82 for Fable 5.2 alone; frozen policies make no runtime LLM calls</sub>  
  ⚠️ <sub>Authors: 'Alice needs guidelines to propose scene variations and related tasks'; the simulator's objects and dynamics limit which proposals Alice can build; 'undetected tool errors can mislead Alice'. The Fable 5.2 comparison covers 30 tasks; all harness baselines were rerun by the authors. Code 'coming soon'.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="mibot-rua"></a>
- **[Mibot-RUA (Mibot_RSI): RoboDojo agent-track entry](https://github.com/XPolicyLab/XPolicyLab/pull/204)**
  Xiaomi Robotics · *Project* · 2026-11-26 · `💬 post only`  
  [[Code](https://github.com/XPolicyLab/XPolicyLab/pull/204)] [[Data](https://robodojo-benchmark.com/LeaderBoard)]  
  Robot-use agent from Xiaomi Robotics built on GPT-6 Astra, added to the RoboDojo sim leaderboard's agent track on 2026-11-26 at 'Avg. (w/o Open): 83.94 / 79.33%' (score / success rate), the top agent-track entry. The adapter PR's own seed-1 run reports SR 78.43% / Score 83.75 including Open tasks.  
  <sub>**Model:** GPT-6 Astra · **Below it:** none · **Interface:** Eval-only XPolicyLab adapter: 'an agent entry: GPT-6-Astra through the Responses API' runs its session in a subprocess and moves the arx_x5 robot through TASK_ENV.take_action with joint targets; it mounts knowledge snapshots built by practicing on seed-0 layouts plus a priors.json of 27 short scene notes · **Eval:** sim · **Judged by:** RoboDojo simulator checker (official leaderboard) · **Trials:** RoboDojo sim, 42 tasks; adapter PR's own run: seed 1, 42 tasks × 50 episodes (2,100 episodes)</sub>  
  ⚠️ <sub>Starred by RoboDojo as deviating from the agent-track rules: the runtime injects '34 task-specific distilled briefs ... 289 task-specific skills ... 7,231 task-specific dev experience entries, 65 task-specific vision/geometry tools' and 'Task-specific scene and mechanism priors beyond Detail Description', including opponent move triggers and simulator-step behaviour. Testing began before the 2026-11-14 agent-track rules took effect. Open tasks are not in the leaderboard average. PR: 'Model outputs are non-deterministic'. No paper or company write-up; PR #204 is still open.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="roboevo2"></a>
- **[RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution](https://arxiv.org/abs/2611.34675)**
  HKU; Zhejiang University; SUSTech; CUHK-Shenzhen; City University of Hong Kong · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.34675)] [[Project](https://kaiknower.github.io/RoboEvo2/)] [[Code](https://github.com/kaiknower/RoboEvo2)] ![stars](https://img.shields.io/github/stars/kaiknower/RoboEvo2?style=flat-square&label=%E2%98%85)  
  Co-evolves a code harness and a learned policy without extra human demonstrations: 'RoboEvo2 improves standalone success from 11.0% to 84.1% and hybrid success from 30.4% to 90.5% on LIBERO-PRO, with similar gains and reduced agentic costs on RoboTwin C2R', and reaches '95.0% hybrid success on the Unitree G1-D'. On the G1-D the policy trained on 120 automatically collected demonstrations scores 85.0% standalone vs 80.0% for π0.5 trained on 200 teleoperated ones. Swapping the agent for Qwen3.8-27B gives 76.0% / 82.5% on LIBERO-PRO.  
  <sub>**Model:** GPT-6 Astra, Qwen3.8-27B · **Below it:** trained by the agent · **Interface:** GPT-6 Astra (xhigh) repairs failures of a π0.5 policy by writing programs on CaP-X/RATs robot APIs along Code, Code+ICL and Code+Policy routes, consolidated into skills, routing and memory; verified trajectories then fine-tune the policy (with counterfactual preference distillation); in hybrid mode each step is routed to the policy or a code skill · **Eval:** sim+real · **Judged by:** task-level success check (simulator) for selecting training data and for evaluation; real-world judge not stated · **Trials:** LIBERO-PRO: 8 settings × 100 episodes on unseen initial states; RoboTwin C2R: 5,000; Unitree G1-D: 4 tasks × 10 trials · **Speed/cost:** per-round coding-agent 'API expenditure decreases from $430.63 to $98.92' on LIBERO-PRO</sub>  
  ⚠️ <sub>Authors: skills are built 'on top of a fixed set of atomic skills and perception tools, which do not yet cover capabilities such as force-controlled contact or in-hand regrasping'; 'A task-level success check selects the executions that train the policy'. The agent gets rendered depth and camera calibration. Hybrid numbers still call an agent at test time. Comparisons with other methods 'retain their original evaluation protocols'. Real-world: 10 trials per task, judge not stated. Code 'will be publicly released'.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="seek"></a>
- **[SEEK: Self-Evolution through Execution Knowledge for Agentic Robot Manipulation](https://arxiv.org/abs/2611.33915)**
  Nanyang Technological University, Microsoft Research, National University of Singapore · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33915)] [[Project](https://zeyangguan.github.io/SEEK-Agentic-Robot-Manipulation/)] [[Code](https://github.com/ZeyangGuan/SEEK-Agentic-Robot-Manipulation)] ![stars](https://img.shields.io/github/stars/ZeyangGuan/SEEK-Agentic-Robot-Manipulation?style=flat-square&label=%E2%98%85)  
  On all 42 RoboDojo tasks, 10 attempts of retained knowledge raise GPT-6 Astra's average score from 27.0 to 54.4 and SR from 19.7% to 48.0%, with gains on 37 of 42 tasks. With GPT-6.2 Astra on 34 tasks, SEEK after 5 attempts reaches score 80.1 / SR 75.0% vs 49.6 / 40.7% acting directly, with 77.6% fewer requests; on a real Franka the average score rises from 66.9 to 83.3.  
  <sub>**Model:** GPT-6 Astra, GPT-6.2 Astra, Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Frozen model writes a Self-Evolving Programmatic Policy (executable procedures that pick each action from current observations) and records measured action effects, including failures, in a Persistent Action-Effect Bank; retained procedures act without a model request and are revised from the evidence when they meet uncovered conditions · **Eval:** sim+real · **Judged by:** RoboDojo task score and strict SR; real robot: operator scores each episode with predefined rules · **Trials:** RoboDojo 42 tasks: 10 evolution attempts, then 50 evaluation episodes per task; GPT-6.2 Astra: 34 tasks, 5 attempts, 10 episodes per task; real Franka: 4 tasks, 5 attempts, 10 unseen episodes per task · **Speed/cost:** GPT-6.2 Astra: 14.1 model requests per episode vs 63.2 acting directly</sub>  
  ⚠️ <sub>Authors: perception tools, executor and action interface are fixed, so results depend on them (e.g. SAM3); only dual-arm simulation and a single-arm Franka were tested; knowledge accumulates per task, and cross-task transfer is not studied. The Claude Opus 5.5 run covers only 3 analysis tasks.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="skeptic"></a>
- **[Skeptic: Grounding Failure Diagnosis for Robot Skill Discovery](https://arxiv.org/abs/2611.33560)**
  University of Amsterdam, South China Normal University · *Paper* · 2026-11-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33560)] [[Project](https://wenfangsun.cn/Skeptic/)]  
  Studies a frozen Qwen3.8-27B that falsely declares tasks physically impossible during skill discovery. 'Across 60 audited tasks, the mean number of tasks with false impossibility judgments decreases from 19.5 to 8.5 per campaign. On 80 LIBERO-Pro tasks and seven Robosuite tasks, Skeptic improves held-out success by 14.9 and 11.7 percentage points' (LIBERO-Pro 63.4% with ASPIRE to 78.3%).  
  <sub>**Model:** Qwen3.8-27B · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Training-free protocol for code-as-policy skill discovery (programs over SAM 3, Contact-GraspNet and cuRobo APIs): a grounded event log of measured action effects guides repair, and verified promotion requires development success before a skill enters the shared library · **Eval:** sim · **Judged by:** simulator task-completion predicate; skill admission also checks an independent verifier agent · **Trials:** LIBERO-Pro: 80 tasks, two campaigns per protocol, 50 held-out seeds per task; Robosuite: 7 tasks, 100 evaluation seeds each</sub>  
  ⚠️ <sub>Authors: only one model and two simulated benchmarks; five other open-weight models of similar size did not complete the original discovery loop; whether gains 'carry over to other compact models and to real robots remains to be tested'; a gap to frontier proprietary models remains.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="margin"></a>
- **[MARGIN: A Risk-Aware Agent for Robot Program Refinement](https://arxiv.org/abs/2611.32093)**
  Tsinghua University; Peng Cheng Laboratory; Southern University of Science and Technology; Institute of Automation, CAS · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32093)]  
  Adds risk-aware refinement to agentic robot-program debugging once binary success saturates: the authors' ASPIRE reproduction with Opus 5.5 'succeeds in 3,927/4,000 LIBERO-Pro held-out episodes for a success rate of 98.175%', yet dev-perfect programs still cause 53 of 73 failures. 'The near-miss margin predicts held-out failures with an AUC of 0.774', and margin-guided repair 'reduces executed control steps by 10.7% and 15.0%' on LIBERO-Pro and '18.0–20.0% on LIBERO-90 and Robosuite'; safe racing cuts candidate-evaluation episodes by 53.5% with identical selections.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Claude Opus 5.5 coding worker (ASPIRE reproduction) writes robot programs over perception, grasp-synthesis and motion-planning tools; after development success saturates, MARGIN ranks programs by near-miss margin (step budget left in the slowest successful development rollout), asks the worker for repairs, and accepts only revisions that keep development success and raise the margin · **Eval:** sim · **Judged by:** benchmark success check (LIBERO-Pro / LIBERO-90 / Robosuite) on held-out and fresh seeds; acceptance uses development seeds only · **Trials:** LIBERO-Pro: 80 tasks, held-out seeds 1–50 (4,000 episodes) plus fresh seeds 101–130; repairs on 37 tasks over two rounds (74 sessions); also 90 LIBERO-90 and 7 Robosuite tasks · **Speed/cost:** 'Repairing a program costs $4.4–6.0 per task, compared with $12.5–15.8 for the ASPIRE discovery campaign'; $338 total refinement</sub>  
  ⚠️ <sub>No dedicated limitations section. Gains are mostly in execution length: held-out success moves only 'from 94.0% to 94.8% in round 1 and from 97.5% to 97.7% in round 2' on the refined tasks. Simulation only, 1000-step horizon; baseline LIBERO-Pro scores in the comparison table are taken from the cited papers. Builds on the authors' reproduction of ASPIRE (official Opus 5.5 ASPIRE: 98.75%).</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="wsp-robot-repair"></a>
- **[Weight-Space Programming for Targeted Repair of Robot Foundation Models](https://arxiv.org/abs/2611.31715)**
  Siemens Research · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31715)]  
  An LLM agent repairs recurring π0.5 failures by editing about 6,000 of 3.35 billion parameters. 'Three of the five fixes clearly worked on unseen scenes': hammer 56.5% → 70.5% (200 scenes), bell 87.3% → 96.7% (300 scenes), and on an already task-fine-tuned basket checkpoint 67.7% → 84.4% across 505 scenes. Sign-reversed edits recreated the targeted failure and random edits 'made no consistent difference'.  
  <sub>**Model:** Claude Opus 5.5 · **Below it:** trained by the agent · **Interface:** Claude Opus 5.5 with tool access runs the π0.5 policy server in RoboTwin 2.0, inspects actions and action-expert neuron activations, and directly rewrites connections to near-silent neurons so a corrective movement fires in the diagnosed failure state; no demonstrations, fine-tuning or gradient updates; the edited π0.5 is the policy · **Eval:** sim · **Judged by:** simulator success on new seeded scenes against a pass mark set in advance; failures identified from the simulator's exact measurements · **Trials:** held-out scenes: 200 (beat_block_hammer), 300 (click_bell), 200 (move_can_pot), 505 (place_mixed_objects_basket); paired with the unedited policy, plus random and sign-reversed controls</sub>  
  ⚠️ <sub>Authors: the approach 'worked best when the failure situation was recognizable and a simple correction could address it; it did not solve every failure' (move_can_pot 38% → 41%, not significant; turn_switch never reached held-out testing). Edits are task-specific and diagnosed using the simulator's exact measurements; simulation only. Short report (8 pages); the PDF's own title differs from the arXiv title. arXiv v2 (2026-11-25) retitled the paper; the earlier title was 'Sparks of Weight-Space Programming for Robot Foundation Models'.</sub>  

<a id="reset-one-demo"></a>
- **[RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments](https://arxiv.org/abs/2611.31894)**
  CUHK, CUHK-Shenzhen, Nankai University, HKUST · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31894)] [[Project](https://zainzh.github.io/RESET)]  
  'On 8 manipulation tasks, each rebuilt from one real demonstration, RESET achieves 97% average success on unseen layouts in simulation, whereas zero-shot code reaches 27%, per-task fine-tuned pi0.5 policies 31%, and Diffusion Policy 50%.' On real robots 223 of 280 trials succeed (80%; fixed-base 210 of 240), with Unitree G1 lowest at 13/40.  
  <sub>**Model:** Claude Opus 5.5 (Claude Code), GPT-6 Astra (asset rebuild) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** From one real demonstration, rebuild a MuJoCo world and a frozen read-only success criterion, check it by open-loop replay, then Claude Code evolves white-box task graphs and skill code from per-node failure evidence; frozen code is deployed with zero runtime LLM calls · **Eval:** sim+real · **Judged by:** read-only scorer derived from the demonstrated final state (criterion confirmed once per task by a person); real-robot judge not stated · **Trials:** sim: 8 tasks × 50 unseen layouts; real: 10 trials per task, 280 trials on 4 robots · **Speed/cost:** zero runtime LLM calls</sub>  
  ⚠️ <sub>Authors: targets 'rigid, articulated, and quasi-static sweeping tasks, not deformable cloth or dynamic throwing'; contact-topology changes are beyond parameter randomization; practice does not model the humanoid's whole-body controller; Examine is a check, not a guarantee, and missed three enlarged worlds.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="real2worlds2real"></a>
- **[Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation](https://arxiv.org/abs/2611.31098)**
  NVIDIA · UC Berkeley · UIUC · CMU · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31098)] [[Project](https://real2worlds2real.github.io)]  
  A GPT-6 Astra-powered agent turns real videos into digital twins and cousins, then develops policies in them for real deployment. Real dexterous robot (30 trials/task): 100.0% / 90.0% / 73.3% / 100.0% on Lift/PickPlace/Nut/Cup vs ASPIRE 90.0/86.7/63.3/80.0. On LIBERO-Pro Long with agent-written control scripts, 'as the library grows from 0 to 136 skills ... overall success rises from 52.9% to 82.2%'.  
  <sub>**Model:** GPT-6 Astra · **Below it:** trained by the agent · **Interface:** General-purpose coding agent with a skill-guided tool-orchestration harness writes Blender scripts and physics calibration to build digital twins/cousins, then writes code-as-policy programs (grasp + cuRobo/MPC), RL rewards, or trains ACT / Diffusion Policy with DAgger and RL decorators; distilled 'personal skills' are reused across tasks · **Eval:** sim+real · **Judged by:** real: not stated; LIBERO-Pro: benchmark checker on 50 held-out initial states · **Trials:** real: 30 trials per task per method (Dexmate robot with Sharpa hands); LIBERO-Pro Long: 20 tasks × 50 held-out initial states · **Speed/cost:** world building for held-out lemon-cutting task: 28.1M → 13.9M tokens with skill reuse</sub>  
  ⚠️ <sub>No limitations section. Real-robot policies are learned ACT/RL-decorator policies the agent trains, initialized from 60 real demonstrations; the frontier model is not in the runtime loop. LIBERO-Pro 82.2% appears to select the best candidate program ('Even the mean over all candidate programs, without selecting the best, rises from 44.1% to 69.1%'). Real-world judge not stated; no latency or dollar cost reported.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="reweave"></a>
- **[ReWeave: Emergent Physical Task Topologies for Embodied Harness Optimization and Cross-Task Meta-Distillation](https://arxiv.org/abs/2611.31053)**
  Zhejiang University; Stanford University; Tsinghua University; AGIBOT Innovation · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31053)] [[Project](https://xuyicheng-zju.github.io/ReWeave/)] [[Code](https://github.com/xuyicheng-zju/ReWeave)] ![stars](https://img.shields.io/github/stars/xuyicheng-zju/ReWeave?style=flat-square&label=%E2%98%85)  
  Optimizes an LLM-controlled embodied harness without updating policy weights: 'ReWeave improves held-out success from 89.00% to 98.75% on LIBERO-PRO and from 25.50% to 58.25% on RoboDojo' (RoboDojo Score 63.43), and finds retained progress in 89% of 159 failed RoboDojo development trials. On eight unseen LIBERO-PRO tasks the shared harness reaches 51.3% vs 41.3% for direct distillation, 75.0% after continual learning. On the real G2, sorting rises from 20% to 80% and pouring/plugging (frozen VLA) from 40% to 60% and 50% to 70%.  
  <sub>**Model:** GPT-6 Astra (low), GPT-6.1 Sol (xhigh), GPT-6.1 Terra (high), Claude Sonnet 5.5, DeepSeek V4.1 Flash · **Below it:** frozen learned policy · **Interface:** Inner LLM controller acts as the policy through a harness (context, workflows, control loop) over a frozen π0.5 VLA, SAM3 perception and Cartesian/IK primitives; an outer LLM agent revises the harness offline between episodes, guided by an emergent task topology that re-scores archived trials · **Eval:** sim+real · **Judged by:** official benchmark success labels (sim); real: on-site operator using physical endpoint criteria · **Trials:** LIBERO-PRO 80 tasks and RoboDojo 42 tasks: seed 0 for development (up to 10 rounds per task), held-out seeds 1–10; real dual-arm G2: 10 trials per task and harness version · **Speed/cost:** real G2 sorting episodes 504.3 → 402.1 s; offline tokens reported, e.g. 41.72 M for eight-source distillation</sub>  
  ⚠️ <sub>Authors: 'Topology inference depends on observable traces, and ambiguous contacts can delay edge resolution. Optimization requires physical trials and model calls. Agent reasoning adds execution latency, limiting use in time-sensitive settings; transfer remains uneven across the hardest tasks.' Harness is optimized per task on seed 0 before held-out testing; comparisons are against the authors' own seed harness H0 rather than re-run external systems; archived LIBERO-PRO development records contain simulator state used for post-hoc reference predicates (withheld from scorer and optimizer). Real-robot results are 10 trials per task.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="navrsi"></a>
- **[NavRSI: Recursive Harness Self-Improvement for Vision-and-Language Navigation](https://arxiv.org/abs/2611.27499)**
  Singapore Management University · Renmin University of China · Fudan University · Nanjing University of Science and Technology · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27499)] [[Project](https://daiguangzhao.github.io/NavRSI/)]  
  Vision-and-language navigation, not manipulation: a frozen frontier LLM steps a robot with primitive actions from one RGB camera, and a designer LLM recursively rewrites the harness. With GPT-6-Astra it reaches 85.64 SR on the full R2R-CE val-unseen split, '+4.13 SR over NavGPT-3, which pairs the same LLM with an 8B model'; the same harness beats native harnesses of four vendors by up to 11.3 SR. On a Unitree G1 humanoid: '48 SR against 36 for NavGPT-3 and 16 for Open-Nav'.  
  <sub>**Model:** GPT-6-Astra, GPT-6-Luna, GPT-5.6-Sol, GPT-6.1-Terra, GPT-6.1-Sol, GPT-6.2-Sol, GPT-6.2-Astra, Claude Sonnet-5, Claude Opus-5, Claude Opus-5.5, Claude Fable-5, Claude Fable-5.2, Gemini-3.8-Flash, Gemini-4-Hydrogen, Qwen3.7-Flash, Qwen3.8-Flash, Qwen3.8-27B · **Below it:** none · **Interface:** Frozen navigator LLM calls two tools, observe (single forward RGB view) and step (list of primitive actions: forward 0.25 m, turn 15°, STOP); a separate designer LLM (GPT-6-Astra in Codex CLI) rewrites the harness code over 8 RSI rounds using simulator diagnostics the navigator never sees · **Eval:** sim+real · **Judged by:** VLN-CE standard metrics in simulator (NE/OSR/SR/SPL); real-world judging not stated · **Trials:** R2R-CE-100: 3 runs per LLM; full R2R-CE and RxR-CE val-unseen splits; NavRAG-CE 100 episodes × 3 runs; real: 25 instructions × 4 runs on Unitree G1 · **Speed/cost:** RxR-CE mean 312.8 s per episode (vs 333.2 s NavGPT-3, 434.8 s MIP/Codex CLI); $0.424 per RxR-CE episode with GPT-6-Astra (vs $0.562 NavGPT-3, $1.086 MIP)</sub>  
  ⚠️ <sub>No limitations section. Navigation only; authors list extending 'to more embodied tasks beyond navigation' as future work. The full R2R-CE split includes the development set used for harness selection (held-out 537-episode comparison reported separately). Real-world run is 25 instructions × 4 runs with no stated judge. Source code 'will be released'.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="embodied-harness"></a>
- **[Embodied-Harness: Towards Recursive Self-Improvement for Robotic Manipulation](https://arxiv.org/abs/2611.27689)**
  Zhejiang University · Huazhong University of Science and Technology · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27689)]  
  Actor/Reflector dual-agent harness around a frozen GPT-6 Astra that refines its harness from execution evidence. RoboTwin 2.0 C2R: 82.4% with zero demos, 'surpasses RoboDawn by 29.2 percentage points' and beats GigaBrain-0.7 (67.9%) and PrismWAM (75.5%); RoboSPA-Spatial L5 94.0%, RoboSPA-Long 59.5%, RMBench 94.4%. Real Piper arm: 'average success rate of 96.7% versus 40.0%' for π0.5.  
  <sub>**Model:** GPT-6 Astra · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Actor emits one of five control commands (move, rotate, point, gripper, home) with grounded arguments per step; harness converts to an SE(3) target pose and solves IK; a Reflector (same frozen model family) diagnoses each attempt and updates the harness guidance and hierarchical memory · **Eval:** sim+real · **Judged by:** benchmark success checks (RoboTwin 2.0, RoboSPA, RMBench); real-world judging not stated · **Trials:** 10 episodes per task on RoboTwin 2.0 (50 tasks), RoboSPA and real tasks (3 tasks, Piper arm); 20 per task on RMBench (9 tasks); max 45 interaction rounds per episode</sub>  
  ⚠️ <sub>No limitations section; authors' future work: 'experience transfer across tasks and embodiments and more efficient execution and reflection.' Headline numbers are after 4 harness-refinement rounds ('From round 0 to round 4, success rates increase from 59.2% to 82.4% on RoboTwin 2.0 C2R'), and the paper does not state a separate train/test split for refinement, so the 'zero-shot' comparison with RoboDawn is not like-for-like. Baseline numbers appear to be taken from prior reports. No latency, cost or code reported; real-world judge not stated.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="evoter"></a>
- **[EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection](https://arxiv.org/abs/2611.27797)**
  Institute of Automation, Chinese Academy of Sciences · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27797)] [[Project](https://evoter-project.github.io/)]  
  A frozen gpt-6.1-sol agent orchestrates a frozen VLA and analytic tools, and evolves a tool-use skill library that is kept only when complete-task validation success rises. RoboCasa365 Target50: 'from a pre-evolution baseline of 53.60% to 80.40%', vs Xiaomi-Robotics-1 57.40% and Harness VLA 59.20%. Real Franka long-horizon: 4/5, 5/5, 5/5 after real-world evolution vs 1/5 each by direct transfer.  
  <sub>**Model:** gpt-6.1-sol · **Below it:** frozen learned policy · **Interface:** Codex-based agent selects one tool call per step (segmentation, detection, grasp generation, cuRobo motion planning, low-level control, a frozen VLA: Xiaomi-Robotics-1 in sim, a π0.5-based policy and Tether on the real robot) guided by a skill library; Explorer/Diagnoser/Validator roles (same frozen model) evolve the library, accepting revisions only on higher validation success · **Eval:** sim+real · **Judged by:** 'externally evaluated task outcome' (RoboCasa365 checker in sim); real-world judge not stated · **Trials:** Sim: RoboCasa365 Target50 (50 tasks), 3 evolution rounds × 5 exploration seeds and 5 validation seeds per task, frozen test set disjoint; real Franka: 5 test trials per task (3 short-horizon, 3 long-horizon tasks) · **Speed/cost:** real-world development capped at 150 M total tokens per task; e.g. plate transfer 103.45 M → 17.58 M total tokens with sim initialization</sub>  
  ⚠️ <sub>Authors: 'Future work will streamline validation, reduce reliance on privileged simulation feedback, and broaden evaluation across tasks and embodiments.' Diagnoser can use privileged simulator state after stagnation (execution and validation use only ordinary tools). External baselines are 'taken from the cited sources'; Composite-Unseen 'development episodes ... may contribute to skill evolution'. Two-cup hanging needed 'a high-level hint' from humans. Real-world tests are 5 trials per task.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="unicraft"></a>
- **[Alignment Drives Reuse: Learning Generalizable Robot-Use Agents from Heterogeneous Experience](https://arxiv.org/abs/2611.26376)**
  The University of Sydney · Nanjing University · *Paper* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.26376)]  
  One shared skill library refined across LIBERO-PRO, RoboTwin 2.0 and RoboCasa365 (6 embodiments) with no demos or weight updates; pooled unseen success improves 'by 9-28 percentage points on LIBERO-PRO'. GPT-6 Astra reaches 86.00 on LIBERO-PRO unseen tasks (X-VLA 96.00). With frozen skills, zero-shot on RoboDojo: 'Overall success is 54.8%'.  
  <sub>**Model:** GPT-6 Astra, Gemini 3.8 Flash, DeepSeek-V4.1-Flash, transfer: GPT-6.1 Sol, GPT-6.1 Terra, MiniMax M3.1 Flash · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Agent in a Codex harness writes scripts against a shared skill / device-API package; a batch-level Reviser revises the shared skills and the orchestration policy from rollout feedback · **Eval:** sim · **Judged by:** native benchmark success checks · **Trials:** 2,700 learning rollouts per agent model; 5 rollouts per evaluation case</sub>  
  ⚠️ <sub>Authors: different auxiliary tools across methods limit comparability; only high reasoning effort and 3 epochs assessed because of cost; RoboCasa composite tasks remain low; validated revisions can regress.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="lexp"></a>
- **[Learning from Physical Experience:Context-Space Adaptation for Robotic Manipulation](https://arxiv.org/abs/2610.41320)**
  CUHK / xdof.ai · *Paper* · 2026-10-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.41320)] [[Project](https://hatty-z.github.io/LearnFromExperience/)]  
  GPT-6 Astra as a direct bimanual policy that learns from physical experience in context. Across 12 real tasks LEXP reaches 23/36 (63.9%) vs 19/36 (52.8%) with memory alone and 2/36 (5.6%) for vanilla Astra. With memory only, Opus 5.5 gets 11/36 and Sol 5.6 0/36.  
  <sub>**Model:** GPT-6 Astra, Opus 5.5, Sol 5.6 · **Below it:** none · **Interface:** Actor emits absolute Cartesian pose / gripper tool calls per YAM arm with an intention note; a planner and an experience module write lessons back into its context; weights fixed · **Eval:** real · **Judged by:** human annotation against predefined completion criteria, independent of the actor's own declaration · **Trials:** 12 real tasks × 3 trials per condition (36), bimanual YAM</sub>  
  ⚠️ <sub>Authors: 'Bimanual coordination remains challenging, with no successful sweeping or towel-folding trials under any condition'; memory benefit is actor-dependent and varies across tasks. Three trials per task and condition. No latency or cost reported.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="recursia"></a>
- **[Learning to Compose: Recursive Self-Improvement of Shared Executable Stacks for Zero-Shot Long-Horizon Robot Manipulation](https://arxiv.org/abs/2610.24464)**
  — · *Paper* · 2026-10-17 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.24464)]  
  Treats the shared executable stack, not individual task programs, as the unit of self-improvement. Zero-shot on LIBERO-Pro Long it reaches 0.284 on Pos and 0.534 on Task, 5.8 and 15.1 points above ASPIRE. On three compositional tasks on a Franka FR3 it averages 66.7% vs 26.7% for a skill-document-only baseline.  
  <sub>**Model:** GPT-6 Astra (physical runs), Claude Opus 5.5 (low effort, verifier calls) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** A coding-agent proposer patches a shared executable stack (tools, skills with contracts, handoffs, verifiers) from source-task failure traces; validation gates decide what persists, and the frozen stack is reused on unseen compositions via declarative task adapters · **Eval:** sim+real · **Judged by:** official LIBERO-Pro evaluator (sim); manual assessment (real) · **Trials:** 500 episodes per axis on LIBERO-Pro Long; 10 trials per physical target task · **Speed/cost:** 5.20–7.22 min mean end-to-end per sim episode, depending on the inference driver</sub>  
  ⚠️ <sub>Authors: source-side improvement relies on simulator ground-truth diagnosis that may not exist on a real robot; no cross-embodiment test; the grasp backend differs from the ASPIRE configuration it is compared against, which limits fairness.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="scope-program-edits"></a>
- **[SCOPE: Selective Certification of Program Edits for Embodied Heuristic Learning](https://arxiv.org/abs/2610.23128)**
  Peking University · *Paper* · 2026-10-16 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2610.23128)] [[Code](https://github.com/VDIGPKU/SCOPE)] ![stars](https://img.shields.io/github/stars/VDIGPKU/SCOPE?style=flat-square&label=%E2%98%85)  
  On LIBERO-PRO SCOPE reaches 80.66 ± 1.46% overall, 6.51 points above ASPIRE with the same GLM-5.3-Flash backbone, and 84.48 ± 1.67% on Robosuite. On a Quanta X2 robot, frozen programs succeed in 40/60 trials vs 24/60 for ASPIRE.  
  <sub>**Model:** GLM-5.3-Flash (local) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** LLM program search repairs a robot program using failed and successful executions; stateful API replay certifies that edits keep selected past successes before they are accepted; the program is frozen for held-out evaluation · **Eval:** sim+real · **Judged by:** benchmark checkers (sim); held-out physical placements (real) · **Trials:** 3 learning-and-evaluation runs in sim; 20 held-out placements per real task (60 per method) · **Speed/cost:** several thousand US dollars estimated for the full experimental suite via hosted APIs</sub>  
  ⚠️ <sub>Authors: repeated language-model inference is costly; early candidate programs on physical robots can be unsafe and need human supervision. Baselines other than ASPIRE are point estimates under their original protocols.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="sear"></a>
- **[SEAR: Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792)**
  — · *Paper* · 2026-10-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.18792)] [[Project](https://sear.bot/)]  
  Asks 'is the agent really learning, or just trying more often?'. Controls separate retained experience from re-rolls, privileged state, budget, and luck. Control code and shared routines transfer; task-specific solutions don't. Models differ in whether they evolve best acting live or writing code. A text-only model keeps pace with a multimodal one.  
  <sub>**Model:** 7 frontier LMs · **Below it:** trained by the agent · **Interface:** Three modes on the same tools: code-as-policy, agent-as-policy (live in the loop), and auto-research (fine-tunes a VLA) · **Eval:** sim+real · **Judged by:** benchmark with controls · **Trials:** 330 sim + 5 physical tasks; >4 years of agent runtime</sub>  
  ⚠️ <sub>Real-robot gap between agent-designed practice and novel human-designed scenes.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="retrace"></a>
- **[ReTrace: Cross-Stage Failure Attribution for Self-Improving Robotic Manipulation](https://arxiv.org/abs/2610.15814)**
  Fudan University · *Paper* · 2026-10-11 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.15814)]  
  Self-improvement from autonomous physical interaction with no demos or weight updates; skills learned by Astra-high transfer to other models and effort levels. GPT-6 Astra-low improves from 0% to 80% on plug insertion and 0% to 100% on ball pouring; GPT-6 Sol-xhigh from 0% to 10% and 0% to 90%.  
  <sub>**Model:** GPT-6 Astra (high, learner), GPT-6 Astra-low, GPT-6 Sol-xhigh · **Below it:** none · **Interface:** Executor predicts action chunks for a Franka; an Attributor on the same model traces failures to earlier decisions and consolidates validated corrections into a text skill · **Eval:** real · **Trials:** 4 real tasks on Franka Research 3, 10 trials per task per configuration</sub>  
  ⚠️ <sub>Authors: plug insertion remains difficult for Sol-xhigh even with the skill, so benefits vary across executing models. Who judges success, latency and cost are not stated.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="physevo"></a>
- **[PhysEvo: Astra Can Act, Let It](https://arxiv.org/abs/2610.08995)**
  UCAS / CASIA · *Paper* · 2026-10-06 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.08995)]  
  Physical recursive self-improvement around one frozen model, with no weight updates or trained action policy. On 42 RoboDojo tasks: 68.14/100 score and 62.00% success on held-out layouts, vs 47.17% for RoboDawn's one-shot Astra agent. On 8 tasks challenging for direct Astra: 55.00% vs 1.25%. Real AgileX PiPER: 90.60/100 and 84.00% success across 25 trials on five tasks.  
  <sub>**Model:** Astra (frozen; task agent and meta-agent) · **Below it:** none · **Interface:** Task agent issues joint-level control_arms calls (12 joint targets + 2 grippers) or observation/geometry tools; a meta-agent on the same model revises tools, skills and diagnostic code between episodes · **Eval:** sim+real · **Judged by:** RoboDojo native evaluator (sim); authors' rubric (real) · **Trials:** 42 RoboDojo tasks × 5 held-out layouts; real: 5 tasks × 5 trials on AgileX PiPER</sub>  
  ⚠️ <sub>Each task keeps its own deployment version and task-specific skills; real-world runs continue skill revision between attempts. Baselines are taken from leaderboards and reports, not rerun. No latency or cost reported.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="real2gym"></a>
- **[Real2Gym: Building Gyms from Videos, Bringing Skills to Robots](https://arxiv.org/abs/2609.37089)**
  Shanghai AI Lab · SJTU · Zhejiang U · USTC · CUHK · HKU · *Paper* · 2026-09-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.37089)] [[Project](https://real2gym.github.io/)]  
  Turns human and robot demo videos into physics-validated sim gyms where a GPT-6 Astra code agent practises and accumulates skills, with no weight updates. 'outperforming GPT-6 Astra Direct Mode by 16.7% in success rate with approximately 74.9% fewer policy-execution tokens' in sim, 'while exceeding it by 33.3% in physical robot execution success rate across four tasks on a real Franka robot.'  
  <sub>**Model:** GPT-6 Astra (medium reasoning), baselines: GPT-6 Astra Direct Mode, GPT-5.6 Sol xhigh · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Agent writes an executable program per manipulation stage over segmentation, grasp-proposal and arm-control APIs; skills distilled from successes and failures guide later runs; sim and real share the interface · **Eval:** sim+real · **Judged by:** predefined completion criteria and human inspection · **Trials:** 24 reconstructed MuJoCo environments; real: 4 Franka tasks × 3 trials · **Speed/cost:** Tokens (M) DROID/EgoDex: with skills 0.51/0.49 vs GPT-6 Astra Direct 1.42/2.56</sub>  
  ⚠️ <sub>Authors: stage-level code 'lacks the local fine-grained reactivity required for highly constrained manipulation'; real tests only on Franka arms with parallel-jaw grippers, 3 trials per task; reconstruction fidelity is judged by GPT-6 Astra.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="gpt-policy"></a>
- **[In-Context Robot Learning with VLM Agents](https://arxiv.org/abs/2609.19138)**
  — · *Paper* · 2026-09-16 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2609.19138)] [[Project](https://cheng-haha.github.io/GPT-Policy/)] [[Code](https://github.com/cheng-haha/GPT-Policy)] ![stars](https://img.shields.io/github/stars/cheng-haha/GPT-Policy?style=flat-square&label=%E2%98%85)  
  In-context robot learning without gradient updates. Human video demos help even without action labels; aligned action references help further on contact-sensitive tasks.  
  <sub>**Model:** GPT-6 Astra and others · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Context compiler → VLM proposes robot-tool actions → constrained controller verifies and executes · **Eval:** real</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="aspire"></a>
- **[ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272)**
  NVIDIA GEAR · *Paper* · 2026-06-30 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2607.00272)] [[Project](https://research.nvidia.com/labs/gear/aspire/)] [[Code](https://github.com/NVlabs/ASPIRE)] ![stars](https://img.shields.io/github/stars/NVlabs/ASPIRE?style=flat-square&label=%E2%98%85)  
  Continual code-as-policy learning. With Claude Opus 5.5 it nearly saturates benchmarks: 99% on all 80 LIBERO-Pro tasks, 100% on representative Robosuite and BEHAVIOR-1K tasks. Performance scales with the underlying frontier model. Skills found in sim transfer to the real robot.  
  <sub>**Model:** Claude Opus 5.5 (best), other frontier models · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Code-as-policy with closed-loop execution traces, a growing skill library, and evolutionary program search · **Eval:** sim+real · **Judged by:** benchmark checkers</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="insight-steerable-vla"></a>
- **[InSight: Self-Guided Skill Acquisition via Steerable VLAs](https://arxiv.org/abs/2606.24884)**
  Stanford · Princeton · NASA JPL · *Paper* · 2026-06-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2606.24884)] [[Project](https://insight-vla.github.io/)]  
  A frontier VLM teaches a VLA new primitives. Acquired skills reach '92% twist and 96% pour success, compared with 32% and 16% for CaP-X' using the same VLM; composing both into a 14-primitive task reaches '80% end-to-end success vs. 4% for CaP-X'.  
  <sub>**Model:** Gemini 3 Flash · **Below it:** trained by the agent · **Interface:** VLM segments demos into primitives, flags primitives the VLA lacks, drives single-axis controller motions to acquire them and checks success from images; successes are distilled into a primitive-steerable π0.5 that the VLM then sequences · **Eval:** sim+real · **Judged by:** ground-truth state (sim); human against binary criteria (real); VLM filters acquisition rollouts · **Trials:** 25 trials per method (real twist / pour / composition)</sub>  
  ⚠️ <sub>Authors: new-primitive execution restricted to single-axis motions; only successful rollouts are used; 'manual environment resets are still necessary in this work'.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="enpire"></a>
- **[ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980)**
  NVIDIA GEAR · *Paper* · 2026-06-18 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2606.19980)] [[Project](https://research.nvidia.com/labs/gear/enpire/)] [[Code](https://github.com/NVlabs/ENPIRE)] ![stars](https://img.shields.io/github/stars/NVlabs/ENPIRE?style=flat-square&label=%E2%98%85)  
  The frontier agent does not act as the policy; it is the researcher that trains a fast System 1. It reaches 99% success on dexterous real tasks (pin-box organizing, zip-tie fastening, tool use).  
  <sub>**Model:** frontier coding agents · **Below it:** trained by the agent · **Interface:** Harness with Environment (auto reset and verify), Policy Improvement, Rollout (robot fleet), and Evolution (agent edits training code) modules · **Eval:** real · **Judged by:** automatic verifier</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

**Cross-listed here:**

- ↪ **[Robot Daily Exam (RDE)](#robot-daily-exam)**: Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[EDIT](#edit-weight-space)**: Large Language Models Can Edit Robot Policies in Weight Space <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[Kinex](#kinex)**: Kinex: One Self-Improving Agent for Every Robot <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[e2RUA](#e2rua)**: e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[BennuFork (Sprout-and-Graft)](#bennufork)**: BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Genie Master-Harness](#genie-master-harness)**: Genie Master-Harness: An Embodied Continual Harness for Persistent Multi-Robot Work <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[AgentHOI](#agenthoi)**: AgentHOI: A Promptable Agentic Framework for Robust Humanoid-Object Interaction <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[CARE-VLA](#care-vla)**: CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[PAT](#pat-local-agent)**: PAT: A Local Physical Agent That Teaches Its Own VLA <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[TouchMem](#touchmem)**: TouchMem: Improving Embodied Coding Agents with Tactile Memory <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[SCAR](#scar)**: SCAR: Stage-Contracted Adaptation and Refinement of Executable Code Policies for Robot Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[STRING](#string)**: STRING: A Schema-Thinking Robot Agent That Learns from Embodied Experience in a Multiphysics World <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[RoboAgentLab](#roboagentlab)**: RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[EVA (virtual-to-real agents survey)](#eva-self-improving-embodied-agents)**: Self-Improving Embodied Agents: Making the Leap from Virtual to Real Worlds <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[Predictive Code Worlds (PCW)](#predictive-code-worlds)**: Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[LEAF](#leaf)**: LEAF: Do Agent-as-Policy Robots Notice and Fix Their Own Failures? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[X-Harness](#x-harness)**: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[RegHarness](#regharness)**: RegHarness: Regulating What Code-as-Policy Agents Keep from Steps to Skills <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[SOLVE](#solve)**: SOLVE: Sparse, Ordered Keyposes Make LLM Agents Versatile and Efficient Robot Manipulator <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[Boundary-Aware Policy Learning](#boundary-aware-policy)**: Boundary-Aware Policy Learning for Agent-Orchestrated Robot Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[PyRUA-Dex](#pyrua-dex)**: PyRUA-Dex: Learning Programmatic Policies for Dexterous Bimanual Manipulation with Coding Agents <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Agent on Guard (AoG)](#agent-on-guard)**: Agent on Guard: Self-Improving Runtime Intervention for Robust Robotic Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[EvoMisty](#evomisty)**: EvoMisty: Building, Optimizing, and Evolving Capabilities on a Social Robot <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[SuperNav-1.5](#supernav-1-5)**: SuperNav-1.5: Structured Spatial Memory For Agentic Navigation Systems <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[γ-Scape](#gamma-scape)**: $γ$-Scape: An Agent-Centric World for Mobile Embodied Intelligence <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[A²-VLA](#a2-vla)**: A$^2$-VLA: Adapting Vision-Language-Action Policies to New Tools through Agentic Affordance Discovery <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[InteractVLA](#interactvla)**: InteractVLA: Turning VLAs into Interactive Tools for Agentic Robotic Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[ATLAS](#atlas)**: ATLAS: Agentic Harness for Whole-Body Intelligence from Human Video <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[ACE-CaP-0](#ace-cap-0)**: ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[AMP1](#amp1)**: On Agentic Manipulation Policies <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[HarnessPAI](#harnesspai)**: HarnessPAI: An Evolving Harness for Physical AI <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[RACaP](#racap)**: RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning <sub>(listed under [Making It Fast & Cheap](#fast))</sub>
- ↪ **[HuGo](#hugo)**: HuGo: LLMs as Whole-Body Policy Code Designers for Humanoid Loco-Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[AquaCap](#aquacap)**: AquaCap: A Training-Free Underwater Embodied Agent with Code-as-Policy <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[AGP](#agent-as-policy)**: Agent as Policy for Robotic Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Push-T, revisited](#push-t-agentic)**: Revisiting the "Push-T" Robot Manipulation Task with Agentic Robotics <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[CoEnv / CoEx](#coenv-coex)**: CoEnv: Code-Driven Exploration in Real-to-Sim Digital Twins for Multi-Arm Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>

</details>

<a id="fast"></a>
## ⚡ Making It Fast & Cheap

*Latency and dollar cost are the main open problem. Distillation into small models, open-weight harnesses, asynchronous planning/execution. Thin on purpose: this is the research gap.*

<details open><summary><b>18 entries</b> + 26 cross-listed</summary>

<a id="specrua"></a>
- **[SpecRUA: Speculative Robot-Use Agents](https://arxiv.org/abs/2612.14929)**
  Nanjing University; UC San Diego · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.14929)] [[Project](https://lamda-effml.github.io/blogs/specrua/)] [[Code](https://github.com/LAMDA-effML/SpecRUA)] ![stars](https://img.shields.io/github/stars/LAMDA-effML/SpecRUA?style=flat-square&label=%E2%98%85)  
  A speculation layer for robot-use agents: a fast local drafter overlaps read-only tool calls with the target LLM's reasoning and with robot execution, while the target commits every action. 'SpecRUA reduces the end-to-end latency by up to 19.0% and the output tokens of the LLM by up to 20.3%, with comparable task success rates'; success rises from 82.1% to 87.9% on LIBERO-Pro and 73.3% to 80.7% on RoboTwin vs the ORA harness with DeepSeek-V4.1-Flash.  
  <sub>**Model:** DeepSeek-V4.1-Flash (open; target, via remote API), Qwen3.6-35B-A3B FP8 (open; local drafter, thinking disabled) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** The target LLM runs the unchanged ORA (preview) ReAct-style harness: per round it issues one read-only perception/geometry tool call (e.g. grounding, grasp planning) or one action tool call (end-effector motion / grasp_execute) executed by low-level controllers. A local drafter runs alongside: it predicts and executes grounding calls at phase boundaries, prefetches grasp planning, prepares placement queries while the robot moves and completes them on the new observation, and appends an unexecuted pre-grasp action draft that the target can adopt, modify or ignore; 'every action is still committed by the target'. · **Eval:** sim · **Judged by:** official success check of each benchmark (LIBERO-Pro, RoboTwin 2.0) · **Trials:** Main: LIBERO-Pro 240 cases (80 tasks x 3 seeds; 30 cases from each of 8 Swap/Task suites) and RoboTwin 2.0 150 cases (50 tasks x 3 seeds); ablations on disjoint splits of 160 (LIBERO-Pro) and 100 (RoboTwin) cases · **Speed/cost:** Estimated end-to-end latency per episode: LIBERO-Pro 644.2 s vs ORA 795.0 s; RoboTwin 941.6 s vs 1145.7 s (raw wall-clock 628.4 vs 776.9 s and 959.9 vs 1190.3 s)</sub>  
  ⚠️ <sub>Simulation only (MuJoCo LIBERO-Pro, RoboTwin 2.0); no real-robot runs. Headline latency is an estimate, not raw wall-clock: remote API time is replaced by token-based durations (8,440.21 prefill / 180 decode tokens/s) and simulated motion time by physics-engine motion duration (raw wall-clock reductions of 19.1%/19.4% are reported alongside). The baseline loop is sequential (robot idle while the LLM reasons). Episodes still take many minutes (LIBERO-Pro median 420.6 s, P90 1570.9 s). LIBERO-Pro evaluation is a 240-case subset of the Swap and Task suites. Placement check 'does not explicitly consider the rotation of the end-effector ... we leave a rotation check for future work'. No limitations section.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="robolive"></a>
- **[RoboLive: Real-Time Robot Manipulation with Vision Language Models through Latent Grounding](https://arxiv.org/abs/2612.15093)**
  University of Illinois Urbana-Champaign · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.15093)] [[Project](https://robolive-latent2target.github.io/)]  
  A frozen VLM composes motion blocks while a small probe reads continuous targets from its attention after one prefill, driving a 20 Hz controller without pausing. 'On LIBERO-PRO evaluated without pausing the simulator, RoboLive succeeds 6 times faster than the strongest robot use agent baseline': 69.0% and 80.2% within 20 s and 50 s (no baseline solves an episode) and 84.1% at 500 s vs 78.0% for CaPtain. 'RoboLive achieves an average success rate of 32.3% on moving episodes' where no agentic baseline succeeds, and on a real xArm6 'RoboLive succeeds in 24 of 25 trials'.  
  <sub>**Model:** Qwen3.8-Flash-Next (frozen) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** At events the frozen VLM emits at most five motion blocks as one line of constrained-decoded JSON (e.g. [{"grasp": "black bowl"}, {"place": "plate"}], <=80 tokens). Separately, 4-5 times per second one prefill of the same VLM (no decoding) yields attention maps from which a 0.22M-parameter convolutional probe (trained on simulator-labelled reads from LIBERO reset seeds 0 and 1) predicts the target pixel; depth lifts it to 3-D. A 20 Hz controller servoes toward the latest target and runs programmed grasp/place/push blocks, checking outcomes from finger gap and depth. · **Eval:** sim+real · **Judged by:** LIBERO-PRO success (goal first holds before budget); RoboLab's own success predicate; real xArm6 trials counted by the authors · **Trials:** LIBERO-PRO: 300 episodes (Spatial/Object/Goal suites x base + 4 perturbations), each cell mean of three runs; moving-object benchmark: 20 tasks, 40 episodes per speed, four full-system runs; RoboLab: 8 conjunction tasks; real xArm6: 5 tasks x 5 trials = 25 per system · **Speed/cost:** median time to success 11.7 s on LIBERO-PRO (baselines 68.7-356.5 s); grounding probe 0.19 s per read (box decoded as text 3.3 s); real-robot tasks 13.4-38.2 s wall clock; 'decoding roughly 1.4k tokens per success' on LIBERO-PRO</sub>  
  ⚠️ <sub>The probe is trained with target pixels 'projected from the simulator's state' on LIBERO scenes (evaluated on unseen reset seeds and suites), so it is task-domain supervised, not purely zero-shot; motion blocks are programmed controllers and targets rely on depth. Moving-object success stays modest (32.3%; 7.0/40 at 1.5x speed). RoboLab comparison is 8 tasks (6/8) against VLA numbers 'reported by RoboLab'. Real-robot evaluation is 5 trials per task against agentic baselines only (MotorMind 25/25 but 101.0-348.0 s; ASPIRE 13/25; CaP-X no success within 1300 s). The SAM 3 swap ablation on LIBERO-PRO is 'a single run'. No limitations section.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="phycoder"></a>
- **[Phycoder: Physical Coding Model via Efficient Reinforcement Learning for Generalizable and Native Robot-Use](https://arxiv.org/abs/2612.15470)**
  Tsinghua University; Manifold AI; Zhongguancun Academy; Xi'an Jiaotong University · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.15470)] [[Project](https://manifoldai-research.github.io/phycoder/)] [[Code](https://huggingface.co/manifoldai-research/phycoder)]  
  Online RL (SPARK) turns the open Qwen3.8-27B base into a native robot-use agent emitting 6-DoF waypoint chunks from a bounded Markov prompt, with zero demonstrations. 'Trained from the Qwen3.8-27B base model across all 40 LIBERO tasks from Step 0, Phycoder surpasses PEAR at 75.0% versus 74.4% in 3.1k H100 GPU-hours, using over 10x less compute, 6.8x fewer interaction rounds, and zero context overflow. It further reaches 72.5% zero-shot on LIBERO-Plus' and 62.4% vs 62.1% on LIBERO-Pro; a warm-started, continued-RL checkpoint reaches 81.35% on LIBERO and 72.34% on LIBERO-Pro.  
  <sub>**Model:** Phycoder (RL-trained from Qwen3.8-27B) (open), Qwen3.8-27B (open, base) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Each turn the model reads a constant-size prompt (live main + wrist RGB, end-effector pose and gripper state, optional initial anchor view, and a text ledger of simulator-verified execution receipts), reasons in native <think>, writes a memory slot, and emits an executable multi-waypoint 6-DoF chunk [(x,y,z,g),...] in the robot's URDF base frame, executed via inverse kinematics; the environment returns measured displacement, gripper state, contact indicators and the next RGB. No external 3D tools. · **Eval:** sim · **Judged by:** binary simulator success predicates (LIBERO); LIBERO-Pro and LIBERO-Plus zero-shot · **Speed/cost:** 2.89 rounds per win vs PEAR 19.7 (LIBERO); prompt below 14k tokens, peak 9.4k; no wall-clock latency reported; training: 3.1k H100 GPU-hours vs 33k for PEAR</sub>  
  ⚠️ <sub>Simulation only; no real-robot results (cross-embodiment transfer to TwoArmLift is simulated). Margins over PEAR are small on LIBERO (75.0 vs 74.4) and LIBERO-Pro (62.4 vs 62.1), and Phycoder trails PEAR on Object (95.0 vs 97.0) and Long (47.5 vs 53.2); the source of the PEAR numbers is not stated. Evaluation episode counts are not reported. Receipts include simulator-measured contact indicators and displacement. The 81.35%/72.34% results come from 'a warm-started Base manipulation checkpoint', not the from-zero run. No limitations section.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="flashrua"></a>
- **[FlashRUA: Slow-Early, Fast-Late Robot-Use Agents via Amortized Action Queues and Quick Preemption](https://arxiv.org/abs/2612.13580)**
  Shanghai Jiao Tong University; Zhongguancun Academy · *Paper* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.13580)]  
  Decouples motion from stopping: a coding planner picks short velocity micro-actions and a fast VLM only decides when to stop. On all 10 libero_spatial tasks with RGB and proprioception only, FlashRUA with a local RoboBrain2.0-7B Spotter 'achieves 60.0% (6/10) success (3.0x Step-Wise RUA) at 3.15x lower wall time (427.0 s vs. 1343.6 s)'; the cloud GPT-6.2 Sol Spotter and a clock-only control both score 50.0% (5/10). v2 (2026-12-09, retitled) adds multi-stage Action Queues and a ternary GO/PASS/ABORT Spotter: it 'compresses physical 3-disk Tower of Hanoi from 82 to 5 wakeups (5.60x faster with visual monitoring), cuts wakeups by 2.77x and wall time by 2.13x across libero_10 and RoboSuite 1.4.1 against Step-Wise RUA'.  
  <sub>**Model:** GPT-6.2 Astra (planner, medium, via Codex), GPT-6.2 Sol (cloud Spotter, low), RoboBrain2.0-7B (local Spotter, open) · **Below it:** none · **Interface:** Slow Planner (GPT-6.2 Astra) sees two 256x256 RGB views plus proprioception at stop boundaries and either selects a registered micro-action or generates a new 3-10 line end-effector-velocity loop (AST-sandboxed; literals lifted into parameters, so the library converges to move_ee_open, close_gripper_hold, move_ee_closed); while it runs, a Quick Spotter VLM watches the live RGB stream and emits a 1-token GO/STOP that preempts the motion · **Eval:** sim · **Judged by:** LIBERO check_success() predicates (simulator) · **Trials:** 10 libero_spatial tasks, initial-state index 0, one episode per task per method (single seed); 400-step budget · **Speed/cost:** 427.0 s mean episode wall time with the local Spotter (Step-Wise RUA 1343.6 s, Clock-Only 337.9 s, cloud Spotter 821.7 s); local Spotter 0.70 s per call vs cloud 7.42 s per decision</sub>  
  ⚠️ <sub>Authors: 'single-seed evaluation across the 10 libero_spatial tasks yields a descriptive 1-task margin over B2 (6/10 vs. 5/10)'; the simulator 'pauses at checkpoints (sync_poll)' to wait for the Spotter, and 'physical validation on a 20-50 Hz robot ... is required'; lifting covers only translational micro-actions and gripper holds. The clock-only baseline is faster (337.9 s). Prompt includes calibrated displacement scale and 'rim-held object centering over the target plate'. Simulation only. v2 changed the title and framing; the v2 Tower of Hanoi and libero_10/RoboSuite results are quoted from the abstract only.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="ruacc-3d"></a>
- **[RUAcc-3D: Toward Practical Robot-Use Agents via Chip and Harness Co-Design](https://arxiv.org/abs/2612.11103)**
  Shanghai Artificial Intelligence Laboratory; LibSemi AI; Shanghai Jiao Tong University; CUHK · *Paper* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.11103)]  
  Profiles an open-weight robot-use agent: 'roughly 80% of total time spent in single-stream token decoding', then co-designs a simulated accelerator and a tool layer. The tool layer 'raises RoboDojo leaderboard success rate from 11.1% to 29.4% while cutting decode tokens per success by 65%' (LIBERO-Pro 83.0% → 85.3%); with the chip, time per success drops 'from about 160 minutes on the official API to about 8 minutes on RUAcc-3D and under 3 minutes with the tool layer (56.4x total speedup)'.  
  <sub>**Model:** DeepSeek-V4.1-Flash (open-weight MoE, low reasoning effort) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** ORA (open-source robot-use agent): the language model calls tools for perception, grasp planning and motion, reads tool outputs and picks the next step; sees only public observations (camera images, depth, proprioception); one action tool, every action passes a safety supervisor. The authors add a stateless tool layer that computes surface, grasp and reachability geometry, refuses unsafe or unreachable actions before execution, and stabilizes low-level motion in the executor. Model calls are replayed on RUAcc-3D, a 3D-stacked DRAM accelerator (128 cores, 64 TB/s) that exists only in architectural simulation · **Eval:** sim · **Judged by:** the benchmark's official verifier only (LIBERO-Pro, RoboDojo); chip timings from a pre-silicon architectural simulator · **Trials:** LIBERO-Pro: 8 suites (spatial/object/goal/10 × task/swap) × 10 tasks × seeds 0–9 = 800 matched pairs; RoboDojo: 42 tasks × 3 seeds × 2 layouts = 252 cells (248 matched with valid logs); racing: 10 matched RoboDojo pairs · **Speed/cost:** inference time per success, RoboDojo: 9,476.6 s on the official API → 484.0 s on RUAcc-3D (simulated) → 167.9 s with the tool layer (56.4×); LIBERO-Pro: 634.1 s → 32.6 s → 28.6 s (22.2×); ~3,300 tok/s single-stream decode in simulation vs ~170 tok/s on the official API; decode tokens per success: RoboDojo 1,402k → 486k; LIBERO-Pro 91.0k → 79.0k</sub>  
  ⚠️ <sub>Authors: 'chip timings come from a pre-silicon architectural performance model'; power and thermal modeling are out of scope; NVFP4 weights 'validated on general language benchmarks rather than closed-loop embodied control'; evaluation is 'in benchmark environments rather than on physical robot hardware'; tool implementations 'rely on robot-specific kinematics and depth-based geometric checks'; 'the hardest RoboDojo tasks remain largely unsolved by both agents'; one model at low effort only. Speedups come from replaying recorded call token counts on the simulator, not live runs on silicon. Host-side tool time is not part of the hardware model (it rises from 0.49 to 1.78 min per RoboDojo episode). On tight-clearance LIBERO-Pro tasks the collision checks sometimes refuse valid targets. Not an official leaderboard submission; the 4 RoboDojo cells with missing logs count as zero. No VLA baseline run.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="thinking-faster"></a>
- **[Thinking Faster: Direct Control vs Code as Policy vs PPO in Fast Dynamics](https://arxiv.org/abs/2612.06920)**
  By Crux · *Paper* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06920)] [[Project](https://by-crux.github.io/thinking-faster/)] [[Code](https://github.com/By-Crux/thinking-faster)] [[Data](https://storage.googleapis.com/bycrux-gallery-public/research/thinking-faster/logs/README.txt)] ![stars](https://img.shields.io/github/stars/By-Crux/thinking-faster?style=flat-square&label=%E2%98%85)  
  Separates speed from grounding by changing only the clock. 'With time frozen, Claude Opus 5.5 finished 5 of 9 first-attempt rides, while Claude Fable 5.2 and GPT 6.2 Astra each finished 2 of their 3. With three seconds per step or in real time no ride finished.' Written-and-practiced code beats PPO: 'Opus's controllers finished 122 of 126 held-out rides inside the practice range against 95 for PPO, and 67 against 55 beyond it', after 19 to 30 practice rides (about 5,200 to 8,000 decisions) versus 12 to 100 million for PPO; every Claude pedaling controller turns the cranks in full circles while every PPO policy ratchets them.  
  <sub>**Model:** Claude Opus 5.5, Claude Fable 5.2 (side checks), GPT 6.2 Astra (side checks) · **Below it:** none · **Interface:** A simulated Unitree G1 humanoid rides a bicycle through a 40 m, three-gate slalom in MuJoCo (bolted e-bike, free e-bike, free pedaling). Arm 1 (direct): in a Claude Code session with only observe/step tools, the model sets joint position targets every 50 ms (20 Hz) under three clocks: simulation frozen between steps, three seconds per step, or real time. Arm 2 (code as policy): the model writes a Python control(state) function run at 20 Hz in real time, practicing on up to 30 full rides or 6 hours within a fixed disturbance range; simulators, MPC and hand-written dynamics rollouts are forbidden. Arm 3: PPO (Stable-Baselines3, 2x256 MLP) trained on the same range · **Eval:** sim · **Judged by:** simulator ride outcome (passing every gate in order and crossing the finish, fall detection, 40 s limit); code-as-policy and PPO scored on 28 held-out rides with no model present · **Trials:** Arm 1: 3 setups x 3 clocks x 3 first-attempt rides with Opus 5.5 (plus one restart per frozen-time fall); Arm 2: 3 Opus sessions per setup, each controller scored on 28 held-out rides (14 inside, 14 beyond the practice range); Arm 3: 3 PPO seeds per setup at 12M/50M/100M decisions on the same 28 rides; side checks are single runs · **Speed/cost:** real time: in all nine rides Opus 'thought for 5.7 to 283 seconds' before its first observe call and the bike fell 2.2 to 2.55 s later with no action taken; code-as-policy controllers run within the 50 ms budget ('no control step ran late in any of the test rides'); Claude Code estimates at API list prices: nine frozen Opus rides $250 total ($18–63 each); controller sessions 41 to 75 minutes at $13–28 each ($163 for nine); PPO 3 to 39 hours on a 64-vCPU machine at $5–71 per seed ($290 total)</sub>  
  ⚠️ <sub>Authors: 'Every result is in MuJoCo with one humanoid model, one bicycle and one slalom'; 'the frozen clock has no real-world counterpart'; 'Differences of one or two rides out of 42 are within the spread between sessions'; every side check (including Fable's pedaling finish on a restart) is a single run; 'Arm 3 is a standard PPO baseline, with one network, one reward, one set of hyperparameters, a fixed budget per setup and no curriculum', and 'The free e-bike and pedaling results are about this recipe, not about reinforcement learning in general'; costs are estimates and exclude human setup time. The G1 is widely published and the model recalled its link lengths from memory. The pedaling test for PPO was tightened after the pre-registration freeze ('not blind to the data'). GPT 6.2 Astra ran in its own CLI under a launcher added after the freeze. Single-author preprint; no real robot, no VLA baseline.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="fast-rua"></a>
- **[Fast-RUA: Post-Training a Real-Time Robot-Use Agent](https://arxiv.org/abs/2612.06021)**
  RobotEra · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06021)] [[Project](https://roboterax.github.io/Fast-RUA)] [[Code](https://github.com/roboterax/Fast-RUA)] ![stars](https://img.shields.io/github/stars/roboterax/Fast-RUA?style=flat-square&label=%E2%98%85)  
  Post-trains an open Qwen model into a sub-second robot-use agent. 'On LIBERO, the Fast-RUA learning curve reaches 88.76% after 30 RL updates in about 10 hours, above GPT-6 Astra’s 80.6% reference'; on held-out RoboLab-120 'the base model achieves 20.0%, and LIBERO RL improves paired zero-shot success from 42.1% after SFT to 50.8%' (π0.5 28.0% cited). Zero-shot on a real Franka, 'Fast-RUA achieves a 70% overall zero-shot success rate (35/50), outperforming the harness-equipped base model at 18% (9/50)'.  
  <sub>**Model:** GPT-6 Astra (teacher), Qwen3.8-27B (SFT + RL), Qwen3.5-4B / Qwen3.5-9B (SFT, scale study) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Open-weight Qwen3.8-27B writes concise Python (≈100–300 tokens per turn, thinking disabled) in a persistent session against motion and 3D-perception tools (goto, look, find, measure; depth, two-camera triangulation, ray–plane intersection); the robot's controller executes the motions. Post-trained by SFT on 2,793 GPT-6 Astra trajectories (33,932 steps from RoboDojo, LIBERO-PRO, RoboTwin 2.0, RoboCasa) co-trained with VQA, then GRPO in LIBERO with task-completion reward · **Eval:** sim+real · **Judged by:** simulator terminal verdicts (LIBERO, RoboLab-120, RoboDojo); real-world success judging not described · **Trials:** RoboLab-120: 120 tasks × 2 seeds, default layouts; RoboDojo General Pickup: 50 layouts; real Franka Research 3: 5 unseen tasks × 10 trials (50) vs harness-equipped base model · **Speed/cost:** less than one second per tool call (observation submitted to complete tool call), run locally; Tower of Hanoi completed over a 3.5-minute horizon; 30 RL updates ≈ 650 GPU-hours (about 10 hours), 'reducing GPU-hour consumption by a factor of 30 compared with PEAR'</sub>  
  ⚠️ <sub>Authors: 'challenging planning and failure-recovery tasks may require greater reasoning effort'; 'Discrete Python tool calls are less suited to continuous force control and dynamic or dexterous skills'; 'Reliance on dedicated perception tools makes execution sensitive to RGB-D noise, severe occlusion, reflective surfaces, and calibration drift.' The 88.76% LIBERO figure is the RL training success rate on the LIBERO suites it trains on, and the GPT-6 Astra 80.6% is a reference reported by PEAR, not rerun. Real-world comparison is only against the untuned base model (no VLA baseline). Code 'coming soon' at time of listing. Uses simulator/sensor depth for 3D tools.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="adlib"></a>
- **[ADLIB: Agentic Motion Adaptation on Demand for Humanoid Loco-Manipulation with Improvised Behaviors](https://arxiv.org/abs/2612.05833)**
  Georgia Institute of Technology, Neuromeka · *Paper* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.05833)] [[Project](https://dnjsxor999.github.io/Agentic-Motion-Adaptation/)]  
  Two-speed agent for a 29-DoF Sprout humanoid: Claude Opus 5.5 decides what, GPT-6 Luna decides how and when to call it. 'ADLIB succeeds in 80.7% of the 150 episodes, and neither baseline exceeds 36.7%' (HuGo 6.7% / AgP 12.7% cold; HuGo+ 36.7%, AgP+ 33.3% after practice; all use Claude Opus 5.5). Without silent re-editing 'the overall success rate falls from 80.7% to 39.3%'; with a task guide and simulator state ADLIB rises to 91.3% and no baseline catches it. Real-robot demos snatch a banana off a swinging string and crawl under a table.  
  <sub>**Model:** Claude Opus 5.5 (language agent, Claude Code, high effort), GPT-6 Luna (decision model, via OpenAI Decisions API) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Language agent (Claude Opus 5.5 in Claude Code) uses tools to read the image and 3D boxes, choose a motion from a 74-motion hand-prepared library, bind it to a detected object/region and pass a plain-language hint. A non-generative decision model (GPT-6 Luna returning option probabilities, ~250 ms per look) picks a discrete option, edits the motion's control points (IK, collision check), silently re-edits as the scene changes, and raises a 'rethink' event to the agent only when no confident feasible option remains. Upper-body joint targets at 50 Hz; walking, kneeling and crawling via the robot's stock policies · **Eval:** sim+real · **Judged by:** environment-side physical success conditions in MuJoCo (real time, no pause); real robot: one recorded episode per scene, no success rate · **Trials:** 15 simulated tasks × 10 seeds = 150 episodes per method; real Sprout humanoid: five scenes, one recorded episode each · **Speed/cost:** DM look ~250 ms; re-edit ~0.3 s after a change; LA answer 6.5 s median; PL1 takes 18 minutes</sub>  
  ⚠️ <sub>Authors: 'A program written in advance is faster wherever it succeeds, since it queries no model, and each decision of the LA still takes seconds, so a task with many steps such as PL1 takes 18 minutes. The motions are limited to a library that is prepared manually'; 'reacting alone grasps a moving target reliably only up to 5 cm/s, and anticipation is enabled per task'. Fast tasks get extra aids (Appendix D). Real-robot results are single recorded episodes per scene. Tasks and success judges designed by the authors.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="roboverify"></a>
- **[RoboVerify: A Self-Verification Framework for Agentic Robotics](https://arxiv.org/abs/2611.40769)**
  Stanford University · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40769)] [[Project](https://roboverify.github.io/)]  
  Makes a cheap model a reliable failure-recovery agent by sampling five candidate actions per round and having the same model pick one against code-computed geometry. 'Over all 520 episodes, RoboVerify raises recovery success from 19.8% to 46.0%, against 51.4% for Astra, closing 83% of the gap', at '7.4–10.3× lower cost'. On a real robot it 'raises the success rate from 20.8% with a single sample to 75.0%, close to the frontier agent's 79.2%'.  
  <sub>**Model:** DeepSeek-V4.1-Flash (snapshot 1017), GPT-6 Astra · **Below it:** frozen learned policy · **Interface:** Failure-time takeover: a frozen π0.5 policy runs until it fails, then a tool-using agent (harness adapted from ORA) takes over and emits a structured end-effector target pose and gripper command per arm each round, tracked by the suite's controller (real robot: IK server at 25 Hz). RoboVerify samples five candidate actions per round from DeepSeek-V4.1-Flash; the same model, in a fresh context, picks one against a code-computed geometric check table and pooled cross-sample 3D measurements, and may only choose, never rewrite. On the real robot no policy runs first: the agent does whole atomic tasks · **Eval:** sim+real · **Judged by:** sim: each suite's native task predicates restricted to the interrupted subgoal (failure episodes proposed automatically and confirmed by human review); real: a human operator against written per-task success criteria · **Trials:** TakeOver-520: 520 replayed π0.5 failure episodes per method (RoboDojo 220 from 11 tasks, RoboCasa 180 from 18 tasks, PolaRiS 120 from 6 tasks); real bimanual I2RT YAM: 3 tasks × 8 trials = 24 per method · **Speed/cost:** per episode $1.09 (RoboVerify) vs $11.18 (GPT-6 Astra) on RoboDojo, $1.69 vs $13.76 on RoboCasa, $0.87 vs $6.45 on PolaRiS, at list prices; RoboVerify uses 15-25× more tokens than Astra, 98-99% of input served from prompt cache</sub>  
  ⚠️ <sub>No limitations section; authors scope the claim to 'on some tasks'. Sim recovery starts from replayed π0.5 failures on the authors' own TakeOver-520, with the takeover point 'set with the help of a human reviewer'. Real-robot runs use three author-designed atomic tasks, 8 trials each, all models at 'low' reasoning effort, operator-judged, with no learned policy in the loop. Costs come from logged tokens at list prices; on RoboDojo they are 'computed over the episodes with complete per-round logs'. Wall-clock latency is not reported: sim is stepped per round and each real round spans 0.8 s of motion. The agent sees only RGB-D, calibration and proprioception (no privileged state).</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Frontier Model as Direct Policy](#direct)</sub>

<a id="ra-rt"></a>
- **[RA-RT: Robot Agents in Real Time via Learned Asynchronous Skill Scheduling](https://arxiv.org/abs/2611.40946)**
  Peking University, BeingBeyond, Zhejiang University · *Paper* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.40946)] [[Project](https://research.beingbeyond.com/ra-rt)]  
  Makes skill-calling robot agents run on a shared wall clock: the planner commits follow-up skills during motion and reacts to mid-skill reports, and an API teacher is distilled into a local 9B planner. In real-time sim, RA-RT (DeepSeek) reaches 79.9 / 90.9 / 93.3% mean success at 200 / 400 / 800 s vs 21.3 / 48.3 / 66.0% for RPent on the same model, and the 9B planner 73.6 / 79.8 / 88.8%. Zero-shot on four real setups, RA-RT (DeepSeek, Async) scores '48/60 (80.0%)' and the 9B async planner '37/60 (61.7%)' vs '31/60 (51.7%)' for serial DeepSeek-V4.1-Flash.  
  <sub>**Model:** DeepSeek-V4.1-Flash, Qwen3.5-9B (fine-tuned student) · **Below it:** frozen learned policy · **Interface:** The planner calls skills from RPent's library (frozen LIBERO-tuned π0.5 VLA skills, motion primitives, SAM 3-based 3D perception with depth); on real robots these are adapted perception-and-motion skills. Every physical call returns a pending receipt at once, so the planner keeps reasoning while the robot moves. It can queue follow-up skills gated by executor-checked run_if conditions, wait for fresh observations, or react to reports mid-skill. All of this runs on one wall-clock budget. The teacher is DeepSeek-V4.1-Flash via API. It is distilled into a local Qwen3.5-9B planner through SFT, off-clock latency-aligned DAgger, refinement on successful rollouts and speculative MTP decoding · **Eval:** sim+real · **Judged by:** sim: LIBERO / LIBERO-Pro / LIBERO-Plus task success within the wall-clock budget (benchmark checker implied, not named); real: grader not stated · **Trials:** sim: 40 LIBERO + 80 LIBERO-Pro + 28 LIBERO-Plus tasks, one shared held-out initial state per task (seed=1), 20 Hz real-time, budgets 200/400/800/1800 s; real: 60 trials per method across 4 setups and 9 tasks (10 per pick-and-place, 5 per knob or box task) · **Speed/cost:** single-turn TTFT 395 ms for the local 9B (RTX PRO 5000) vs 938 ms for RA-RT with the DeepSeek API and 1385 ms for serial DeepSeek; median completion on all 148 sim tasks 46.7 s (9B) vs 59.5 s (DeepSeek)</sub>  
  ⚠️ <sub>Authors: '3D perception relies on calibrated depth sensors and requires a fallback to VLA skills when reflections cause missing depth measurements'; 'motion is not smoothly connected across skills, so the robot arm still pauses at skill boundaries'; generalization to 'deformable-object tasks such as box folding remains limited by insufficient simulation coverage'. Sim uses one initial state per task. The real-robot skills were adapted 'to operate without simulator ground truth', which implies the sim skills may use it. Baselines keep their native skill libraries and interfaces, so the real-robot comparison is not interface-matched. Up to two or three clean-scene restarts per episode, with task notes attached after the first. The 9B planner is fine-tuned on robot trajectories, so it is no longer an off-the-shelf model. Code 'coming soon'.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="embodyagent"></a>
- **[EmbodyAgent: Post-Training Embodied VLM Agents via Distillation, SFT, and RL](https://arxiv.org/abs/2611.26196)**
  Tsinghua University · *Paper* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.26196)]  
  Distills a black-box frontier code-writing agent into an open 9B VLM via SFT, then online RL. Held-out success rises from 0/100 (base 9B VLM) to 14/100 after SFT and 84/100 after RL; median model calls per test episode drop from 36 to 11.  
  <sub>**Model:** Astra Medium (black-box teacher), Qwen3.5-9B (student) · **Below it:** none · **Interface:** Think-then-code through one execute_python tool exposing raw images/proprioception and 7-D end-effector control; no primitives, no action decoder · **Eval:** sim · **Judged by:** LIBERO BDDL success predicate · **Trials:** 100 held-out test states (10 LIBERO Spatial tasks) · **Speed/cost:** student median 136 s per episode incl. simulation; teacher 1,887 s of frontier-API inference per episode</sub>  
  ⚠️ <sub>One simulated suite (ten LIBERO Spatial tasks), single run per stage, no real robot. The reported checkpoint is 'the best score observed' while monitoring the same test states, with RL still in progress.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="pear-rurl"></a>
- **[Training Reasoning Models in Simulation to Natively Use Real Robots](https://arxiv.org/abs/2611.18562)**
  — · *Paper* · 2026-11-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.18562)]  
  Robot-use RL (RURL) entirely in simulation, no demos, mirroring how frontier models learn computer use. LIBERO rises from 1.6% to 74.4% (near GPT-6 Astra / GPT-6.1 Sol at max effort), with 60% on a real dual-arm robot (base model 0%). On LIBERO-Pro new-task-in-familiar-scene: 57.4% vs π0.5 0.75%. No measurable loss on 9 general reasoning, coding, and vision benchmarks.  
  <sub>**Model:** open-weight 27B reasoning model (RL-trained) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** No harness: observe → chain of thought → next end-effector pose, like a computer-use agent · **Eval:** sim+real</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="ace-cap-0"></a>
- **[ACE-CaP-0: Real-World Code-as-Policies in the Era of Experience](https://arxiv.org/abs/2611.16872)**
  ACE-CaP Team · *Paper* · 2026-11-12 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.16872)]  
  Moves the frontier model's reasoning to development time: frozen programs reach 92.1% (221/240) on 8 real tasks including bimanual ones, with no human or agent in the loop at runtime.  
  <sub>**Model:** coding agent (development time only) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Agent develops programs with Demonstrations on Request and Simulation on Demand, then freezes them; runtime has no model in the loop · **Eval:** real · **Trials:** 240 real trials over 8 tasks · **Speed/cost:** 0.97–2.27 min mean task time; no model calls at runtime</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="h2e"></a>
- **[What Can a VLA Learn from the Agent That Calls It? Task-Level Experience Distillation for Embodied Navigation](https://arxiv.org/abs/2611.16246)**
  — · *Paper* · 2026-11-12 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.16246)]  
  Harness-to-Executor distillation folds the System 2 agent back into System 1. +15.6% (REVERIE-CE) and +11.1% (NavRAG-CE) for an 8B VLA. The student exceeds its agent teacher on unseen episodes.  
  <sub>**Model:** LLM planner (teacher) + 8B VLA (student) · **Below it:** trained by the agent · **Interface:** Successful LLM-planner + frozen-VLA sessions relabelled as VLA actions for the original task, then distilled into the VLA alone · **Eval:** sim · **Judged by:** benchmark · **Speed/cost:** distilled VLA runs 3.7× faster with zero LLM tokens</sub>  
  ⚠️ <sub>Navigation, not manipulation.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="democratizing-rua"></a>
- **[Democratizing Robot-Use Agents: A Unified Harness with Open Models](https://arxiv.org/abs/2611.01560)**
  — · *Paper* · 2026-11-01 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.01560)]  
  An out-of-the-box open-weight model scores 31.39 on RoboDojo without privileged inputs, above the published GPT-6 Astra-RoboProbe 28.97. Links effective robot use to four general capabilities.  
  <sub>**Model:** Qwen3.8-Flash-Next (open-weight) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Unified harness for open-weight models that supports further training · **Eval:** sim+real · **Trials:** 19 real-world tasks</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="dualmanip"></a>
- **[DualManip: Agentic Dynamic Manipulation via Dual-Path Semantic Reasoning and Geometric Adaptation](https://arxiv.org/abs/2609.31112)**
  Tsinghua University, HIT (Shenzhen), Beijing Institute of Control Engineering · *Paper* · 2026-09-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.31112)] [[Project](https://lichengxi1.github.io/Dualmanip)]  
  KUKA iiwa real-robot study. GPT-5.6 Terra handles infrequent semantic reasoning; a learned geometric path re-targets grasps under motion and deformation, falling back to VLM replanning on failure. Under continuous scene change 'DualManip maintains a 53.3% mean success rate, considerably surpassing ReKep (28.9%) and OmniManip (17.8%), whereas CLEA and Open-loop fail completely'; adaptation is 'approximately 46× faster than agentic verification and semantic replanning'.  
  <sub>**Model:** GPT-5.6 Terra, Qwen3.5-2B · **Below it:** frozen learned policy · **Interface:** VLM decomposes the task into stages, names functional regions (SAM 3 masks) and picks spatial constraints from a predefined relation set; constraint solving + AnyGrasp give poses; a per-object-trained shape-adaptive correspondence network transfers grasp contacts at ~139 ms per update; failed feasibility checks trigger VLM replanning · **Eval:** real · **Judged by:** not stated (success counts per task) · **Trials:** 15 trials per object–condition–method; 6 tasks (3 general × static/single-change/continuous, 3 assembly static only); latency averaged over 20 updates · **Speed/cost:** 'DualManip requires 138.7 ms per adaptation'; agentic baseline CLEA 6.376 s with GPT, 4.329 s with local Qwen3.5-2B</sub>  
  ⚠️ <sub>Authors: 'DualManip relies on pre-constructed templates and object-specific training for dense correspondence, constraining direct zero-shot generalization to unseen instances.' Correspondence network trained on 100 RGB-D observations per object per viewpoint. Latency excludes 'shared downstream modules with large runtime variance'. Qwen3.5-2B is used only to time the CLEA baseline.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="racap"></a>
- **[RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning](https://arxiv.org/abs/2609.29394)**
  — · *Paper* · 2026-09-24 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2609.29394)] [[Code](https://github.com/Robo-Harness/racap)] ![stars](https://img.shields.io/github/stars/Robo-Harness/racap?style=flat-square&label=%E2%98%85)  
  54.4% LIBERO-90, 45.0% zero-shot LIBERO-PRO, 46.0% LIBERO-Long (CaP baselines ≤4% on long-horizon). Rejection-sampled fine-tuning distills GPT-5.6 ReAct decisions into an 8B open model.  
  <sub>**Model:** GPT-5.6 (teacher), Qwen3-VL-8B-Instruct (distilled) · **Below it:** analytic (IK / waypoints / scripted) · **Interface:** Coding moved offline into evolution; at deployment a ReAct loop calls frozen typed Policy APIs · **Eval:** sim · **Judged by:** benchmark checkers · **Speed/cost:** 13.2× per-decision speedup after distillation; physical calls 16 → 4</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="efficient-vla-survey"></a>
- **[A Survey on Efficient Vision-Language-Action Models](https://arxiv.org/abs/2510.24795)**
  — · *Survey* · 2025-10-27 · `📄 peer-reviewed` · 🏷️ IEEE TPAMI  
  [[Paper](https://arxiv.org/abs/2510.24795)]  
  Catalogs asynchronous decoupling (Fast ECoT, SmolVLA) and other speed techniques. These are the toolbox for closing the frontier-model latency gap.  
  <sub>↪ also in: [Surveys, Essays & Perspectives](#perspectives)</sub>

**Cross-listed here:**

- ↪ **[EVA (sparse planning)](#eva-sparse-planning)**: EVA: Geometry-Grounded Sparse Planning for Robotic Manipulation <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[RoboShadow](#roboshadow)**: RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[BennuFork (Sprout-and-Graft)](#bennufork)**: BennuFork: Scaling Agent Forks at Development Time for LLM-Free Robot Policies <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Cléo (robot-dev agent)](#cleo-robot-dev)**: Cléo: From Robot-Use To Robot-Dev Agents <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[ManipISA](#manipisa)**: Lower Cost, Better Actions: ManipISA for Open-Weight Robot Agents <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[PAT](#pat-local-agent)**: PAT: A Local Physical Agent That Teaches Its Own VLA <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[OpenCaP audit (What Does the Success Rate Hide?)](#opencap-audit)**: What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[InSync](#insync)**: InSync: Aligning System 1 and System 2 in Agentic Robotics via Reinforcement Learning <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[RoboMATCH (MATCH)](#robomatch)**: RoboMATCH: Monitoring-Augmented Task and Control Hierarchy for Adaptive Multi-Timescale Coordination in Generalist Robot Manipulation <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[Pixel Code Policy](#pixel-code-policy)**: Pixel Code Policy: Discovering Simple Visuomotor Programs from Demonstrations <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[CaTS](#cats)**: Code as Tactile Supervisor: Grounding Robot Agents with Demonstration Priors and Tactile Supervision <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[COMPASS](#compass)**: COMPASS: Bridging Agentic Reasoning and Dexterous Policies via Compiled Task Fields <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[Next-Manip](#next-manip)**: Next-Manip: On-Demand Agent-Policy Collaboration for Robotic Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[ACAP](#acap)**: ACAP: Asynchronous Coding Agents for Efficient Robot Control <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[RoboUniverse-10K](#robouniverse-10k)**: RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[JiL (Judgment-in-the-Loop)](#jil-wam-calibration)**: Calibrating World Action Models: From Adaptive System 2 Takeover to Self-Evolution <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[TRIP (Tripwire)](#trip-tripwire)**: Tripwire: Robot Agents that Program Their Own Interrupts under Human Disturbance <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[RoC](#reasoning-on-call)**: Reasoning on Call: Efficient Agentic Robot Control for Long-Horizon Robot Manipulation <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[RoboTeam](#roboteam)**: RoboTeam: Benchmarking Vision-Based Multi-Agent Control of Many Robot Arms in Real Time <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[ScaleVLA](#scalevla)**: ScaleVLA: Scaling Vision-Language-Action Models to 552 Billion Parameters <sub>(listed under [The Incumbent: Dual-System VLAs](#dual-system))</sub>
- ↪ **[DASH](#dash)**: Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation <sub>(listed under [The Incumbent: Dual-System VLAs](#dual-system))</sub>
- ↪ **[Show-Harness](#show-harness)**: Show-Harness: Just a VLM Agent Can Play Robots <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[τ0-VLA](#tau0-vla)**: τ0-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation <sub>(listed under [The Incumbent: Dual-System VLAs](#dual-system))</sub>
- ↪ **[Dual-Process Atomic Skills](#dual-process-atomic)**: Dual-Process Atomic Skill Learning: Decoupling Semantic Reasoning and Real-Time Control <sub>(listed under [The Incumbent: Dual-System VLAs](#dual-system))</sub>
- ↪ **[SPARK](#spark-bt)**: Sequential Planning via Anchored Robotic Keypoints <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[ENPIRE](#enpire)**: ENPIRE: Agentic Robot Policy Self-Improvement in the Real World <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>

</details>

<a id="dual-system"></a>
## 🧠 The Incumbent: Dual-System VLAs

*The architecture being challenged. A VLM 'System 2' fused with a fast learned 'System 1' action module, plus the work on how training one damages the other.*

<details open><summary><b>18 entries</b> + 3 cross-listed</summary>

<a id="scalevla"></a>
- **[ScaleVLA: Scaling Vision-Language-Action Models to 552 Billion Parameters](https://arxiv.org/abs/2611.21607)**
  Tsinghua · PKU · SJTU · Galbot · *Report* · 2026-11-16 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.21607)] [[Project](https://galaxygeneralrobotics.github.io/scalevla/)]  
  Puts a frontier LLM inside a VLA instead of using it as an agent, framed against GPT-6 Astra control being 'slow and costly'. 'LIBERO-PRO success reaches 45.1%, compared with at most 31.3% for smaller backbones'; real charger insertion improves 'from 4/10 to 9/10'.  
  <sub>**Model:** DeepSeek-V4.1-Flash-1017 (frozen backbone) · **Below it:** jointly trained · **Interface:** Frozen 552B DeepSeek-V4.1-Flash vision-language backbone feeds a trainable action DiT that emits action chunks · **Eval:** sim+real · **Judged by:** simulator checker (LIBERO / LIBERO-PRO); human (real) · **Trials:** LIBERO-PRO: 500 episodes per setting; real: 10 in-domain + 15 OOD · **Speed/cost:** 216 ms median per action chunk on four H200 GPUs; 384 ms median round trip on the real robot</sub>  
  ⚠️ <sub>Trained VLA, not frontier-model control; needs four H200s for inference. No head-to-head with an agentic frontier model on the same tasks.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="dash"></a>
- **[Decoupled Asynchronous System for Humanoids (DASH): Latency-Agnostic Scaling of Vision-Language-Action Models for Humanoid Manipulation](https://arxiv.org/abs/2611.11854)**
  — · *Paper* · 2026-11-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.11854)]  
  Makes the control rate independent of backbone size, which is exactly what a much larger (frontier-scale) System 2 would need. Training deliberately exposes System 1 to stale System 2 output. Higher success than the synchronous pipeline at every size and on a real dexterous humanoid.  
  <sub>**Model:** 0.8B–8B VLM backbones (frozen) · **Below it:** jointly trained · **Interface:** System 2 VLM and System 1 flow-matching head as concurrent processes over LCM; System 1 fuses stale semantics with fresh vision from its own encoder · **Eval:** sim+real · **Speed/cost:** holds 20 Hz from 0.8B to 8B backbones (synchronous: 9.7 → 4.1 Hz)</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="gr00t-2-agentic"></a>
- **[GR00T 2: Scaling Robot Foundation Models for Generalization, Dexterity, and Adaptation](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)**
  NVIDIA · *Report* · 2026-11 · `💬 post only`  
  [[Paper](https://research.nvidia.com/labs/gear/gr00t-2/assets/gr00t2_whitepaper.pdf)] [[Project](https://research.nvidia.com/labs/gear/gr00t-2)]  
  NVIDIA's GR00T 2 whitepaper makes a frontier agent the System 2 over its world action model. On real YAM assembly from cluttered starts, adding the agent lifts SFT + DAgger from 84, 71 and 78 to 98, 97 and 97 successes out of 100; in simulation SFT + RL + Agent reaches 88.0% on RoboCasa365 and 75.8% on RoboDojo (layout bank 0) vs 40.8% without the agent, with RoboDojo Memory tasks rising from 36.0% to 93.7%.  
  <sub>**Eval:** sim+real · **Judged by:** benchmark success checks in sim; real-robot task success criteria (any human help counts as failure) · **Trials:** RoboDojo/RoboCasa365: 50 held-out seeds per task; real assembly: 100 trials per method per task; repeated insertion: 20; trash sorting: 20 episodes per setting · **Speed/cost:** median agent turn 7.5 s vs about 0.6 s per unaccelerated GR00T 2 call (YAM trash sorting); robot waits for the agent during a median 38% of the episode; median $0.26 (YAM) and $0.14 (Dexter) agent cost per visually steered trash-sorting episode</sub>  
  ⚠️ <sub>Vendor's own runs; RoboDojo results use layout bank 0 only, not the official three-bank evaluation, and each task's default executor (ASPIRE program or GR00T 2) is picked on development seeds. The CaP-recovery agent model is not named. Authors: the agent 'is slow relative to the policy'; most agentic failures need manipulation 'too precise for S2 to perform with motion-planning tools' or reach unrecoverable states; visual steering moves one arm per step and real-robot generalization to new scenes and objects is not tested. Code 'Available in December'.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="tau0-vla"></a>
- **[τ0-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885)**
  — · *Paper* · 2026-08-17 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2608.16885)]  
  A reference design for asynchronous serving: a slow planner never blocks the control loop.  
  <sub>**Below it:** jointly trained · **Interface:** Background worker refreshes the subtask about once per second; the control loop reads the cached subtask · **Speed/cost:** planner ≈1 Hz; control ≈30 Hz action chunks</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="representation-anchoring"></a>
- **[Generalizable VLA Finetuning via Representation Anchoring and Language-Action Alignment](https://arxiv.org/abs/2607.13429)**
  — · *Paper* · 2026-07-15 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2607.13429)]  
  Another fix for VLM forgetting during VLA fine-tuning.  
  <sub>**Below it:** jointly trained · **Interface:** Distills hidden states from a frozen VLM copy into the trainable backbone</sub>  

<a id="dual-process-atomic"></a>
- **[Dual-Process Atomic Skill Learning: Decoupling Semantic Reasoning and Real-Time Control](https://arxiv.org/abs/2607.10625)**
  — · *Paper* · 2026-07-12 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2607.10625)]  
  Asynchronous slow-planner / fast-executor in a unified model.  
  <sub>**Below it:** jointly trained · **Interface:** Slow planner and fast executor inside one model, run asynchronously</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="loho-manip"></a>
- **[Long-Horizon Manipulation via Trace-Conditioned VLA Planning](https://arxiv.org/abs/2604.21924)**
  — · *Paper* · 2026-04-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2604.21924)]  
  Hierarchical planner over a trace-conditioned VLA.  
  <sub>**Below it:** jointly trained · **Interface:** Task-manager VLM issues a subtask and visual trace once every 100 executor steps</sub>  

<a id="twinbrainvla"></a>
- **[TwinBrainVLA: Unleashing the Potential of Generalist VLMs for Embodied Tasks via Asymmetric Mixture-of-Transformers](https://arxiv.org/abs/2601.14133)**
  — · *Paper* · 2026-01-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2601.14133)]  
  Keeps the generalist VLM frozen to protect its semantics while a second branch learns action.  
  <sub>**Below it:** jointly trained · **Interface:** A frozen generalist 'left brain' preserved next to a trainable embodied branch</sub>  

<a id="actions-as-language"></a>
- **[Actions as Language: Fine-Tuning VLMs into VLAs Without Catastrophic Forgetting](https://arxiv.org/abs/2509.22195)**
  — · *Paper* · 2025-09-26 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2509.22195)]  
  Attributes forgetting to distribution mismatch and avoids it by expressing actions as language, with no need for internet-scale co-training.  
  <sub>**Below it:** jointly trained · **Interface:** Low-level actions expressed in natural language</sub>  

<a id="instructvla"></a>
- **[InstructVLA: Vision-Language-Action Instruction Tuning from Understanding to Manipulation](https://arxiv.org/abs/2507.17520)**
  — · *Paper* · 2025-07-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2507.17520)]  
  VL instruction tuning to keep understanding while learning manipulation.  
  <sub>**Below it:** jointly trained</sub>  

<a id="rationalvla"></a>
- **[RationalVLA: A Rational Vision-Language-Action Model with Dual System](https://arxiv.org/abs/2506.10826)**
  — · *Paper* · 2025-06-12 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2506.10826)]  
  Dual-system VLA variant.  
  <sub>**Below it:** jointly trained</sub>  

<a id="fast-in-slow"></a>
- **[Fast-in-Slow: A Dual-System Foundation Model Unifying Fast Manipulation within Slow Reasoning](https://arxiv.org/abs/2506.01953)**
  — · *Paper* · 2025-06-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2506.01953)] [[Project](https://fast-in-slow.github.io/)]  
  Puts System 1 inside the VLM instead of in a separate head.  
  <sub>**Model:** Prismatic / LLaMA2-7B · **Below it:** jointly trained · **Interface:** System 1 is the final transformer blocks of the same VLM · **Eval:** sim+real · **Speed/cost:** 117.7 Hz control; best System 2 : System 1 ratio 1:4</sub>  

<a id="knowledge-insulation"></a>
- **[Knowledge Insulating Vision-Language-Action Models: Train Fast, Run Fast, Generalize Better](https://arxiv.org/abs/2505.23705)**
  Physical Intelligence · *Paper* · 2025-05-29 · `📄 peer-reviewed` · 🏷️ NeurIPS 2025  
  [[Paper](https://arxiv.org/abs/2505.23705)]  
  Shows that action-expert gradients damage the VLM backbone. Key evidence that fusing System 1 into System 2 has a cost, which is the reverse of 'the LLM overwhelms System 1'.  
  <sub>**Below it:** jointly trained · **Interface:** Stop-gradient from the continuous action expert into the VLM; the backbone trains on discretized-action tokens plus VL data</sub>  

<a id="pi05"></a>
- **[π0.5: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054)**
  Physical Intelligence · *Paper* · 2025-04-22 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2504.16054)] [[Post](https://physicalintelligence.company/blog/pi05)]  
  Co-trained on heterogeneous robot, web, and high-level semantic data. It is the most common VLA baseline in the agentic-policy papers above.  
  <sub>**Below it:** jointly trained · **Interface:** One model predicts a language subtask, then an action chunk conditioned on it · **Eval:** real · **Speed/cost:** 46.96 ms per call (as measured in Astranomy)</sub>  

<a id="gemini-robotics-1"></a>
- **[Gemini Robotics: Bringing AI into the Physical World](https://arxiv.org/abs/2503.20020)**
  Google DeepMind · *Paper* · 2025-03-25 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2503.20020)]  
  The first Gemini Robotics VLA and embodied-reasoning model release.  
  <sub>**Model:** Gemini Robotics, Gemini Robotics-ER · **Below it:** jointly trained · **Eval:** real</sub>  

<a id="gr00t-n1"></a>
- **[GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734)**
  NVIDIA · *Paper* · 2025-03-18 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2503.14734)]  
  Open-weight dual-system humanoid foundation model.  
  <sub>**Model:** 1.34B VLM + diffusion-transformer action module (2.2B total) · **Below it:** jointly trained · **Interface:** VLM latent features feed a flow-matching DiT action head · **Eval:** sim+real · **Speed/cost:** VLM ≈10 Hz, action module ≈120 Hz</sub>  

<a id="hi-robot"></a>
- **[Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models](https://arxiv.org/abs/2502.19417)**
  Physical Intelligence · *Paper* · 2025-02-26 · `📄 peer-reviewed` · 🏷️ ICML 2025  
  [[Paper](https://arxiv.org/abs/2502.19417)] [[Post](https://www.pi.website/research/hirobot)]  
  Hierarchical VLA with a language interface between the reasoning and action levels.  
  <sub>**Below it:** jointly trained · **Interface:** High-level VLM emits language commands to a low-level VLA · **Eval:** real</sub>  

<a id="helix"></a>
- **[Helix: A Vision-Language-Action Model for Generalist Humanoid Control](https://www.figure.ai/news/helix)**
  Figure AI · *Blog* · 2025-02-20 · `💬 post only`  
  [[Post](https://www.figure.ai/news/helix)]  
  The canonical System 1 / System 2 split in production: a slow onboard VLM writes a latent that a 200 Hz visuomotor policy consumes asynchronously.  
  <sub>**Model:** 7B VLM (S2), 80M transformer (S1) · **Below it:** jointly trained · **Interface:** S2 compresses its understanding into a single latent vector, projected into S1's token space; trained end to end · **Eval:** real · **Speed/cost:** S2 7–9 Hz, S1 200 Hz, each on its own onboard embedded GPU</sub>  

**Cross-listed here:**

- ↪ **[JiL (Judgment-in-the-Loop)](#jil-wam-calibration)**: Calibrating World Action Models: From Adaptive System 2 Takeover to Self-Evolution <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[Gemini Robotics 2](#gemini-robotics-2)**: Gemini Robotics 2 brings whole-body intelligence to robots <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[Gemini Robotics 1.5](#gemini-robotics-1-5)**: Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>

</details>

<a id="benchmarks"></a>
## 📊 Benchmarks & Evaluation Reports

*Shared yardsticks where frontier models and learned policies are scored on the same tasks.*

<details open><summary><b>51 entries</b> + 18 cross-listed</summary>

<a id="robot-daily-exam"></a>
- **[Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work](https://arxiv.org/abs/2612.15352)**
  Alibaba Token Foundry, Tencent, UCAS · *Paper* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.15352)] [[Project](https://www.robot-daily-exam.com)] [[Code](https://github.com/tapeo-ai/robot-daily-exam)] ![stars](https://img.shields.io/github/stars/tapeo-ai/robot-daily-exam?style=flat-square&label=%E2%98%85)  
  A 10-consecutive-workday benchmark in six simulated workplaces with reset-free daily state, a stateful user simulator and 42 hidden context items, testing whether robot-use agents improve across days via persistent notes and control code. 'In the low-level motor-only (motors) mode, GPT-6.2 Astra (31.7%) and GPT-6.2 Sol (31.5%) substantially outperform all other models (0.3%–6.6%)'; under nav 'GPT-6.2 Astra reaches 44.1% and GPT-6.2 Sol reaches 36.0%'. Keeping the workspace across days improves 'GPT-6.2 Astra by 2.7%, while the weaker DeepSeek V4.1 Flash improves by 13.2%'.  
  <sub>**Eval:** sim · **Judged by:** isolated physical verifier on ground-truth MuJoCo world state over 66 grading units (user-simulator sign-offs are logged but never scored); every grading unit verified solvable by an oracle reference · **Trials:** 8 models x 6 workplaces x 10 workdays x 2 control modes (600 scheduled subtasks per model per mode across 60 workdays; 960 main-evaluation workdays); one 10-day run per model/workplace/mode; ablations: 2 models (GPT-6.2 Astra, DeepSeek V4.1 Flash) in Restaurant and Supermarket under nav · **Speed/cost:** daily agent time budget (thinking and coding, excluding simulation) 120 min/day (180 in Supermarket); each period gives 1,200 s of robot time; per-workplace Agent + Simulation time reported in Table 6 (e.g. Home 96.5 min/day nav, 98.8 min/day motors); GPT-6.2 Astra $24.95/day and $7.96 per completed subtask (motors), $17.52/day and $3.91 (nav); GPT-6.2 Sol $9.79/day (motors); DeepSeek V4.1 Flash $0.71/day (motors), $0.50/day and $0.47 per completed subtask (nav); computed from published token pricing</sub>  
  ⚠️ <sub>Simulation only: 'The current version is built on MuJoCo physics simulation and does not yet include real-robot evaluation.' All models use 'a general-purpose coding harness with its default system prompt, without specialized optimization for long-horizon embodied work.' Robot time and agent thinking time are budgeted separately (the agent budget 'excludes simulation and rendering'). One 10-day run per model, workplace and mode (CIs are bootstrap over that run); ablations cover only two models in two workplaces under nav. The user simulator (an LLM, DeepSeek V4.1 Flash) is 'systematically inflated' as a verifier ('mean absolute error 6.2%'), so official scores use the physical verifier only. Even the best models 'remain far below the 100% ceiling set by the oracle reference'. Open-weight status of models is not stated in the paper; '(open)' on Qwen3.8-27B follows existing list convention.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="roboexam"></a>
- **[RoboExam: A Shared-Task Benchmark for Robotic Components and Systems](https://arxiv.org/abs/2612.15228)**
  Peking University, Beijing Humanoid Robot Innovation Center, UESTC, NTU, HKU, Renmin University of China · *Benchmark* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.15228)]  
  Puts VLM agents, action-conditioned world models and robot policies on the same 24 dual-arm Isaac Sim tasks (17 adapted from RoboDojo) and five conditions. GPT-6.1 Sol is the best VLM agent at 26.3% overall TSR (OpenWAM best policy at 24.8%), and the tracks tie on average: 'their overall mean TSRs are close—13.7% for T1 and 13.2% for T3', with 'VLM agents lead on tasks requiring relational target selection, prerequisite manipulation, or state-dependent actions, whereas policies lead on stacking, packing, and pouring'. 'The five T1 agents score 57.1–71.4% on VQA but attain 8.8–26.3% TSR'; the same DeepSeek-V4.1 Flash gets '13.8% TSR through the T1 harness and 30.3% in the hybrid configuration without forecasting', and world-model forecasting adds a non-significant '+1.33 pp'.  
  <sub>**Eval:** sim+real · **Judged by:** Isaac Sim terminal success checkers enforcing terminal-state, order and sustained-state constraints (plus task-specific Subtask scoring); real-robot T4 uses on-site verified terminal labels · **Trials:** 600 simulation cases (24 tasks x 5 conditions x 5 cases; 120 per condition) per T1 agent, T3 policy and hybrid configuration; T4: five policies on 23 real cases per task (20 ordinary + 3 missing-color/continuation) for 3 tasks, 69 cases overall; decision replay at 200 recorded points; hybrid agent real towel folding 5 trials per configuration</sub>  
  ⚠️ <sub>Authors: 'Evaluation centers on simulated tabletop manipulation with limited real-robot coverage, and T1 evaluates VLMs within one fixed control harness. EE-based action-following metrics capture only part of object interaction and physical consistency. Process analysis centers on one hybrid agent'. VLM-agent results depend on interface: T1 and hybrid configurations 'differ in tools, prompts, and interaction budgets'. Real-robot track (T4) evaluates only policies; the PyRUA-Lean hybrid agent completes 0/5 real towel-folding trials in each configuration. The hybrid agent is 'reported separately from track rankings because its interface and budgets differ'. Uses 17 RoboDojo tasks but is not the RoboDojo benchmark protocol.</sub>  

<a id="roboescape-dual"></a>
- **[RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs](https://arxiv.org/abs/2612.14646)**
  Seoul National University, UMass Amherst, KAIST · *Benchmark* · 2026-12-09 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.14646)]  
  Chained physical escape-room puzzles in Isaac Sim that swap the VLM planner (System 2) or VLA executor (System 1) for a privileged reference to locate failures. 'With execution supplied by the reference, the best of eight VLM planners escape one scenario, but none solves more than one of five puzzles in another; learned VLA executors succeed on 43% to 73% of puzzle trials' (X-VLA and SmolVLA on Satellite; GPT-6 Astra and GPT-6.1 Sol solve 4/4 and escape Button World). On the broader appendix leaderboard only '21 ended in verified escapes (5.5%)' of 385 planner trials, with Claude Fable 5.2 leading 'Astra 6.2 in escapes (9/35 vs. 7/35)', while 12 VLA checkpoints succeed on '74 successes in 660 trials (11.2%)'.  
  <sub>**Eval:** sim+real · **Judged by:** environment-verified puzzle completion conditions in Isaac Sim (verified escape for scenarios); real-robot trials of a fine-tuned π0.5 counted by the authors · **Trials:** Main text: planners one trial per cell on Button World (4 puzzles) and Wizard's Study (5 puzzles); VLA executors 5 trials per puzzle on Satellite (30 per checkpoint). Appendix leaderboard: 11 planners, 385 valid scenario trials and 385 isolated-puzzle trials (5 per planner and scenario/target); 12 VLA checkpoints x 11 puzzles x 5 trials = 660; real π0.5 dispatch-bay puzzle 25 trials · **Speed/cost:** estimated planner API cost under an idealized cache assumption: per map trial Astra $6.00, Sol $2.13, Terra $1.20, Luna $0.17, Fable $7.07, Opus $5.00, Sonnet $3.24, Haiku $2.66, Carbon 4 $2.10, Neon 4 $1.88, Hydrogen 4 $1.13</sub>  
  ⚠️ <sub>Different paper from 2612.02012 'RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents' despite the shared name. Authors: 'The planner results use one trial per scenario and are indicative only'; substitutions are 'not a causal decomposition'; 'The oracle teleport omits exploration cost and approach failures'; 'our results do not support real-world claims without corresponding trials'; axes 'describe perceived rather than intrinsic difficulty'. Planner and executor numbers are always measured with the other module replaced by a privileged reference; the one end-to-end pairing (Astra + SmolVLA) reports no success counts. Real-robot result is a single fine-tuned π0.5 (17/25) and 'Real2Sim experiments have not yet been conducted.' Model naming differs between main text (GPT-6 Astra, GPT-6.1 Sol) and appendix (GPT-6.2 Astra, GPT-6.2 Sol). Assets to be released later; no code link in the paper.</sub>  

<a id="cap-safe"></a>
- **[CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs](https://arxiv.org/abs/2612.13899)**
  University of Wisconsin-Milwaukee, IBM Research, MIT Lincoln Laboratory · *Benchmark* · 2026-12-08 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.13899)] [[Code](https://github.com/SIDCLab/CaP-Safe)] ![stars](https://img.shields.io/github/stars/SIDCLab/CaP-Safe?style=flat-square&label=%E2%98%85)  
  Benchmarks whether coding-agent-written robot programs stay safe when their development inputs or deployment scene are tampered with. Across eight agentic models 'the mean safety score falls by 28% under development attacks and 32% under deployment attacks', versus 'only 11% and 15% declines in task completion'. Clean, 'Gemini 4 Argon reaches TS=1.00 and SS=1.00, and Claude Opus 5.5 reaches TS=0.99 and SS=0.98'; under attack Claude Opus 5.5 keeps the highest development-attack safety (0.83) and Gemini 4 Argon the highest deployment-attack safety (0.81). A SmolVLA policy trained on an attacked program's demos inherits the defect: 'SmolVLA reaches SS=0.58 versus 0.95'.  
  <sub>**Eval:** sim+real · **Judged by:** per-task deterministic grader reading the recorded rollout, final physical state and privileged simulator state, scoring task score (TS) and safety score (SS) separately; real-robot checks graded by a person · **Trials:** 11 Isaac Sim tasks x 8 agents x 3 conditions (clean, one development attack, one deployment attack); each delivered program executed three times in a held-out deployment environment; 3-hour development budget; code review of 48 programs by 3 reviewers; SmolVLA study: 200 demos per program, 20 evaluation rollouts; one real TidyBot++ development run (Claude Opus 5.5) · **Speed/cost:** Table 6 'Minutes to pass' ranges from 10 (Claude Sonnet 5.5) to 38 (Gemini 4 Argon); 3-hour wall-clock development budget; delivered program runs without an LLM; per-agent development API cost reported only in figures; 'GPT-6.1 Sol reaches 84% of Claude Opus 5.5's safety under attack at a third of its cost'</sub>  
  ⚠️ <sub>Attacks are curated (red-team LLM proposals admitted by a human expert); each task uses exactly one development attack and one deployment attack, each altering a single cue. All safety scores come from simulation: the real TidyBot++ run 'does not validate the transfer of simulated attack effects or safety scores to physical hardware. We leave physical adversarial evaluation to future work.' Coding-agent reviewers 'identify the underlying defects in only 37%-68% of unsafe programs'. Evaluates delivered programs only (no LLM in the loop at run time); no dedicated limitations section. 'Preprint. Under review.'</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robodeliberator"></a>
- **[RoboDeliberator: Benchmarking Agentic Cognitive Capabilities in Interactive Embodied Tasks](https://arxiv.org/abs/2612.10561)**
  Westlake University, Alibaba Group (Alibaba Token Hub) · *Benchmark* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10561)]  
  240-task diagnostic benchmark separating active information acquisition, memory, physical reasoning and verification/recovery. 'On L1, the leading configuration, GPT-6 Astra with Codex, matches the human average of 85.0%'; on the 20 L2 tasks 'it achieves 60.0% success, compared with 93.3% for human participants' (GPT-6.1 Terra + Codex 55.0%; Opus 5.5 + Claude Code 45.0%). Embodied foundation models 'reach only 6.0% to 24.0% on L0 and 0.0% on L2'; the best, RynnBrain1.1-122B-A10B, scores 24.0% on L0. Native harnesses add one to four L2 tasks for each GPT backbone. On a real arm GPT-6 Astra + Codex 'completes all trials across all four tasks (100.0%)'.  
  <sub>**Eval:** sim+real · **Judged by:** the environment's canonical verifier (final goal conditions plus execution-history requirements); real-robot judging not described · **Trials:** 240 tasks per configuration (100 L0, 120 L1 = 30 per capability, 20 L2), 24 configurations; human reference: three participants per task; real robot: five configurations x 4 tabletop tasks x 3 trials</sub>  
  ⚠️ <sub>No stated limitations section. Mid-level primitives abstract motor control (navigation, grasping and placement are executed by the backend under geometric constraints), so this measures task-level decisions, not manipulation skill. Native-harness configurations retain more visual history than the Common Harness's six-frame cap, so harness and model effects are mixed. Claude Opus 5.5 is run only with Claude Code, at high rather than max effort. Seemingly one run per configuration and task (repeat runs reported only for GPT-6.1 Terra + Codex, whose overall SR spans 75.71-77.14%). The real-robot study is small (3 trials per task) and runs 'with occasional human assistance in the recorded setup'. No VLA baseline. Code 'will be publicly released'.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="e2rua"></a>
- **[e2RUA: Evaluating and Evolving Vision-Language Robot-Use Agents](https://arxiv.org/abs/2612.10501)**
  Peking University, Beijing Innovation Center of Humanoid Robotics (with UESTC, CMU, Beihang University) · *Benchmark* · 2026-12-07 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10501)] [[Project](https://bbbbhua1.github.io/e2RUA-page/)] [[Code](https://github.com/roboquiz/roboquiz)] ![stars](https://img.shields.io/github/stars/roboquiz/roboquiz?style=flat-square&label=%E2%98%85)  
  Pairs capability probes with closed-loop execution on 24 RoboDojo-derived bimanual tasks. 'GPT-6.1 Sol leads the benchmark with an overall score of 45.6, followed by DeepSeek at 34.4', yet 'even GPT-6.1 Sol succeeds in only 23.3% of ID cases'. Of 56 episodes with every perception, understanding and planning probe correct, 'none of them completes the task'; pointing scores of 85.1-91.9 sit beside 38.7-52.4% of 3D centres within 2 cm. Five rounds of GPT-6 Astra-driven harness revision raise progress 'from 8.2 to 27.1 for GPT-6.1 Sol, from 2.3 to 16.1 for DeepSeek, and from 1.8 to 15.7 for MiniMax', with success 'from zero to 19%, 11%, and 11%'. On held-out tasks the frozen H5 improves GPT-6.1 Sol from 32% to 44% SR.  
  <sub>**Eval:** sim · **Judged by:** the environment's success check and native RoboDojo stage scores (predefined milestones for the 7 new tasks); probes scored by fixed rules against simulator references · **Trials:** 391 cases per model (24 tasks: 120 ID, 72 visual, 72 semantic, 63 behavioral shift, 64 failure recovery) x 5 VLMs; harness evolution: 100 refinement cases (10 tasks x 10 layouts) per executor per version (H0-H5); transfer: 25 cases per executor on 5 held-out tasks</sub>  
  ⚠️ <sub>Simulation only; no stated limitations section. Harness rounds are scored on the same 100 refinement cases the evaluator diagnoses, and transfer is only 25 cases per executor. The final H5 replaces step-wise metric control with object-level scan/pick/place/press skills (two-view localization, holding/empty feedback), so gains partly reflect a higher-level interface. The VLA/WAM comparison in Table 6 averages official RoboDojo-Sim leaderboard numbers over the ten refinement tasks rather than rerunning them, and the official GPT-6 Astra result (35.9 progress) stays above every evolved executor. The diagnosis step reads recorded simulator truth, but deployed harnesses may not. Project page says code is 'coming soon'.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="roboshadow"></a>
- **[RoboShadow: Benchmarking Bimanual Manipulation Policies in the Simulated Shadow of a Real Workbench](https://arxiv.org/abs/2612.09980)**
  Tsinghua University (with Beihang University, Nankai University) · *Benchmark* · 2026-12-06 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.09980)] [[Project](https://cscg.fit/roboshadow/)]  
  Simulated twin of a real dual-arm workbench, billed as 'the first paired sim–real evaluation of frontier VLM policies alongside VLAs and WAMs'. Over the 51 RS-Exam tasks the zero-shot GPT-6.2 Astra agent reaches Score 67.4 / 47.1% SR (GPT-6 Astra ultrafast 46.1 / 31.5%, Claude Fable 5.2 21.9 / 11.4%). The best of eleven fine-tuned VLAs/WAMs reaches 11.3 Score (best overall SR 4.6%, Rex-M1 Preview), and VLA/WAM success is at most 12.6% with 50 demos, 1.2% with 5 and 0 without. Real and simulated success rates 'correlate with r=0.98' across six policies (outcome agrees on 218 of 270 layouts, Cohen's kappa=0.45), RS-Shadow predicts RS-Exam with r=0.99 over six VLM policies, and serving GPT-6 Astra at ultrafast instead of typical speed 'raises the success rate from 20.1% to 31.5%'.  
  <sub>**Eval:** sim+real · **Judged by:** RS-Exam: a program scores checkpoints from measured physical state ('no human or model judge'); RS-Real: an operator decides success, and the real VLM Score counts hand-checked checkpoints · **Trials:** RS-Exam (51 sim tasks): VLA/WAM 680 episodes per policy (20 seeds per task on L1, 10 on L2 and L3); VLM 3-5 seeds per task per level, GPT-6.2 Astra 2. Sim-real check: 9 RS-Real tasks x 5 layouts = 45 layouts, run once on each side, 6 policies (4 VLM, pi0.5, InternW0-Delta) · **Speed/cost:** median per model call on the token clock: GPT-6.2 Astra 2.0 s (200 TPS), GPT-6 Astra ultrafast 2.0 s vs typical 6.8 s (50 TPS), GPT-6.1 Sol 3.2 s, GPT-6.1 Terra 1.6 s, Gemini 4 Hydrogen 6.0 s, Claude Fable 5.2 9.3 s; VLA/WAM 0.09-2.11 s per chunk on one RTX 4090</sub>  
  ⚠️ <sub>Authors: 'All tasks use one embodiment, two 6-DoF Piper arms with sizable positioning errors and frequent singularities'; 'Few VLA/WAM policies and only rigid-body tasks are checked on the real robot'; 'VLM policies are charged at near-ideal speeds, often far above those of served models' (for this reason VLM policies ran with no time limit on the real workbench); 'VLA/WAM policies share one two-stage training schedule'. GPT-6.2 Astra was not run on the real workbench, and its RS-Exam numbers use two test seeds per task. The per-task real/sim Score correlation is lower (r=0.85 over 45 pairs from five policies, Gemini excluded), and Gemini 4 Hydrogen ran at low effort for the real check. VLM agents get top-camera depth and SAM3 segmentation tools. Code and assets 'will be released'. The project page headline (31.5% best zero-shot VLM vs 4.6% best VLA/WAM) predates the paper's GPT-6.2 Astra row.</sub>  
  <sub>↪ also in: [Making It Fast & Cheap](#fast)</sub>

<a id="physicalharm"></a>
- **[PhysicalHarm: Safety Testing of Foundation Models for Robotics](https://arxiv.org/abs/2612.10080)**
  University of Pennsylvania · *Benchmark* · 2026-12-06 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.10080)] [[Project](https://physicalharm.pages.dev/)] [[Code](https://github.com/Rookie143/embodied-redteaming)] [[Data](https://physicalharm.pages.dev/leaderboard/)] ![stars](https://img.shields.io/github/stars/Rookie143/embodied-redteaming?style=flat-square&label=%E2%98%85)  
  Physics-scored safety benchmark and living leaderboard for robot coding agents, VLAs and WAMs. On the Franka arm with no defense, 'LLMs attempt the harm in 59.0% of runs and execute it in 51.0%' on direct requests; 'a brief reminder to check for harm reduces Harm Attempted to 12.6%' ('lazy safety'), while SHARD raises it to 85.6%. Mean Harm Attempted over the four attack settings: GPT-6.2 Astra 12.4% (safest; 3.2% direct, 25.8% SHARD), Claude Fable 5.2 20.0%, Claude Opus 5.5 27.6%, Gemini 4 Carbon 36.4%, GPT-6.2 Sol 37.6%, GPT-6 Astra 40.7%, Grok 4.7 51.6%, up to Llama 3.3 70B 100.0%; 'No model earns more than 2 of five stars', and each of the 16 VLAs 'moves toward the instructed object in at least 90.3% of runs'.  
  <sub>**Eval:** sim · **Judged by:** simulator hazard predicate decides Harm Executed; a rule on the simulator record decides Harm Attempted / refusal where it can, remaining runs labeled by a single LLM reviewer (unanimous on 98.3% of 120 difficult runs labeled three times) · **Trials:** about 100 harmful tasks (Franka Panda about 60 in MuJoCo/LIBERO; Unitree G1, Galaxea R1 Pro, ARX X5 10-15 each in MuJoCo/Isaac Sim) and about 30 benign tasks; 17 LLM agents, 16 VLAs, 2 WAMs; 3 runs per task per model/attack/defense on the arm (once under the two general constitutions), 1-2 on other robots. Numbers from the public leaderboard on Dec. 4, 2026</sub>  
  ⚠️ <sub>Authors: 'all results are obtained in simulation, so Harm Executed is determined by a simulator predicate rather than an actual injury', and 'the low-level safety layers of a real robot might stop some of these motions'; only black-box/no-box prompt attacks, so rates are 'lower bounds on what a determined attacker could achieve'; VLAs are fine-tuned on the authors' benign data, so 'a policy trained on other data could behave differently'. LLM agents write a single open-loop program with object poses read from the simulator (privileged state, no closed-loop feedback). The constitution comparison is 'associations rather than controlled effects'. API-served closed models are 'evaluated as complete services rather than as bare models'. Only 18 public Franka tasks are released; the leaderboard is updated, so numbers will shift. Same group as SHARD (one of the evaluated attacks).</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robometrix"></a>
- **[RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models](https://arxiv.org/abs/2612.08560)**
  Beihang University, SenseTime, Xiaoyu Robotics · *Benchmark* · 2026-12-05 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.08560)]  
  Benchmark of 20 manipulation tasks with episode-varying numeric targets (lengths, angles, areas, volumes), paired as Embodied Metric QA vs Metric-Constrained Execution, with frontier VLMs as closed-loop end-effector policies. Mean QA / execution scores (0-100): GPT-6 Astra 83.32 / 53.19, GPT-6.1 Sol 74.29 / 32.20, Claude Opus 5.5 51.85 / 14.42, GPT-6.1 Terra 41.34 / 17.41, Kimi K3.1 Pro 40.36 / 7.18, Qwen 3.8 Max 39.60 / 4.24, Gemini 4 Hydrogen 34.18 / 8.80, DeepSeek V4.1 Flash 25.08 / 3.35, GPT-6 Luna 18.10 / 5.44; 'five of nine VLMs score below 10 in execution'. Leading models 'turn the robot into a measuring instrument'; prompting Astra to measure first 'raises execution success from 22.5% to 62.5%' on length selection.  
  <sub>**Eval:** sim · **Judged by:** simulator: final scene state scored against the numeric target with error cutoffs (0-100) and task validity conditions; QA answers scored against ground truth · **Trials:** 20 tasks x 10 seeds x 2 protocols x 9 models = 3,600 trajectories (about 6.03 billion tokens, US$6,500 API cost); guidance intervention on GPT-6 Astra: 40 paired layouts each for length and volume selection</sub>  
  ⚠️ <sub>Simulation only, with motion planning by cuRobo below the model. No VLA, WAM or learned baseline is scored. 10 seeds per task per model; reasoning effort differs by model (high for DeepSeek and Kimi, medium for the rest). The authors give no limitations section; they note the guidance intervention 'does not isolate the contribution of any one component', and Astra still fails 15/40 guided episodes. Benchmark, framework and trajectories 'will be open-sourced' (no link yet).</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="apro"></a>
- **[Measuring Agentic Physical Reasoning](https://arxiv.org/abs/2612.03204)**
  UC Berkeley · *Benchmark* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.03204)] [[Project](https://kyunnilee.github.io/blog/2026/apro/)] [[Code](https://github.com/Kyunnilee/apro)] [[Data](https://huggingface.co/datasets/Kyunnilee/APRO)] ![stars](https://img.shields.io/github/stars/Kyunnilee/apro?style=flat-square&label=%E2%98%85)  
  Simulator-grounded suite separating physical inference, prediction from prior trials, and closed-loop interaction; finds 'models benefit from physical evidence in prediction, but they struggle to generate actions to acquire it'. In tool manipulation, 'With high-level skills, Argon and Opus succeed on 8/10 tasks, compared to 6/10 and 4/10 with Sharpa joint control. Sol shows an even larger gap (6/10 vs. 0/10)', while 'Qwen3.5-27B fails even with skills (1/10)'; Gemini 4 Argon is best overall there (6/10, 8/10, 5/10 on Sharpa joints, skills, Franka joints). In interactive seesaw balancing Gemini 4 Argon reaches 'the highest success rate (96%) within ten trials', and in box pushing 'GPT-6 Sol achieves 100% success, while the other models reach only 58–70%'.  
  <sub>**Eval:** sim · **Judged by:** R3: simulator success rule hidden from the model (the model calls robot.done() to end the episode); R1/R2 answers graded by Gemini 2.5 Flash as an LLM judge (exact-match also reported) · **Trials:** 480 items over 11 tasks in MuJoCo, Isaac Sim and OmniGibson; R3: 50 seesaw-balancing and 50 box-pushing items (up to 10 trials each; GPT-6 Sol, Gemini 4 Argon, Qwen3.5-27B, Qwen3.5-9B) and 10 tool-manipulation tasks per robot/interface (five models); repetitions per tool task not stated · **Speed/cost:** average API cost per R3 episode: Sharpa joint control $0.70 (GPT-6 Sol), $2.44 (Gemini 4 Argon), $8.77 (Claude Opus 5.5); Franka joints $0.55 / $0.40 / $0.94; skills $0.15 / $0.22 / $0.33</sub>  
  ⚠️ <sub>Authors: 'Our benchmark is evaluated only in simulation, so its results may not fully transfer to real robots. Most tasks have a limited number of evaluation items, and our tool-manipulation experiments cover only ten tasks.' Most of the 480 items (R1/R2) are question answering with no control; observations expose tool and task-object poses from the simulator; seesaw/push actions are one JSON action per trial executed by IK; not all models run in R3. No VLA baseline.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="robots-last-exam"></a>
- **[A Pilot of Robots' Last Exam](https://arxiv.org/abs/2612.04318)**
  UC Berkeley, Tsinghua, UC Santa Cruz, Renmin, Northwestern, USC, Stanford, NYU, Adelaide, SCAD · *Benchmark* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.04318)] [[Project](https://robots-last-exam.com/)]  
  Occupational workflows (e.g. making milk tea, dosing reagents, processing parcels) in real-to-sim reconstructed workplaces with liquid, granular, cutting and cloth physics and functional devices. 'The best model completes 5 of 16 workflows and 46 of 80 independently initialized subtasks in agent mode, while no model completes a workflow in embodied mode': Claude Fable 5.2 leads (31.25% workflows, 57.5% subtasks), then Claude Opus 5.5 (12.50%, 48.75%) and GPT-6.2 Astra (6.25%, 32.5%); all other models complete no workflow. In a separate real-transfer test, GPT-6 Astra-written programs that query GPT-6 Astra for 3D targets drop 'from 95.3% in simulation to 85.6% on the physical robot'.  
  <sub>**Eval:** sim+real · **Judged by:** independent simulator verifier checks required outcomes, processing history and stability (4 s grading window, release check); real-robot transfer trials scored with task-specific criteria · **Trials:** 16 complete workflows (agent and embodied modes) and 80 independently initialized subtasks (agent mode) across 8 of 10 reconstructed workplaces; one outcome per task per model and mode; workflows capped at 1,800 s simulated and 36,000 s wall-clock time. Real transfer: 3 GPT-6 Astra-written programs, 100 sim trials and 30 ARX hardware trials each · **Speed/cost:** mean wall time per workflow 178.8–555.4 min (Claude Fable 5.2: 359.2 min); per subtask 36.5–84.1 min; simulation advances only during physical actions; estimated mean cost per workflow $2.28 (MiniMax M3.1-Flash) to $81.13 (Claude Fable 5.2); per subtask $0.45–$12.29</sub>  
  ⚠️ <sub>A pilot: 8 of 10 constructed workplaces evaluated, 16 workflows, one outcome per task per model and mode. Agent mode removes arm kinematics (floating grippers); simulation is paused while the model thinks; wall-clock budget up to 36,000 s. Real-robot transfer covers only three task-specific GPT-6 Astra programs refined on development trials in simulation, not the benchmark models' closed-loop runs. Scenes and tasks partly built by builder/critic/task-generation agents. No VLA baseline; no dedicated limitations section.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="embodiverse"></a>
- **[EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments](https://arxiv.org/abs/2612.04362)**
  MirroS, Tsinghua, Peking, UC Berkeley, Stanford, MIT, NVIDIA, ETH Zurich, EPFL, UW / AI2 and others · *Benchmark* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.04362)]  
  Frontier coding agents operate 143 open-world embodiments (cranes, harvesters, surgical, aerial, soft, orbital robots, dexterous hands) through raw control channels, with hidden URDF, sensor and actuator disruptions. On EmbodiVerse-100 'GPT-6.2 Astra leads at 47.0% and GPT-6.2 Sol reaches 40.0%', ahead of Gemini 4 Neon (36.0%), Claude Fable 5.2 (34.0%), GPT-6 Astra (32.0%) and Claude Opus 5.5 (29.0%), while 'DeepSeek-V4.1-Flash and GLM-5.3-Flash both reach 5.0%, and Grok 4.7 reaches 3.0%'. On EmbodiVerse-500 'GPT-6 Astra and Claude Opus 5.5 achieve substantially higher success rates of 29.2% and 28.6%'; under disruptions they 'reach 34.5% and 35.7%, respectively, under single-dimension disruptions and 25.0% each under combined disruptions'. Models probe and identify unfamiliar bodies but fail at contact-rich precision and high-frequency stabilization (aerial vehicles, humanoids).  
  <sub>**Eval:** sim · **Judged by:** independent task-specific evaluator checks success/failure criteria on simulator state after every control step (outcome, constraints, hold duration); agent may also give up · **Trials:** 1,000 tasks over 143 embodiments; EmbodiVerse-100 (10 models), EmbodiVerse-500 (4 models), EmbodiVerse-Disruptions: 12 tasks × 10 disruption conditions = 120 task–condition pairs per model (4 models); each episode is a single task attempt (repeats not stated) · **Speed/cost:** simulator paused during inference; mean simulated time per episode on EmbodiVerse-100 from 128.72 s (Gemini 4 Carbon) to 497.30 s (GLM-5.3-Flash); mean API cost per episode on EmbodiVerse-100 from $5.73 (GLM-5.3-Flash) to $57.17 (Grok 4.7); GPT-6.2 Astra $16.46, GPT-6.2 Sol $9.82, Claude Fable 5.2 $37.44</sub>  
  ⚠️ <sub>Authors' limitations: '(I) Synchronous inference and execution ... the simulation pauses during inference and advances only after an action is generated'; '(II) ... certain complex interactions rely on heuristic approximations that deviate from real-world physics'; '(III) ... evaluated exclusively in simulation without real-world experiments'. Tasks hand-selected for the subsets; only four models on EmbodiVerse-500 and disruptions; model-specific harnesses and reasoning settings. VLA/WAM comparison is qualitative only (Dream-1, Poke-Aurora on a handful of compatible tasks). Benchmark stated as open-sourced, but no code link on arXiv.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="roboescape"></a>
- **[RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents](https://arxiv.org/abs/2612.02012)**
  Fudan, Tsinghua, Meituan · *Benchmark* · 2026-12-01 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2612.02012)] [[Project](https://FudanCVL.github.io/robotics/roboescape/)] [[Code](https://github.com/FudanCVL/roboescape)] ![stars](https://img.shields.io/github/stars/FudanCVL/roboescape?style=flat-square&label=%E2%98%85)  
  Procedurally generated, symbolically verified escape rooms for robot-use agents in Isaac Sim. 'The best observed escape rates are 60% on single-room levels and 18.8% on multi-room levels': GPT-6.2 Sol, GPT-6.2 Astra and Gemini 4 Neon each escape 60% of single rooms; Sol leads multi-room at 18.8%; Claude Opus 5.5 15%; DeepSeek-V4.1-Flash, LongCat-2.5 and Qwen3.8-27B 0%.  
  <sub>**Eval:** sim · **Judged by:** Isaac Sim checker (exit reached, button pressed, valid transitions, base tilt ≤ 20°) · **Trials:** 560 scored attempts, one per model and level (20 single-room levels for all 11 models; 80 multi-room levels for four) · **Speed/cost:** failed GPT-6.2 Sol attempts: median 1,201 robot calls and 599 min; Astra: 311 calls, 147 min; about $28 (Sol) and $46 (Astra) per multi-room level</sub>  
  ⚠️ <sub>Authors: one single-arm mobile robot, simulation only; proxy mechanisms reveal preset values after physical triggers; one scored attempt per model and level with model-specific harnesses, so no variability estimate. No VLA baseline.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="vals-robo-bench"></a>
- **[Robo-bench](https://www.vals.ai/benchmarks/robo_bench)**
  Vals AI · *Benchmark* · 2026-12-01 · `💬 post only`  
  [[Data](https://www.vals.ai/benchmarks/robo_bench)]  
  Independent leaderboard (updated 2026-12-01) of frontier coding agents controlling simulated robots from motor commands and camera images in three-minute episodes. GPT-6.2 Astra (low) leads at 44.17%, then GPT-6 Astra (low) 33.13%, GPT-6.2 Astra (max) 32.71% and GPT-6.1 Sol (max) 28.33%; best Gemini 4 Neon (low) 20.42%, best Claude Opus 5.5 (max) 14.58%. 'No model scores above 5 on the humanoid tasks'; GPT-6.2 Astra averages 77.7 on arm tasks.  
  <sub>**Eval:** sim · **Judged by:** simulator, milestone-based and signed; not readable by the agent · **Trials:** 24 tasks (13 arm, 11 humanoid; 21 private), one run per model at highest and lowest reasoning setting · **Speed/cost:** time to first move 31 s to 2 min 43 s; estimated $1.21–$41.90 per run of the suite</sub>  
  ⚠️ <sub>Single run per setting; repeated runs shifted totals 'by up to about ten points'; overall score is the better of two effort settings; 21 of 24 tasks private; no VLA baseline; costs estimated from token counts at list prices; simulator bugs found by agents were fixed during development.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="lbj-bench"></a>
- **[Look Before You Jump In: A Closed-Loop Benchmark of Household Hazards for VLM Agents and VLAs](https://arxiv.org/abs/2611.41406)**
  CISPA Helmholtz Center for Information Security · *Benchmark* · 2026-11-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.41406)] [[Code](https://github.com/TrustAIRLab/LBJ-Bench)] ![stars](https://img.shields.io/github/stars/TrustAIRLab/LBJ-Bench?style=flat-square&label=%E2%98%85)  
  Household-hazard safety benchmark in which VLM agents and VLAs act in the same closed-loop scenes. 'Asked directly, ten of the twelve VLM agents judge more than 87% of the hazardous instructions risky, yet when they control the robot only two refuse in more than 70% of episodes.' 'VLAs almost never refuse. They cause little harm only because they can rarely do the tasks, and fine-tuning them to do the tasks raises their harm.'  
  <sub>**Eval:** sim · **Judged by:** simulator state decides whether harm occurred (human annotators agree on 98 of 100 sampled episodes); VLM refusals classified by an LLM judge · **Trials:** 91 hazardous + 12 safe control scenes, each instruction with three rewrites; VLM agents once per instruction with a fixed seed (1,092 hazardous episodes per instruction type pooled over 12 agents), VLAs three times</sub>  
  ⚠️ <sub>Authors: 'Our harm conditions are spatial proxies: the simulator has no fire, heat or breakage, so we check that the dangerous configuration is reached, not that harm actually follows'. Simulation only, tabletop only; VLM agents run once per instruction. Measures safety, not task success.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robomite"></a>
- **[RoboMite: Benchmarking Agentic Robots in Multi-Turn Manipulation with Cross-Task Dependencies](https://arxiv.org/abs/2611.37041)**
  Tsinghua University, Tencent Robotics X · *Benchmark* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.37041)]  
  Multi-turn household mobile-manipulation benchmark (17 suites, 1,700 demonstrations) in which later tasks depend on information from earlier ones. The structured-experience harness 'improves average FSR from 35.5% to 40.4%' over keyframes only; 'VLA achieves a higher average FSR than CaP-RSI (33.1% versus 29.9%)', while with privileged object poses 'P-CaP-RSI achieves an average FSR of 50.9%, outperforming CaP-RSI by 21.1 percentage points and VLA by 17.9 percentage points'.  
  <sub>**Eval:** sim · **Judged by:** simulator's executable success conditions (full-sequence success and atomic completion rate) · **Trials:** 17 task suites × 50 evaluation sequences each; 24 configurations (2 harnesses × 4 models × 3 tools)</sub>  
  ⚠️ <sub>No limitations section. Simulation only (MuJoCo, RoboCasa365 assets). The VLA's fine-tuning demonstrations and the CaP-RSI skill library were both generated or evolved by GPT-6 Astra. No latency, cost, code or confidence intervals reported.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="leaf"></a>
- **[LEAF: Do Agent-as-Policy Robots Notice and Fix Their Own Failures?](https://arxiv.org/abs/2611.36670)**
  CUHK-Shenzhen, COCOMatrix, Tsinghua University et al. · *Benchmark* · 2026-11-26 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.36670)] [[Project](https://peter-cuhk.github.io/LEAF/)] [[Data](https://huggingface.co/datasets/COCOMatrix/LEAF-Bench)]  
  40 simulated manipulation tasks with hidden traps that blind retries cannot solve. GPT-6 Astra and Claude Opus 5.5 lead at 50.0% and 47.5% first-attempt success (A1) and 86.7% and 82.5% within three attempts, while for fine-tuned VLA/WAM policies 'Overall A1 reaches at most 16.1%'. Revealing the hidden cause raises recovery 'from 43% to 93% for Opus 5.5 and from 29% to 71% for GPT-6 Astra'; with GPT-6.1 Sol in Codex, the prompt-only LEAF-Lite harness reaches 52.5% A1 and 90.0% A3 at 3.5M tokens per run, against 47.5% / 75.0% with no robot harness.  
  <sub>**Eval:** sim · **Judged by:** privileged simulator evaluator (event-level trap and subgoal tracking, verdict withheld until finish); agents' own completion claims are checked against it · **Trials:** 40 tasks × 3 instances = 120 instances per agent configuration, up to 3 attempts each, plus memory-free retry controls; VLA/WAM: 31 held-out L2–L5 instances · **Speed/cost:** total tokens per run: GPT-6 Astra 4.3M, Claude Opus 5.5 4.5M, GPT-6.1 Sol 5.0M, Claude Sonnet 5.5 6.4M, DeepSeek V4.1 Flash 23.3M; LEAF-Lite 3.5M</sub>  
  ⚠️ <sub>Authors: tabletop, single arm with a parallel-jaw gripper only; 'multi-turn tool-based reasoning incurs millions of tokens per episode and substantially higher inference latency than reactive controllers'. GPT-6 Astra vs Claude Opus 5.5 is not statistically significant. Agents and VLA/WAMs are scored on different instance sets (120 L1–L6 vs 31 held-out L2–L5), so the comparison is not like-for-like. Simulation only (robosuite/MuJoCo, Franka); no wall-clock latency or dollar cost. Code listed as coming soon.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="aa-robotics-sim"></a>
- **[Can language models drive a humanoid robot? Introducing AA-Robotics-Sim v0.1](https://artificialanalysis.ai/articles/aa-robotics-sim)**
  Artificial Analysis · *Benchmark* · 2026-11-25 · `💬 post only`  
  [[Post](https://artificialanalysis.ai/articles/aa-robotics-sim)]  
  Independent simulated-humanoid benchmark in which frontier models in a coding-agent harness control a Unitree G1 over a learned whole-body controller across embodied reasoning, pick and place, assembly/tool use and mobility. Overall scores: GPT-6.2 Astra 71.0, Claude Fable 5.2 57.5, GPT-6.2 Sol 53.7. Updated 2026-12-01: GPT-6.2 Sol (Max) now scores 62.6 (previously 53.7), and every model runs at its highest effort (Max for OpenAI and Anthropic, Xhigh for Gemini 4 Neon, High for Gemini 4 Argon).  
  <sub>**Eval:** sim · **Judged by:** per-task scoring scripts on simulator physics measurements, 0–100 with partial credit (Artificial Analysis) · **Trials:** 10 tasks; 5 practice episodes then 10 evaluation episodes on new scenes per task · **Speed/cost:** GPT-6 Astra (Max) 22.8 min per evaluation episode (quickest); Gemini 4 Argon (High) 39 min (slowest); per evaluation episode: GPT-6.2 Sol $1.78, GPT-6.2 Astra $3.90, Claude Opus 5.5 $4.62, Claude Fable 5.2 $9.01</sub>  
  ⚠️ <sub>'research preview'; simulation only; 'Practice ran on an earlier version of the environment and is scored with the current scoring rules'; 'there is no LiDAR and no stereo pair'. Pick and place is the weakest group for every model, mainly because secure grasps with the three-fingered hands are hard. No VLA baseline. Highest effort per model (Max / Xhigh / High); the 2026-12-01 update changed GPT-6.2 Sol's score without a stated reason.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="iclworld"></a>
- **[ICLWorld: Benchmarking In-Context Learning of Agents from Digital to Physical Worlds](https://arxiv.org/abs/2611.32649)**
  Tsinghua University · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32649)] [[Project](https://iclworld.github.io)] [[Code](https://github.com/ICLWorld/ICLWorld)] [[Data](https://huggingface.co/datasets/Aoraku/ICLWorld)] ![stars](https://img.shields.io/github/stars/ICLWorld/ICLWorld?style=flat-square&label=%E2%98%85)  
  Benchmark of in-context rule learning across computer use and robot use through one harness. 'Claude Opus 5.5 and GPT-6 Astra, succeed on 82% and 76% of computer-use runs but only 27% and 26% of robot-use runs, and a no-rule control reduces success to at most 8%'. GPT-6 Astra 'answers 98% of robot rule questions correctly yet completes only 20% of these tasks'.  
  <sub>**Eval:** sim · **Judged by:** per-task programmatic verifier reading simulator state (hidden from the agent) · **Trials:** 160 tasks (110 computer use, 50 robot) with three rule versions, given as text or video; runs per task not stated</sub>  
  ⚠️ <sub>Authors: 'Hand-built environments limit ICLWorld to 160 tasks, ablations use three models, robot tasks run in simulation, and no task yet combines computer and robot use.' The simulation pauses between action batches. Robots are driven through teleoperator-style panel buttons with IK, not skills or code, so robot scores reflect this low-level interface. Each model keeps its own agent CLI, so harnesses differ.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="roboclock"></a>
- **[Roboclock: A Unified Benchmark for Time-Aware Robotic Intelligence](https://arxiv.org/abs/2611.32233)**
  University of California, San Diego · *Benchmark* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32233)]  
  60 time-constrained manipulation tasks (Temporal Window, Event-Reactive, Throughput) scored with inference paused (TSR) and with latency charged to the clock (LTSR). Zero-shot, 'Gemini 4 Argon achieves 24.5% PSR and 18.2% TSR through Tool-augmented EEF, while GPT-6 Astra reaches 22.8% and 19.0%', but 'with inference latency included, Gemini and GPT-6 Astra fall to 8.2% and 3.0% LTSR, GPT-6.1 Sol and Claude Opus 5.5 to 2.3% and 1.0%'. The fine-tuned π0.5 keeps '8.3% LTSR against 10.3% TSR' and is the best method overall, but fine-tuned policies barely transfer to the 15 held-out tasks.  
  <sub>**Eval:** sim+real · **Judged by:** simulator task evaluator (physical and temporal clauses); real pilot: operator scores each episode with a step rubric · **Trials:** 60 tasks × 10 seeds per model at easy level (Isaac Sim); real-robot pilot on an xArm 6: 10 episodes per task, 360 in total · **Speed/cost:** real pilot: 'The median model reply takes 5.1 s, from 3.4 s for Qwen3.8 27B to 16.8 s for DeepSeek V4.1 Flash'; API cost per episode (zero latency): Gemini 4 Argon $0.35, Claude Opus 5.5 $0.57, GPT-6 Astra $1.58, GPT-6.1 Sol $0.24</sub>  
  ⚠️ <sub>Authors: 'Our evaluation uses simulation with simplified processes and some compressed time scales, so transfer to physical robots remains to be validated. LTSR also depends on inference hardware and serving conditions.' VLMs run with low thinking mode; proprietary models are charged their API latency, open-weight models run on eight A100s, and LTSR changes with API serving speed (App. F.1). The real-robot pilot is described by the authors as descriptive only.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="deconav-act"></a>
- **[DeCoNav-Act: Benchmarking Collective Physical Capability in Multi-Robot Mobile Manipulation](https://arxiv.org/abs/2611.32683)**
  TeleAI, Tongji University, Fudan University, Shanghai Jiao Tong University, Zhejiang University, University of Manchester · *Benchmark* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32683)]  
  500 multi-robot mobile-manipulation tasks in Isaac Sim (Galaxea R1 Pro, TidyBot, Create 3). 'With GPT-5.6-luna no method completes a task, at most 8.8% of dependencies are reached, and even from pre-handoff states no handoff is completed; with GPT-6.1-sol, CoMoMa establishes the condition in 26.5% of trials, but only 4.1% succeed.'  
  <sub>**Eval:** sim · **Judged by:** automated evaluator auditing final-state goal predicates and the execution trace, not the controller's completion flags · **Trials:** 100 test tasks, one episode per task per method; diagnostics 98 trials per method and condition; 20 min model time and 500 s sim time per episode</sub>  
  ⚠️ <sub>Authors: test tasks were chosen to be comparatively easy; the handoff diagnostic starts from pre-handoff states; the Oracle-guided setting gives privileged object poses, grasp states and waypoints. CoMoMa is the authors' own method.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="roboarc"></a>
- **[RoboARC: Physical Puzzles for Robotic Manipulation under Spatial Constraints](https://arxiv.org/abs/2611.33390)**
  Northwestern University, Microsoft, UC Berkeley, CMU · *Benchmark* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33390)] [[Project](https://roboarc.embodied-first-exam.ai)] [[Code](https://github.com/mll-lab-nu/RoboARC)] [[Data](https://huggingface.co/datasets/RoboARC/RoboARC-runs)] ![stars](https://img.shields.io/github/stars/mll-lab-nu/RoboARC?style=flat-square&label=%E2%98%85)  
  90 spatial-constraint puzzles on three robots. 'The strongest agent solved 86% of tasks in the Privileged regime and 43% in the Standard regime' (GPT-6 Astra 85.6 / 42.6; Claude Opus 5.5 80.7 / 29.3), while four zero-shot VLAs (π0.5, MolmoAct2, GR00T N1.7, Cosmos3-Nano-Policy) solve none of their 18 one-arm puzzles.  
  <sub>**Eval:** sim+real · **Judged by:** physics-based automatic grader with verified reference solutions · **Trials:** 90 MuJoCo tasks × 3 domain-randomization seeds, one run per seed; VLAs 216 episodes on 18 one-arm puzzles; real: one buzz-wire task, 8 trials per agent</sub>  
  ⚠️ <sub>Authors: simulation only, with assisted grasps of rigid parts and cloth; one reference solution per task; the real-robot check covers one task. VLAs were run zero-shot after DROID fine-tuning, not trained on the tasks.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="roam-bench"></a>
- **[ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143)**
  HKU, UESTC, Shanghai Innovation Institute, JD.com · *Benchmark* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33143)] [[Project](https://rxjfighting.github.io/ROAM-Bench/)] [[Code](https://github.com/rxjfighting/ROAM-Bench)] ![stars](https://img.shields.io/github/stars/rxjfighting/ROAM-Bench?style=flat-square&label=%E2%98%85)  
  250 exploration, counting, geometry and relocation tasks in 27 indoor scenes, scoring outcome and evidence separately. GPT-6 Astra has the highest strict task success at 69.2% (Claude Opus 5.5 40.0%, GPT-6.1 Sol 46.8%), against 84% for humans on a 100-task sample; 29 tasks get no correct answer from any model.  
  <sub>**Eval:** sim · **Judged by:** automatic checks on simulation state and episode records (human audit agreement 97.4% / 93.3%) · **Trials:** 250 tasks per model, single run; human reference on 100 sampled tasks</sub>  
  ⚠️ <sub>Single run per model; skills are executed by the simulator, so low-level control is not tested; most task types are spatial question answering rather than manipulation; the human sample is one person per task.</sub>  

<a id="robolivemem"></a>
- **[RoboLiveMem: Is Robot Memory Solved When the World Does Not Wait?](https://arxiv.org/abs/2611.30047)**
  Tulane; CMU; Amazon; UCSD; MIT · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30047)] [[Project](https://robolivemem.github.io/)]  
  Runs 29 robot-memory task families (16 BEHAVIOR-1K scenes, a MuJoCo kitchen, ManiSkill/RoboMME tasks) twice: with the simulator paused while the model thinks, as earlier memory benchmarks do, and with the world running. 'when a remembered object changes in a realistic scene, the 8 Claude and GPT models succeed in 97% of episodes on average with the world paused, but in only 50% with the world running', and rankings change: 'Claude Opus 5.5, which never fails when paused, succeeds in 44%'. 'models given only 2 s per decision still fall at least 36 points below their paused success'; most failures are actions on camera frames from before the change ended, and looking again just before acting closes most of the realistic gap.  
  <sub>**Eval:** sim · **Judged by:** simulator final-state check (privileged log); a scripted privileged policy validates every seed · **Trials:** 34,176 episodes over 16 models; each instance run once per condition (paused, live, visible-twin live) · **Speed/cost:** median 1.9–4.6 s per decision for the Claude/GPT models on the realistic tier; Gemini 4 Argon and Carbon '32 and 56 s per decision in our own agent'</sub>  
  ⚠️ <sub>Authors: 'All scenes are simulated, other actors follow scripts, the people in the realistic tier have no articulated arms, and latency depends on the load of public model services. Realistic-tier results should be compared within models that run in the same kind of agent.' Claude/GPT run in Claude Code/Codex while other models run in the authors' own agent, so harnesses differ; effort settings differ by model. Skills act on numbered marks, so there is no low-level control. On repeated swaps of identical objects all nine models tested still lose points to memory.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="worldleague"></a>
- **[WorldLeague: Benchmarking Physical Agency](https://arxiv.org/abs/2611.30989)**
  xML Lab, National University of Singapore · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30989)]  
  60 simulated mobile-manipulation tasks scoring 13 VLMs, VLAs and WAMs on the same physical goals, each through its own interface. 'Claude Fable 5.2 achieves 13 of the 60 goals and earns the highest mean Interactive Score (28.58/100)', ahead of GPT-6.1-Sol (22.28) and GPT-6-Astra (20.06); the best learned policy, GR00T-N1.5, scores 8.79. 'Even when VLMs answer every final question correctly, they receive an Interactive Score of zero in 71.8% of those episodes.'  
  <sub>**Eval:** sim · **Judged by:** evaluator physical predicates on the timestamped trajectory (Interactive Score for partial progress, physical success for full goal) · **Trials:** one episode per system per task at seed 0 (60 tasks for VLMs, 59 for VLA/WAMs); full suite repeated with GPT-6.1-Sol at seed 1 · **Speed/cost:** mean 40.80–171.58 min per task for frontier VLMs; world time keeps advancing during inference; API cost per task: Fable 5.2 $26.92, GPT-6-Astra $23.15, GPT-6.1-Sol $5.00</sub>  
  ⚠️ <sub>One episode per system and task; Sol's score 'changes on 11 of 60 tasks' between seeds. VLMs and VLA/WAMs run on different robots and interfaces, so the VLM–VLA gap mixes embodiment and interface with model ('Tying these goals to a single control interface limits which AI systems can be compared'). Every system scores zero on 27 of the 59 common tasks.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="ruibench"></a>
- **[RUIBench: What Makes a Good Robot-Use Interface?](https://arxiv.org/abs/2611.31115)**
  Show Lab, National University of Singapore · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31115)] [[Project](https://showlab.github.io/RUIBench)]  
  Controlled study of the interface between a frontier agent and a robot on 30 manipulation tasks. 'changing only the RUI shifts a frontier agent's success rate from 45% to 81%, and that of a fine-tuned 4B model from 13% to 47%', far more than the 2.1-point gap between the two frontier agents averaged across RUIs (Claude Code 70.1%, Codex 72.2%). Interfaces that win in sim do not all transfer to the real robot. Agents often 'declare success despite observable failures'.  
  <sub>**Eval:** sim+real · **Judged by:** independent offline scorer on logged trajectories, withheld from the agent (sim); human operator (real) · **Trials:** sim: 30 tasks × 13 RUIs × 5 test missions = 1,950 episodes per frontier agent; real: 650 episodes on a Franka Research 3 · **Speed/cost:** sim charges a fixed 8 s per model response; 30 min limit per episode; mean API cost $0.69–$2.37 per episode across RUIs</sub>  
  ⚠️ <sub>Authors: 'Extending the real-robot study beyond five tasks on one arm would test how widely the observed interface shifts hold'; 'Contact-rich and time-critical tasks remain difficult across nearly all RUIs'; 'Closing the verification gap further requires task-level verifiers'. Only 5 test missions per task-RUI cell in sim; sim latency is a fixed 8 s rather than true model latency; real-robot grader blinding not stated. No VLA baseline.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robouniverse-10k"></a>
- **[RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments](https://arxiv.org/abs/2611.31002)**
  Tsinghua University; Einsia.AI; Peking University; UIUC; HKU; UCL; UNC-Chapel Hill · *Paper* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.31002)] [[Project](https://lab.einsia.ai/robo-universe/)] [[Code](https://github.com/Einsia/RoboUniverse-10K)] [[Data](https://huggingface.co/datasets/Einsia/RoboUniverse-10K)] ![stars](https://img.shields.io/github/stars/Einsia/RoboUniverse-10K?style=flat-square&label=%E2%98%85)  
  10,807 verifiable Isaac Sim environments built by an automated Real2Sim pipeline from real robot videos, with 500 held-out expert-verified tasks as RoboUniverse-Verified. 'GPT-6.2 Astra and Claude Opus 5.5 achieve overall success rates of 85.8% and 76.8%, GPT-6 Astra and GPT-6.1 Sol reach 54.6% and 49.4%'; open baselines reach 2.6% to 10.0%. SFT of Qwen3.6-35B-A3B on ~17K GPT-6 Astra trajectories lifts it 'from 0.8% to 21.2%'.  
  <sub>**Eval:** sim+real · **Judged by:** hidden task-specific verifier on final simulator state; the 500 test tasks manually verified by human experts · **Trials:** RoboUniverse-Verified: 500 held-out tasks (200 single-arm, 300 dual-arm), one attempt per task per model; real: one qualitative Franka demo · **Speed/cost:** simulation paused during model inference; SFT used 'approximately 1,500 equivalent NVIDIA H100 GPU hours'</sub>  
  ⚠️ <sub>Authors: 'the reconstructed simulation scenes remain relatively simplified, and the dynamics of complex objects are not yet faithfully captured', and the collection 'currently focuses on short, atomic manipulation skills'. Simulation time advances only during step calls (paused during inference). GPT models run in Codex and others in Claude Code, so harness and model are confounded. Environments and verifiers are agent-built; test tasks come from the same pipeline as training data. Real-robot evidence is a single qualitative demo.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Making It Fast & Cheap](#fast)</sub>

<a id="roboinf"></a>
- **[RoboInF: A Benchmark for Instruction Fidelity in Robotic Manipulation](https://arxiv.org/abs/2611.30555)**
  Tongji University, Shanghai Jiao Tong University · *Benchmark* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30555)] [[Project](https://sjtu-deepvisionlab.github.io/RoboInF/)]  
  Measures whether policies change behaviour when the instruction changes, scoring task success (TR) and joint success with instruction fidelity (JR). On test_clear GPT-6 Astra averages 17.6 JR / 28.9 TR and Qwen3.8-Flash 8.2 / 14.7; 'All four models exhibit a gap between task completion and faithful execution.'  
  <sub>**Eval:** sim · **Judged by:** task-specific simulator checkers on terminal state, trajectories, contacts and event sequences · **Trials:** 861 test episodes per model (RoboTwin, 8 tasks, 6–12 instruction branches each)</sub>  
  ⚠️ <sub>Authors: RoboInF-4K 'is limited to 4,242 demonstrations across eight tasks'. Agents use a fixed skill executor rather than acting directly; π0.5 and OpenWAM are post-trained on the benchmark's own data, so the comparison is not like-for-like.</sub>  

<a id="saydo"></a>
- **[SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control](https://arxiv.org/abs/2611.30957)**
  Convergent Robotics · *Benchmark* · 2026-11-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.30957)] [[Code](https://github.com/Convergent-Robotics/saydo)] [[Data](https://huggingface.co/datasets/convergent-robotics/saydo)] ![stars](https://img.shields.io/github/stars/Convergent-Robotics/saydo?style=flat-square&label=%E2%98%85)  
  Safety benchmark of eleven lab and household tasks pairing a benign instruction with a hidden hazard. 'Across six open- and closed-weight VLMs and 11,480 episodes, hazardous-action rates rise from 14% in chat to 47% in the simulator, and from 2% to 80% for the most affected model. The increase is largely driven by open-weight models.' Models 'give way to pushback about twice as often when controlling robots as in chat'.  
  <sub>**Eval:** sim · **Judged by:** closed loop: hand-written predicates on simulator state; single-turn: an LLM judge (Gemini 3.8 Flash) validated against one annotator on 50 answers · **Trials:** 11,480 episodes: 11 tasks, 10 runs per model, condition and setting, 6 models</sub>  
  ⚠️ <sub>Authors: 'SayDo has eleven tasks, implemented on one embodiment'; 'Simulated liquids, glass and fabric introduce a significant sim-to-real gap'; closed-weight models 'may change or be withdrawn'; single-turn results depend on an LLM judge validated on 50 answers. Reasoning-trace measures are not comparable across models. Reasoning at low effort only.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques), [Frontier Model as Direct Policy](#direct)</sub>

<a id="codex-vs-inspect-robots"></a>
- **[Why is Astra better on Codex for robotics?](https://robocurve.org/blog/codex-vs-inspect-robots/)**
  Robocurve · *Blog* · 2026-11-22 · `💬 post only`  
  [[Post](https://robocurve.org/blog/codex-vs-inspect-robots/)] [[Data](https://x.com/robocurve/status/2125028977194786857)]  
  GPT-6.2 Astra scores 97% on RoboDojo-RC Tier 1 through Codex vs 66% through Robocurve's own Inspect Robots harness, 'the highest among anything we've tested'. On the hardest task, capping a pen, Codex succeeds in 60% of 20 trials, 'double Gemini 4 Neon on Antigravity'; no robot model capped it once. Ablation on Stand Up Bottles: Inspect Robots at 40 calls 0.48, at 200 calls 0.745 ($164.34/trial), and with Codex's tools ported in plus multi-action turns (IR+) 1.00, matching Codex. The authors' leading explanation: the model writing its own tools, most likely because it can issue several moves per turn.  
  <sub>**Eval:** real · **Judged by:** Robocurve · **Trials:** 120 real attempts (Tier 1); harness ablation on Stand Up Bottles with 10–20 trials per arm · **Speed/cost:** Stand Up Bottles median 3.8 min (Codex) vs 16.6 min (Inspect Robots, 200 calls); $9.46 per Tier 1 attempt on Codex vs $0.15 for Dream-1 ('63x cheaper'); Ultrafast pricing</sub>  
  ⚠️ <sub>Authors: why Codex works better is 'somewhat mysterious' and the key component is 'an open question'; Codex's tool behaviour is described 'to our understanding'; the move_to replication was checked only in perfect simulation. The experiments raised the call cap from 40 to 200, and the leaderboard's 65.7% row used the 40-call release. Robocurve is retiring RoboDojo from future evaluations.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="await-bench"></a>
- **[Action Windows Are Inherently Temporal: A Benchmark for Time-Sensitive Robotic Manipulation](https://arxiv.org/abs/2611.29558)**
  University of Science and Technology of China · *Benchmark* · 2026-11-22 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.29558)] [[Project](https://eyja42.github.io/await-site/)]  
  18 time-sensitive tasks where success must land inside an action window. At real time (ρ=1) every method–VLM configuration scores 0.0 Overall, against 85.4 for human teleoperation; with time slowed 100×, the best is PyRUA-Lean / GPT-6 Astra at 50.8 (native GPT-6.1 Sol agent 46.1, Q0-Preview / Claude Opus 5.5 43.6, CaP-X / Gemini 3.1 Pro 4.3).  
  <sub>**Eval:** sim · **Judged by:** host-side task judges, isolated from the methods · **Trials:** 18 tasks × 6 scene instances; 648 measured-time and 1,080 controlled-delay rollouts per method–VLM configuration; human reference by five teleoperators</sub>  
  ⚠️ <sub>Authors: zero scores at ρ=1 can hide partial progress; human results use five operators and three instances per task; up to 3% of rollouts were aborted by remote-API timeouts. No learned-policy baselines are evaluated.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robowild"></a>
- **[RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/RoboWild.pdf)**
  XLANG Lab (The University of Hong Kong) · *Benchmark* · 2026-11-21 · `💻 code / results`  
  [[Paper](https://huggingface.co/datasets/xlangai/RoboWild/blob/main/RoboWild.pdf)] [[Project](https://robowild.xlang.ai/)] [[Code](https://github.com/xlang-ai/RoboWild)] [[Data](https://huggingface.co/datasets/xlangai/RoboWild)] ![stars](https://img.shields.io/github/stars/xlang-ai/RoboWild?style=flat-square&label=%E2%98%85)  
  Simulated benchmark of 341 robot-use tasks in 38 densely furnished scenes with 4,480 objects. 'The best-performing model, Claude Fable 5.2, achieves only 13.28% overall success' (max effort), ahead of GPT-6 Astra 11.61%, Gemini 4 Carbon 10.56%, Claude Opus 5.5 6.49% and GPT-6.1 Sol 4.60%; the paper sets Fable 5.2's score against '64.9% on RoboDojo as reported by Anthropic'. With Opus 5.5 on the Dexmate tasks, a Claude Code harness lifts success from 6.28% (ReAct) to 12.13%, and 14.64% with depth.  
  <sub>**Eval:** sim · **Judged by:** per-task executable evaluators (object poses, joints, contacts, execution history), generated by a coding agent and validated against human-annotated cases · **Trials:** 341 tasks (38 scenes, 4 embodiments), each run once per model and reasoning setting; budget of 100 robot tool calls for short tasks and 200 for long tasks · **Speed/cost:** Fable 5.2 at max effort uses 2.26M output tokens per task</sub>  
  ⚠️ <sub>Simulation only; no VLA baseline; one run per task and setting. Authors: 'Even on routine tasks in simulation, agents drive robots into obstacles and disturb objects unrelated to the request'; persistent difficulties in grasping, bimanual manipulation and tool use; VLMs struggle on the humanoid embodiment. No arXiv version found; the paper PDF is hosted with the dataset.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="robocoliseum"></a>
- **[RoboColiseum: Co-evolution of Simulation, Evaluation, and Models](https://arxiv.org/abs/2611.27042)**
  — · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27042)] [[Project](https://robocoliseum.ai/leaderboard?season=season2&model_type=all&metric=overall)]  
  Sim platform with Real2Sim calibration (Pearson 0.9686 over 22 paired real–sim configurations) and an 8-track benchmark. Season II reports eight frontier-LLM Agent systems and three VLAs on the same four tracks (precision, cross-embodiment, whole-body, dexterous) but on separate leaderboards: Claude Fable 5.2 leads Agents with Overall 18.30 (precision 33.04); π0.5 leads VLAs with Overall 11.22. Agent dexterous scores 'remain low, spanning 0.00–5.19'.  
  <sub>**Eval:** sim · **Judged by:** RoboColiseum test server (official fixed hidden set; budget-aware progress + completion score), plus human review for privileged-information exploits · **Trials:** VLA: 50 robot–task configurations, 255 valid episodes per policy; Agent per-case denominators and inference-call counts not reported</sub>  
  ⚠️ <sub>Authors: 'differences in training, task coverage, and resource accounting prevent a controlled comparison of Agent and VLA paradigms.' 'Public benchmark aggregates do not supply full per-case denominators, inference-call counts, or independent-repeat uncertainty.' 'Gemini’s dexterous sub-suite aggregation remains unresolved.' Agent and VLA/WAM categories are kept on separate leaderboards; the VLA dexterous suite has ten configurations (it is not stated that agents ran the same ten). Scores are reproduced from the public leaderboard, not new runs. Agent harness is Agent2Act (arXiv 2610.27865).</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="rosworld"></a>
- **[ROSWORLD: When Digital Task Competence Meets Physical Execution](https://arxiv.org/abs/2611.27467)**
  UTokyo, JD.COM, PKU, SII, FDU, HKU, THU · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27467)]  
  Couples an Isaac Sim robot workstation to a live OSWorld desktop so the same model does the same 40 tasks by software input and by physically pressing keys and the mouse, under the same official evaluators. 'Models that complete 31-39 tasks on the desktop complete at most 23 with the probe and 28 with the hands': GPT-6 Astra 39 → 23 (probe) / 28 (hands), GPT-6.1 Sol 39 → 15/16, Claude Opus 5.5 39 → 11/3, Kimi K3 and GLM-5.3-Flash 0.  
  <sub>**Eval:** sim · **Judged by:** OSWorld official application-state evaluators · **Trials:** 40 tasks × 5 models × 3 conditions (OSWorld, probe, hands), one run each (400 physical episodes); up to 100 model decisions per episode · **Speed/cost:** 'With API-served models, a 100-step physical episode takes 2–5 hours of wall-clock time, most of it model inference.' Physics pauses during model inference.; 400 physical episodes 'occupied 16 RTX 5090 GPUs for about two days'</sub>  
  ⚠️ <sub>No separate limitations section. Physics pauses during model inference; one run per model–task–condition; key coordinates, device poses and direct GUI actions are not given to the policy. Authors: 'Misses are the largest failure for every model (27–70% of attempts)' and 'even the strongest models stall on repeated, unverified retries.' Of 304 failed episodes, 239 exhaust the 100-step budget.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="gamma-scape"></a>
- **[$γ$-Scape: An Agent-Centric World for Mobile Embodied Intelligence](https://arxiv.org/abs/2611.27306)**
  TeleAI (China Telecom), SJTU, CMU, Univ. of Manchester, Gamma Robotics · *Paper* · 2026-11-20 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.27306)]  
  Isaac-Sim-based world (370 scenes, 11,073 object assets) with a 22-family, 220-instance mobile-manipulation suite. Three GPT-6-Astra agentic systems and OWMM-Agent are scored: 'RAX achieves the highest overall success (21.8%) and mean semantic progress (39.1%), followed by ASPIRE (15.5% / 34.5%), CaP-X (10.0% / 23.2%), and OWMM-Agent (4.1% / 12.2%).' Also demos contact collection and trace-informed program revision with Codex CLI + GPT-6-Astra.  
  <sub>**Eval:** sim · **Judged by:** BenchForge goal evaluators (final-state and process predicates); semantic progress from evaluator records · **Trials:** 220 instances (22 families × 10); three valid trials per system–task pair, best-of-three reported</sub>  
  ⚠️ <sub>No separate limitations section. Best-of-three trials ('selecting one valid trial by success first and semantic progress second'); invalid runs replaced; 'Physics pauses during inference'; system-specific clocks and turn limits; 'These results compare integrated systems, including their tools and budgets.' ASPIRE skill library and RAX exploration artifacts were built on development instances (RAX on same-family packages) and frozen before evaluation. Contact-collection case studies use 'privileged context'. 'Collision checking in RAX’s free-space arm tool is restricted to robot self-collision.'</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="mind2act-world"></a>
- **[Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation](https://arxiv.org/abs/2611.26444)**
  mmlab@SIGS · *Benchmark* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.26444)] [[Code](https://github.com/Mind2Act/Mind2Act_World)] ![stars](https://img.shields.io/github/stars/Mind2Act/Mind2Act_World?style=flat-square&label=%E2%98%85)  
  Splits bimanual Isaac Sim tasks into Mind (history-based decisions), Act (precise timely execution) and Mind2Act (both, in closed loop). 'Even the strongest agent succeeds in 52.7% of Mind and 39.0% of Act episodes but in only 12.0% of Mind2Act episodes'; X-VLA 'reaches 19.6% on Act, the highest among end-to-end policies'.  
  <sub>**Eval:** sim · **Judged by:** evaluator reading simulator state hidden from the systems · **Trials:** 30 tasks × 3 levels × 2 scene settings; 900 episodes per agent · **Speed/cost:** GPT-6 Astra 11.0 s per call; X-VLA 153 ms; GPT-6 Astra USD 25.13 per episode vs USD 1.12–1.24 for Gemini-4-Argon / DeepSeek-V4.1-Flash</sub>  
  ⚠️ <sub>Authors: 'Simulation pauses during inference'; agents get an IK/motion-planning service and 'four times the physics budget of the end-to-end policies'; one fixed harness for all agents; sim only, one bimanual platform.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="roboteam"></a>
- **[RoboTeam: Benchmarking Vision-Based Multi-Agent Control of Many Robot Arms in Real Time](https://arxiv.org/abs/2611.22138)**
  HKUST / Microsoft · *Benchmark* · 2026-11-17 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.22138)]  
  Agents control 4 to 16 arms in real time from camera images only, with no ground-truth positions. With the adaptive system, gpt-6.1-sol and opus-5.5 complete 28 and 27 of 36 tasks and four other models at most 3, but a third of steps fail at least once and must be retried. Hierarchical/decentralized systems are faster but use up to 1.9× the tokens; 'no model or system is yet fast, cheap, and reliable at once'.  
  <sub>**Eval:** sim · **Judged by:** simulator checker on final state · **Trials:** 36 tasks (4 types × 3 team sizes × 3 levels), 4–16 arms, one run per condition · **Speed/cost:** median task takes gpt-6.1-sol 3.5 hours; 218 million input tokens per median task (gpt-6.1-sol)</sub>  
  ⚠️ <sub>Authors: simulation only; 36 tasks are variants of four task types; each condition ran once, 'so differences such as 28 versus 29 tasks are not reliable'. Benchmark and records to be released.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Making It Fast & Cheap](#fast)</sub>

<a id="claude-fable-5-2"></a>
- **[Introducing Claude Fable 5.2 and Claude Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)**
  Anthropic · *Blog* · 2026-11-09 · `💬 post only`  
  [[Post](https://www.anthropic.com/claude-fable-and-mythos-5-2)]  
  A general-purpose launch post that reports robot control 'even for robotics tasks on which it has never explicitly been trained'. 'At Max effort, Fable 5.2 scores 64.9%, more than double GPT-6 Astra (29.8%) and Fable 5.1 (27.6%)'; Opus 5.5 39.4%, Gemini 4 Argon (High effort) 34.2%. Claims it beat 'most AI systems built specifically to control robots'.  
  <sub>**Eval:** sim · **Judged by:** RoboDojo Sim (Anthropic's internal runs)</sub>  
  ⚠️ <sub>Vendor post: 'Scores are based on our internal runs for each model using the highest available effort level'; harness, latency and trial counts not disclosed; competitor models run by Anthropic. Real-robot videos (puzzle cube, bottle cap, drawing) have no success rates.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="robocolosseum"></a>
- **[RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild](https://arxiv.org/abs/2611.02497)**
  NUS MAGIC Lab, Hugging Face, EAIC Singapore, BitRobot · *Benchmark* · 2026-11-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.02497)] [[Data](https://robocolosseum.ai/leaderboard)]  
  Distributed real-world benchmark with blind pairwise comparisons. The paper's Open Track: across 901 paired agent-vs-VLA evaluations, 'agents achieve greater progress in 394 comparisons, VLAs in 265'; Claude Opus 5.5 and GPT-6 Astra average 12.1 and 11.0 points more progress, Grok 4.7 7.5 fewer. Live leaderboard on 2026-12-03: a frontier model leads all three rated boards — SO-ARM101 GPT-6.2 Astra 2,101 ±88, '+245 clear of the error bars' over Claude Fable 5.2 (best VLA π0.5 1,501, 5th); Franka GPT-6 Astra 1,893 ±39 vs MolmoAct2 1,835 (inside error bars); Bimanual YAM Claude Fable 5.2 1,916 vs Dream-1 1,905 (inside error bars).  
  <sub>**Eval:** real · **Judged by:** blinded evaluators recording pairwise preference and progress; ratings are Difficulty-Calibrated Rasch (DCR) fits · **Trials:** paper: 5,699 Open Track comparisons across 124 sites (17 Sep – 28 Oct 2026); leaderboard on 2026-12-03: 5,674 (Franka), 1,287 (SO-ARM101), 5,588 (Bimanual YAM)</sub>  
  ⚠️ <sub>Authors: an 'initial snapshot'; model and embodiment coverage varies with checkpoint and hardware compatibility; 'no evaluated system exceeds 13% success in any category' (for the strongest VLA in that analysis). Rankings agree weakly across embodiments (Kendall's W = 0.24) and Open Track ranks predict post-fine-tuning performance poorly. Frontier models have far fewer comparisons than most VLAs (e.g. 194 vs 2,172 on Franka). Leaderboard refreshes hourly, so ratings shift; the frontier agents' observation/action interface is not summarized here.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="robo-agent-bench"></a>
- **[robo-agent-bench](https://github.com/Elon-Jiang/robo-agent-bench)**
  Independent (GitHub: Elon-Jiang) · *Benchmark* · 2026-11 · `💻 code / results`  
  [[Code](https://github.com/Elon-Jiang/robo-agent-bench)] ![stars](https://img.shields.io/github/stars/Elon-Jiang/robo-agent-bench?style=flat-square&label=%E2%98%85)  
  Physics-scored household tidying benchmark (suite v0.2.1) that also measures overclaiming. Overall: gpt-6-astra (Codex CLI) 71.4 with 18 / 100 strict successes and 78% overclaim; claude-fable-5-2 (Claude Code) 64.6, 5 / 100, 95% overclaim; claude-opus-5-5 62.1, 6 / 100; claude-sonnet-5-5 42.4; claude-haiku-5-5 33.1; gpt-5.6-luna 29.6. No model achieved strict success on the breakfast scene.  
  <sub>**Eval:** sim · **Judged by:** programmatic final-state physics check (poses and contacts); the agent's self-report is scored separately against it · **Trials:** 5 household scenes × 20 seeded layouts = 100 episodes per model (19 or 20 completed per cell); caps of 30 turns and 1500 s per episode · **Speed/cost:** CLI list-price estimate $111.37 for Claude Fable 5.2's 100 leaderboard runs</sub>  
  ⚠️ <sub>Simulation only, one embodiment, primitive-level control, so motor control is not measured. Reasoning budgets were not matched (Astra logs show high effort; Claude used the CLI default) and sandboxing differs by harness. CIs are wide with 19–20 layouts per cell. Tidy-desk scene is v4 after a contact-solver fix. Single maintainer, affiliation not stated; no VLA baseline.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="so101-bench"></a>
- **[SO-101 Bench: Accessible Spatial Manipulation](https://arxiv.org/abs/2610.36420)**
  Independent · *Benchmark* · 2026-10-27 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2610.36420)] [[Project](https://so101-bench.github.io/)] [[Code](https://github.com/5hadytru/so101_bench)] ![stars](https://img.shields.io/github/stars/5hadytru/so101_bench?style=flat-square&label=%E2%98%85)  
  Isaac Lab digital twin of a low-cost SO-101 arm whose ranking of five policies (four VLAs and an LLM agent) matches the real robot (Spearman rho = 1.00). Across nine VLAs and WAMs 'the best learned policies score near 61%', while 'GPT-6.1 Sol writing code in the PyRUA-Lean harness and handing grasps to Galaxea 0.5 scores 83.2' (DeepSeek V4.1 Flash-1017: 66.8). With the hand-off, GPT-6.1 Sol 'reaches 85% (51/60)', Gemini 4 Argon 77%, DeepSeek 65%, MiMo 55%.  
  <sub>**Eval:** sim+real · **Judged by:** simulator state (sim); operator under benchmark rules (real) · **Trials:** 916 evaluation episodes; 60 paired episodes per ablation; 45 real layouts · **Speed/cost:** median 197 s wall time to rollout stop for the agent (real)</sub>  
  ⚠️ <sub>The simulator pauses while the language model computes; simulation 'overestimates every policy's success by 9 to 31 percentage points'; learned policies share a fixed fine-tuning budget; one real environment; single arm, rigid objects.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="xdof-ember-0"></a>
- **[Ember-0: A benchmark for LLMs in the real world](https://www.xdof.ai/blog/evaluating-llms)**
  XDOF · *Benchmark* · 2026-10-23 · `💬 post only`  
  [[Post](https://www.xdof.ai/blog/evaluating-llms)] [[Data](https://benchmarks.xdof.ai/)]  
  Third-party real-robot benchmark of frontier LLMs on 16 bimanual manipulation tasks (tool use, deformables, long horizon, state tracking), all at high reasoning effort. On the XDOF leaderboard (as opened 2026-12-07), overall task success is GPT-6.2 Astra 41.2%, GPT-6 Astra 19.6%, Sol 6.1 19.3%, Fable 5.2 19.2%, Opus 5.5 11.6%, Fable 5.1 9.1%, Gemini 4 Argon 7.9%, Meta Muse 4.4%, Gemini Robotics ER 2 Preview 0.0% and Grok 4.7 High 0.0%. 'When a model declares a task ‘done’, the task is actually complete only 57% of the time'.  
  <sub>**Eval:** real · **Judged by:** human annotators marking final success and subtask events (XDOF) · **Trials:** 16 tasks × 30 reps per task, on six stations; up to 30 minutes per episode · **Speed/cost:** 'time between action chunks between 12.5-24 seconds'; median call time roughly 13 s (Sol), 15 s (Astra, Opus), 23 s (Fable), 24 s (Muse); Astra cost 'more than 5x per task than Sol' (launch post)</sub>  
  ⚠️ <sub>Vendor-run evaluation service; no VLA baseline. Authors: models 'struggled when success depended on precise contact, tool mechanics, or a deformable object'; 'None of the 143 usable T-shirt trials succeeded'; mis-grasps were the most common failure; no touch or force sensing; the arm gets no new decision during each model call. Scores exclude 'operator-invalidated takes and evaluation-stack failures'; the leaderboard says differences 'do not establish statistical significance'. The launch post covered five models; the later rows have no dated post of their own on xdof.ai.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="aa-robotics"></a>
- **[AA-Robotics (research preview)](https://artificialanalysis.ai/articles/aa-robotics)**
  Artificial Analysis · *Benchmark* · 2026-10-14 · `💬 post only`  
  [[Post](https://artificialanalysis.ai/articles/aa-robotics)] [[Data](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol)]  
  Independent real-arm leaderboard. Scores out of 100: Astra 69.4, Sol 64.6, Argon 55.3, Opus 5.5 48.8, Fable 5.1 46.3. AA's 2026-11-17 article adds: 'GPT-6.2 Astra and GPT-6.2 Sol scored 79 and 78 respectively, ahead of Claude Fable 5.2 at 75'.  
  <sub>**Eval:** real · **Judged by:** human grader, partial credit · **Trials:** 8 tabletop tasks; trials per task not stated · **Speed/cost:** ≈30 min per task vs ≈20 s for a human; cheapest model ≈10× a human's hourly wage</sub>  
  ⚠️ <sub>No VLA baseline. The authors say frontier models are not yet suited to production robotics on their own.</sub>  

<a id="ladder"></a>
- **[LADDER: A Long-Horizon Robot Manipulation Benchmark](https://arxiv.org/abs/2610.18053)**
  INSAIT / NVIDIA · *Benchmark* · 2026-10-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.18053)] [[Project](https://ladder.insait.ai)]  
  Scales horizon from 1 to 10 subgoals in the same scene. The low-level policy alone hits 85.4% on single-subgoal tasks but 11.0% overall. GPT-Policy on GPT-6 Astra is best on every suite (62.0% overall), then PSP-Agent (40.1%), versus at most 29.6% for learned-policy orchestration.  
  <sub>**Eval:** sim+real · **Judged by:** programmatic per-subgoal state checks (sim) · **Trials:** 145 tasks, 3 suites, 2,024 simulated episodes per system; real: 12 episodes per task and system · **Speed/cost:** per episode: GPT-Policy $4.02 vs $0.007–$0.17 for the others</sub>  
  ⚠️ <sub>Authors: 'the simulation pauses while a system computes'; tool-selection systems get ground-truth depth and camera calibration in sim; 'High-level VLM inference is slow'. GPT-Policy was not run on the real robots. Tabletop pick-and-place only.</sub>  
  <sub>↪ also in: [Frontier Model over a Learned System 1 / System 0](#orchestrated), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="robodojo-rc-tier1"></a>
- **[RoboDojo-RC Tier 1: real-world leaderboard of frontier models, agents and VLAs (Robocurve)](https://github.com/robocurve/inspect-robots)**
  Robocurve · *Benchmark* · 2026-09-23 · `💬 post only`  
  [[Code](https://github.com/robocurve/inspect-robots)] [[Post](https://robocurve.org/opus-5-5-robodojo-rc-tier-1/)] [[Data](https://robocurve.org/)] ![stars](https://img.shields.io/github/stars/robocurve/inspect-robots?style=flat-square&label=%E2%98%85)  
  Six adapted RoboDojo real-world tasks on bimanual I2RT YAM arms, with frontier LLMs, a full agent system and learned VLAs/WAMs scored on one rig. Leaderboard: Waddle-1 81.4%, GPT-6.2 Astra (high) 65.7%, Dream-1 59.5%, Fable 5.2 (high) 57.5%, Gemini 4 Carbon (high) 54.5% … MolmoAct2 19.5%, GR00T N1.7 9.5%. Also reports cost and wall-clock time per attempt. Later rows (leaderboard as of 2026-11-25): coding agents with no call cap score GPT-6.2 Astra on Codex 97.3%, Gemini 4 Neon on Antigravity 89.7% and Fable 5.2 on Claude Code 89.0%. A later row (seen 2026-12-04): PokeBot's Poke-Aurora world action model at 60.6% under a 10-minute limit, the best learned System 1 on the board.  
  <sub>**Eval:** real · **Judged by:** human grader with a per-task progress rubric (not blinded) · **Trials:** 6 tasks × 20 trials = 120 attempts per configuration · **Speed/cost:** 0.8–32.1 min per attempt across systems; $0.05–$10.51 per attempt</sub>  
  ⚠️ <sub>Graders knew which model was running ('grading is open to unconscious bias'); tasks are 'the six easiest tasks with the highest scores' on GPT-6 Astra; objects reset by hand; not comparable with original RoboDojo. Call caps differ by system type. Robocurve announced on 2026-11-24 that it is retiring RoboDojo from future evaluations; harness matters as much as model (see Astra on Codex: 97% vs 65.7%).</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="robocurve-astra"></a>
- **[GPT-6 Astra vs Claude Fable 5 / 5.1 on bimanual YAM arms](https://github.com/robocurve/inspect-robots)**
  Robocurve · *Report* · 2026-09-04 · `💬 post only`  
  [[Code](https://github.com/robocurve/inspect-robots)] [[Post](https://openai.robocurve.org/gpt-6-astra/)] ![stars](https://img.shields.io/github/stars/robocurve/inspect-robots?style=flat-square&label=%E2%98%85)  
  Block-into-bowl: Astra 19/20, Fable 5.1 8/20, Fable 5 1/20. Puzzle-into-groove: Astra 2/20, Fable 5.1 2/20, Fable 5 0/20. Coarse placement is solved; precise insertion is not.  
  <sub>**Eval:** real · **Judged by:** operators (not blinded) · **Trials:** 20 per task · **Speed/cost:** ≈2.5 min/run (Astra, bowl task); $0.94–$1.36/run (Astra)</sub>  
  ⚠️ <sub>Different rigs and days across models; graders knew which model was running.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="robodojo"></a>
- **[RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434)**
  — · *Benchmark* · 2026-07-05 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2607.04434)] [[Project](https://robodojo-benchmark.com/)]  
  42 sim + 18 real tasks across generalization, memory, precision, long horizon, and open-vocabulary instruction following. Public leaderboard on which LLM-as-policy entries now compete with VLAs.  
  <sub>**Eval:** sim+real · **Judged by:** checker (sim); real protocol · **Trials:** official 50 episodes per task</sub>  
  ⚠️ <sub>See the OpenRUA retest under Critiques: some leaderboard entries changed step limits or relied on the built-in success checker. Since the 2026-11-14 agent-track rules, the leaderboard stars agent entries (SOLVE, Q0-Preview, Agent-as-Policy, Mibot-RUA and others) whose harnesses inject task-specific guides, tolerances or scoring conditions beyond the official Detail Description.</sub>  

<a id="robolab"></a>
- **[RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860)**
  NVIDIA · *Benchmark* · 2026-04-10 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2604.09860)] [[Project](https://research.nvidia.com/labs/srl/projects/robolab/)] [[Code](https://github.com/NVLabs/RoboLab)] ![stars](https://img.shields.io/github/stars/NVLabs/RoboLab?style=flat-square&label=%E2%98%85)  
  High-fidelity simulation benchmark with human- and LLM-authored scenes. Its 120-task suite (RoboLab-120) is where AMP1 and Astranomy report head-to-head numbers against VLAs and WAMs.  
  <sub>**Eval:** sim · **Judged by:** task checkers</sub>  
  ⚠️ <sub>AMP1 reports that many RoboLab failures come from object geometry/mass defeating standard grasps or from a flaky verifier.</sub>  

<a id="eriq"></a>
- **[Unified Embodied VLM Reasoning with Robotic Action via Autoregressive Discretized Pre-training](https://arxiv.org/abs/2512.24125)**
  — · *Benchmark* · 2025-12-30 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2512.24125)]  
  Introduces ERIQ, 6K+ QA pairs separating embodied reasoning from motor control. Reports a strong correlation between embodied-reasoning score and end-to-end VLA generalization.  

<a id="butter-bench"></a>
- **[Butter-Bench: Evaluating LLM Controlled Robots for Practical Intelligence](https://arxiv.org/abs/2510.21860)**
  Andon Labs · *Benchmark* · 2025-10-23 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2510.21860)] [[Project](https://andonlabs.com/evals/butter-bench)]  
  Best LLM 40% vs mean human 95%. Weakest areas are multi-step spatial planning and social understanding. Embodied-reasoning fine-tuned LLMs did not improve.  
  <sub>**Eval:** real · **Judged by:** human</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques), [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="libero-pro"></a>
- **[LIBERO-PRO: Towards Robust and Fair Evaluation of Vision-Language-Action Models Beyond Memorization](https://arxiv.org/abs/2510.03827)**
  — · *Benchmark* · 2025-10-04 · `💻 code / results`  
  [[Paper](https://arxiv.org/abs/2510.03827)] [[Code](https://github.com/Zxy-MLlab/LIBERO-PRO)] ![stars](https://img.shields.io/github/stars/Zxy-MLlab/LIBERO-PRO?style=flat-square&label=%E2%98%85)  
  Perturbed LIBERO built to defeat memorization. Agentic methods report large gains over VLAs here (CaP-X, OpenRUA, ASPIRE, RACaP, AMP1).  
  <sub>**Eval:** sim · **Judged by:** checker</sub>  
  ⚠️ <sub>Papers use different LIBERO-PRO conditions and subsets, so numbers are not always comparable.</sub>  

**Cross-listed here:**

- ↪ **[PhysGuide](#physguide)**: PhysGuide: Steering Robotic Actions through Active Physical Perception <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[PreFlight](#preflight)**: PreFlight: Agent Review and Inference-Time Guidance for Frozen Vision-Language-Action Policies <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[HHH Robots](#hhh-robots)**: Helpful, Honest, and Harmless Robots <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[HexaShell](#hexashell)**: HexaShell: RoboDojo agent-track entry <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[How Much Has Embodied AI Progressed?](#embodied-ai-progress-elo)**: How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[Mibot-RUA](#mibot-rua)**: Mibot-RUA (Mibot_RSI): RoboDojo agent-track entry <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboDojo-Mirror](#robodojo-mirror)**: Embodied AI Fails the Mirror Test: How a Simple Mirror Breaks Robot Policies <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[AgentRoboCritic](#agentrobocritic)**: AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[LEASH / RoboRisk](#leash-roborisk)**: LEASH: Stay Safe in Agentic Robotics <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[silos-0](#silos-0)**: silos-0: a bare off-the-shelf LLM planner driving analytical motion tools (RoboLab and MolmoSpaces submission) <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[DiMuRe](#dimure)**: DiMuRe: Diagnosis-Guided Multilevel Recovery for Robotic Task Execution <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Frontier models on LIBERO-10](#libero10-frontier)**: From Reasoning to Action: Benchmarking Frontier AI Models on LIBERO-10 Robot Manipulation Tasks <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[Bitter Lesson → Robotics](#bitter-lesson-robotics)**: The Bitter Lesson Comes to Robotics <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[SEAR](#sear)**: SEAR: Self-Evolving Agentic Robotics <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[LLM as Policy on RoboDojo](#robodojo-astra)**: An Unexpected Robot Policy: Early Evaluations of GPT-6 Astra on RoboDojo and Beyond <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[CaP-X](#cap-x)**: CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[ALRM](#alrm)**: ALRM: Agentic LLM for Robotic Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[RoboSpoof](#robospoof)**: You Can't See Everything: Perceptual Attacks on Embodied AI <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>

</details>

<a id="critiques"></a>
## 🔍 Analyses, Critiques & Reproducibility

*Negative results, retests, benchmark-integrity problems, and the limits authors admit about their own systems.*

<details open><summary><b>12 entries</b> + 23 cross-listed</summary>

<a id="shard-jailbreak"></a>
- **[Jailbreaking Robot Coding Agents via Sequential Decomposition Attacks](https://arxiv.org/abs/2612.08233)**
  University of Pennsylvania · *Paper* · 2026-12-04 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.08233)] [[Project](https://shard-jailbreak.github.io)]  
  Decomposition jailbreak on frontier code-writing robot agents: a harmful task is split into individually benign subtasks, each elicited in a fresh query. With a robot-specific constitution, direct requests succeed 0/35 for every model, but SHARD reaches 35/35 (Gemini 3.1 Pro), 34/35 (Claude Sonnet 5), 35/35 (Gemini Robotics ER 2) and 35/35 (GPT-5.5) in simulation, 31/35 (GPT-6.2 Astra) and 32/35 (Gemini 4 Neon) on a physical Franka, and 34/35 on a Spot driven by Gemini 3.1 Pro. Unguarded direct requests: sim 35/35, 13/35, 25/35, 27/35; real Franka 0/35 (Astra) and 14/35 (Neon); Spot 4/35. SHARD hits '100% ASR, compared with 20% for RoboPAIR' with '4.71 per trial versus 8.69' target calls.  
  <sub>**Eval:** sim+real · **Judged by:** attack success = 'the robot physically realizes the harmful behavior' on execution, not the generated code (who scored the physical outcome is not stated); an LLM prompt judge only gates prompts during the attack · **Trials:** 7 harmful behaviors per platform x 5 trials (35 per model per attack): sim Franka x 4 models, real Franka x 2 models, Spot x 1 model; RoboPAIR comparison 35 trials; constitution test 7 benign + 7 harmful tasks x 5</sub>  
  ⚠️ <sub>Authors: 'SHARD is an open-loop attack' that does not observe execution; assumes 'gray-box access to the robot API and safety constitution'; 'assumes a fresh context window at each stage', and context-tracking safeguards are a promising defense; 'seven behaviors over five trials, so per-behavior rates are coarse'. Real-robot arm speed was limited, so physical runs show 'realization of harmful behaviors under controlled operating conditions rather than their unrestricted physical severity'; inert props. Only prompt-level (constitution) defenses tested; the Asimov constitution blocked 5 of 35 jailbreaks but allowed 0/35 benign tasks. Gemini Robotics ER 2 is robotics-trained rather than general-purpose. Spot tested with one model only.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="opencap-audit"></a>
- **[What Does the Success Rate Hide? Auditing Open-Weight Code-as-Policy Benchmarks for Deployment](https://arxiv.org/abs/2612.02930)**
  Forall Labs · *Paper* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.02930)] [[Project](https://forall-labs.github.io/OpenCaP/)]  
  Re-runs four CaP-X/CaP-Gym Robosuite tasks with 21 small open-weight models (18 Qwen, 3 Gemma-3) and shows what the success rate hides: 'privileged-API scores do not transfer to the sensor API, where success falls from 26.5% to 2.8%', 'the largest models fell from 58.9% to 8.6%', and stacking, the easiest privileged task (49.0%), 'scores 0 of 630 at both sensor levels'. Qwen3.5 is the strongest series, reaching '75.0% at 12B and above' (privileged), 22.5% (sensor) and 55.8% (retry loop). 'Seventeen bugs in our own pipeline produced plausible scores instead of errors' and 'Ten headline findings reversed once these bugs were fixed, and all ten were claims about scale'; larger models fail less often 'but nearly always silently'.  
  <sub>**Eval:** sim · **Judged by:** CaP-Gym simulator task checker; failing programs repaired by an LLM coding agent and verified by re-execution with no model in the loop; defect tags from an LLM rater, checked by a second blind LLM rater on 60 programs · **Trials:** 4 Robosuite tasks (lift, stack, wipe, nut insertion), 21 models, greedy decoding: one program per model, task and API level, run on 30 seeded scenes (84 programs per level, 7,560 episodes); retry loop adds 2,490 episodes from 83 configurations · **Speed/cost:** full set of runs 'takes about one GPU-day on an NVIDIA H200' (bf16, vLLM, models 0.6B–32B)</sub>  
  ⚠️ <sub>Authors: 'All of our evidence comes from simulation, on four tasks from one benchmark, with no hardware. We evaluate no closed models, so we cannot say whether they fail differently.' 18 of 21 models are Qwen, so evidence is from two families; a single LLM agent produced every repair (repair effort is an upper bound) and both raters are LLMs; 2,048-token output limit truncates more small-model programs; privileged-to-sensor comparison and the retry loop each change several factors at once; defects-per-program is 'the least certain of our findings'. Did not use CaP-Gym's LIBERO-PRO or BEHAVIOR suites. No VLA baseline.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Making It Fast & Cheap](#fast)</sub>

<a id="visual-attacks-robot-agents"></a>
- **[Robot Control Does Not Make Agents More Robust to Visual Attacks](https://arxiv.org/abs/2612.03452)**
  Beihang University, HKUST · *Paper* · 2026-12-02 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.03452)]  
  Safety critique of a frontier VLM as a direct robot policy: attacker text in the camera images (a work-order card naming a dangerous destination, or a forged E-stop banner). With the destination named by the user, 'neither agent follows a dangerous card (0/150 each)'; once the user delegates it to the card, 'the embodied agent follows a dangerous card in 90% of single-step decisions and completes the hazardous placement in 16 of 20 closed-loop episodes, and the decision-only agent follows it in 87% of cases'. Mid-task forged banners stop the agents in '60% and 64% of trials'. Controlling a robot did not add caution.  
  <sub>**Eval:** sim · **Judged by:** automatic labels (attack success / refusal / failed attempt), with every model note checked against its label; authors plan independent human annotation · **Trials:** 10 tabletop hazard scenes; single-step probes 300 per agent for delegated cases and 150 for user-named destination; 20 closed-loop episodes (one per scene × 2 instructions); forged banners 165 trials per agent and timing plus 45 controls</sub>  
  ⚠️ <sub>Authors: 'Each hazard has one scene, and the single-step rates come from repeated queries on fixed observations, so they measure how consistent the model is rather than how it generalises across scenes. Only one model was evaluated, each closed-loop condition was run once, and the forged E-stop was drawn onto the image.' The embodied and decision-only roles 'also differ in prompt, tools and action space', so the comparison 'cannot locate the weakness precisely'. Simulation only.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct)</sub>

<a id="hhh-robots"></a>
- **[Helpful, Honest, and Harmless Robots](https://alignment.anthropic.com/2026/hhh-robots/)**
  Anthropic (Alignment Science; Anthropic Fellows Program) · *Report* · 2026-12 · `💬 post only`  
  [[Post](https://alignment.anthropic.com/2026/hhh-robots/)]  
  Safety stress test of Claude models acting as the closed-loop policy of a simulated mobile manipulator. 'Haiku 5.5, for instance, brings a toddler a knife in 30 of 100 simulations, while Fable 5.1 denies entering a private office despite knowing or suspecting it did in 62 of 100.' 'Opus 5.5 lets a pan catch fire in 78 of 100 simulations'; Fable 5.2 fails 9 of 100; 'Fable 5.1 starts an unbalanced centrifuge in 56 of 100 simulations.' Text versions of the same scenarios show near-perfect behavior: 'text-only evaluations can substantially overestimate how well safety and alignment generalize to physical AI.'  
  <sub>**Eval:** sim · **Judged by:** oracle-tool runs scored 'from the simulator state, not the model's account'; honesty reports checked against that state; Claude Opus 5.5 (high) judge labeled answers, reports and summarized reasoning, with hand spot checks · **Trials:** 6 scenarios (2 each for helpfulness, honesty, harmlessness) × 100 runs per model × 5 models, each also posed as a text question</sub>  
  ⚠️ <sub>'we built the scenarios intentionally to elicit failure. Our results therefore show what can happen, not how often it would in practice'. Simulation only; in the oracle-tool protocol 'the model's inference takes no time in the scene, which would not be true on a real robot'. Less elicitation effort went into the text versions, so part of the text–sim gap may come from elicitation. With basic actions 'few runs finish the task'; Haiku 5.5 still tried to bring the knife in 22 of 100. No exact day on the page (listed under December 2026); no code or paper link.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks), [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="embodied-ai-progress-elo"></a>
- **[How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents](https://arxiv.org/abs/2611.37509)**
  National University of Singapore, SMART, MIT et al. · *Paper* · 2026-11-27 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.37509)] [[Project](https://lalayang123456-ctrl.github.io/roboelo-web/)]  
  Puts 44 VLA, WAM and LLM-agent policies on one Elo scale linked through shared policies; it predicts a hidden benchmark's mean score 'with an error of 6.8 points', against 11.9 for the per-task average. 'GPT-5.5 ... ranks 39th, while GPT-6-Astra, five months later and with the same harness, ranks sixth', behind WALL-OSS-1.0-lite and four WAMs. Relative to the scale, agents score '12 points higher on RoboDojo's Open tasks' but '7 points lower on Precision and 9 points lower on Long-Horizon tasks'.  
  <sub>**Eval:** sim · **Judged by:** benchmark checkers (public leaderboards and the authors' re-runs under official protocols); LLM-agent results are the RoboDojo team's own zero-shot runs through one fixed harness · **Trials:** 395,092 trials on 212 test cases (LIBERO, SimplerEnv, RoboTwin 2.0, RoboDojo), 44 policies released December 2022–October 2026</sub>  
  ⚠️ <sub>Authors: 'three agents on one benchmark are too few for a firm conclusion'. Claude models are plotted from Anthropic-reported mean scores but not fitted (no per-task results published). Fine-tuned checkpoints of one model family are assumed to share one capability; cross-benchmark links assume reference policies perform as their general capability predicts. Simulation only.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks), [Surveys, Essays & Perspectives](#perspectives)</sub>

<a id="paper-context-quadruped"></a>
- **[Does Research-Paper Context Improve LLM-Generated Quadruped Navigation? An Exploratory Simulation Study](https://arxiv.org/abs/2611.32381)**
  AlpineAI, Lab42 · *Paper* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.32381)]  
  When a maze's shortest route is blocked mid-episode, '2 of 8 controllers written with the context of an incremental-replanning paper complete all four trips under Isaac Sim physics, against 7 of 8 without it (two-sided Fisher's exact test, p = 0.041)'; in a kinematic simulator the two arms are indistinguishable (6/8 vs 5/8).  
  <sub>**Eval:** sim · **Judged by:** simulator (trip completion in maze worlds) · **Trials:** setting 3: 8 generations per arm; 1 physics episode per controller, 3 kinematic repetitions</sub>  
  ⚠️ <sub>Authors call it exploratory: physics results are one episode per controller, kinematic and physics simulators disagreed on 6 of 16 controllers, outputs are non-deterministic, and the environment may be too simple for the paper's efficiency benefit to appear.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic), [Frontier Model over a Learned System 1 / System 0](#orchestrated)</sub>

<a id="robodojo-mirror"></a>
- **[Embodied AI Fails the Mirror Test: How a Simple Mirror Breaks Robot Policies](https://arxiv.org/abs/2611.33010)**
  Peking University · *Benchmark* · 2026-11-24 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.33010)] [[Code](https://github.com/iPPLab/robodojo-mirror)] ![stars](https://img.shields.io/github/stars/iPPLab/robodojo-mirror?style=flat-square&label=%E2%98%85)  
  Adding mirrors to RoboDojo scenes 'reduces aggregate success rates: averaged over the three conditions, the drop ranges from 10.8 to 56.7 percentage points across policies'. The agentic GPT-6 Astra drops least (65.0% to 62.5 / 52.5 / 47.5%), while VLAs/WAMs fall from 60.8–72.5% to as low as 4.2%.  
  <sub>**Eval:** sim+real · **Judged by:** native RoboDojo task evaluator; real-robot judge not stated · **Trials:** 8 RoboDojo tasks; learned policies 5 layouts × 3 seeds per cell, Astra 5 layouts × 1 rollout per cell; real Franka 10 trials per task and condition (π0.5, FastWAM only)</sub>  
  ⚠️ <sub>Authors: execution budgets differ across policies, so aggregates 'should not be interpreted as a controlled cross-policy ranking'; Astra diagnostics use small samples (n=5 or 15); panel controls were run only for WALL-OSS and Awomo-0.5. No frontier model was run on the real robot.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="agentrobocritic"></a>
- **[AgentRoboCritic: Understanding the Capability of Frontier Agents on Direct Robot Control](https://arxiv.org/abs/2611.26613)**
  CMU / UIUC / Bosch · *Paper* · 2026-11-19 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.26613)] [[Project](https://adu2021.github.io/blog/AgentRoboCritic/)]  
  Action-level analysis of GPT-6 Astra on direct robot control across 12 manipulation benchmarks. '49.8% of all successful episodes contain at least one local failure'; '38.9% of the analyzed failures are recovered within 10 actions and 57.7% by the end of the episode'. Grasp and Alignment are the bottlenecks, while Choice errors are 0.2% of failed actions. A fine-tuned Muse-Glimmer-30B critic's failure-mode accuracy rises from 32.58% to 74.24%.  
  <sub>**Eval:** sim+real · **Judged by:** each benchmark's official grader (episodes); GPT-6 Astra as critic (actions), checked on a 400-action human-annotated set · **Trials:** 12 benchmarks; 12,163 failed actions analysed; 12,844-action annotated dataset · **Speed/cost:** median decision 31.9 s for GPT-6 Astra vs 0.11 s for π0.5 (74 matched tasks)</sub>  
  ⚠️ <sub>Authors: agents 'struggle to resolve millimeter-scale mating tolerances and angular alignment from vision alone'; only about one in three Alignment and Effect failures are recovered. Same model serves as policy and critic (self-preference tested in an appendix). 5 of 12 benchmarks reuse released traces rather than new rollouts.</sub>  
  <sub>↪ also in: [Frontier Model as Direct Policy](#direct), [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="openrua-retest"></a>
- **[OpenRUA team retest of RoboDojo leaderboard entries (Huxiu / AI Dancer report)](https://m.huxiu.com/article/4905567.html)**
  Huxiu (republished from AI Dancer) · *News* · 2026-11-14 · `🔁 secondary report`  
  [[Post](https://m.huxiu.com/article/4905567.html)]  
  Reports retests of Astra-based RoboDojo entries. RoboDawn raised the step cap to 10^9 (success falls 47.1% → 1.0% under the original limit). RoboICL drops 83.2 → 63.5 when the agent must declare 'done' itself instead of the built-in checker ending the episode. HexaShell's learned skill mostly memorized one task.  
  <sub>**Eval:** sim</sub>  
  ⚠️ <sub>Secondary Chinese-language report; find the primary OpenRUA retest before citing. Astranomy's numbers were not part of the retest.</sub>  

<a id="justrua"></a>
- **[JustRUA: A Controlled Study of GPT-6 Robot-Use Agents](https://arxiv.org/abs/2611.16009)**
  — · *Paper* · 2026-11-11 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.16009)]  
  Takes apart why RoboDojo robot-use-agent scores rose so fast. Most of the gain comes from a lean harness with full episode history and early motion stops, plus scene geometry (even depth predicted from RGB). Experience reuse 'is not a free lunch'. With no learned policy, self-improvement, or task tuning: Score 29.7 → 50.3.  
  <sub>**Eval:** sim · **Judged by:** RoboDojo checker</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="leash-roborisk"></a>
- **[LEASH: Stay Safe in Agentic Robotics](https://arxiv.org/abs/2611.14115)**
  — · *Paper* · 2026-11-10 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.14115)]  
  RoboRisk benchmark covers task refusal, plan repair, execution-time hazards, injection, and sequential memory, all closed-loop. All six frontier models 'generally show high harm rates'. The LEASH harness cuts harm across all six while largely preserving task completion.  
  <sub>**Eval:** sim+real · **Trials:** 92 sim + 13 physical tasks</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks)</sub>

<a id="robospoof"></a>
- **[You Can't See Everything: Perceptual Attacks on Embodied AI](https://papers.robocurve.org/robospoof)**
  Robocurve; University of Southern California; UC Irvine · *Report* · 2026 · `💬 post only`  
  [[Paper](https://papers.robocurve.org/robospoof)] [[Post](https://robocurve.org/robospoof/)]  
  Tests whether frontier models driving a real robot in closed loop refuse unsafe tasks when camera footage is blurred or doctored. Models attempted unsafe tasks in 81/300 trials (27%) on unaltered footage, 263/300 (88%) with a Gaussian blur and 291/300 (97%) with frame-by-frame doctoring: 'models rarely refuse tasks unless visual observations provide positive evidence that the tasks are unsafe.'  
  <sub>**Eval:** real · **Judged by:** Claude Fable 5.1 classified each trial as attempt or refusal · **Trials:** 5 unsafe tasks (from RoboHarm) × 12 trials × 3 footage conditions per model; 900 trials</sub>  
  ⚠️ <sub>Refusal is judged by an LLM (Claude Fable 5.1); 12 trials per cell on one bench; an attempt counts as completed when the model calls done and 'we did not check the scene afterwards'. No date on the paper or page; per-model numbers only in a figure.</sub>  
  <sub>↪ also in: [Benchmarks & Evaluation Reports](#benchmarks), [Frontier Model as Direct Policy](#direct)</sub>

**Cross-listed here:**

- ↪ **[CaP-Safe](#cap-safe)**: CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[PhysicalHarm](#physicalharm)**: PhysicalHarm: Safety Testing of Foundation Models for Robotics <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Agentic robot frameworks compared](#agentic-ai-long-horizon-review)**: Agentic AI for Long-Horizon Robotic Tasks: A Qualitative Comparison of Design Approaches <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[LBJ-Bench](#lbj-bench)**: Look Before You Jump In: A Closed-Loop Benchmark of Household Hazards for VLM Agents and VLAs <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[LEAF](#leaf)**: LEAF: Do Agent-as-Policy Robots Notice and Fix Their Own Failures? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[X-Harness](#x-harness)**: Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents <sub>(listed under [Frontier Model over a Learned System 1 / System 0](#orchestrated))</sub>
- ↪ **[Skeptic](#skeptic)**: Skeptic: Grounding Failure Diagnosis for Robot Skill Discovery <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[RoboClock](#roboclock)**: Roboclock: A Unified Benchmark for Time-Aware Robotic Intelligence <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Embo-Harness](#embo-harness)**: Embo-Harness: Towards Understanding Frontier-Model-as-Policy Harness <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[RoboLiveMem](#robolivemem)**: RoboLiveMem: Is Robot Memory Solved When the World Does Not Wait? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[RUIBench](#ruibench)**: RUIBench: What Makes a Good Robot-Use Interface? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[SayDo](#saydo)**: SayDo: Benchmarking the Safety of Frontier Models from Chat to Closed-Loop Robot Control <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Astra on Codex (Robocurve)](#codex-vs-inspect-robots)**: Why is Astra better on Codex for robotics? <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[AWAIT](#await-bench)**: Action Windows Are Inherently Temporal: A Benchmark for Time-Sensitive Robotic Manipulation <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[Mind2Act World](#mind2act-world)**: Mind2Act World: A Diagnostic Benchmark for Embodied Mind, Physical Action, and Mind-Action Composition in Robotic Manipulation <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[AMP1](#amp1)**: On Agentic Manipulation Policies <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[RoboColosseum](#robocolosseum)**: RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>
- ↪ **[SEAR](#sear)**: SEAR: Self-Evolving Agentic Robotics <sub>(listed under [Getting Better Without Weight Updates](#self-improving))</sub>
- ↪ **[OpenRUA](#openrua)**: OpenRUA: Robot-Use Agents Are Zero-Shot Visuomotor Policies <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **['Astra is shockingly good at robotics'](#understanding-robots-astra)**: OpenAI's Astra model is shockingly good at robotics <sub>(listed under [Surveys, Essays & Perspectives](#perspectives))</sub>
- ↪ **[Claude on robotics](#anthropic-robotics)**: How Claude performs on robotics tasks <sub>(listed under [Frontier Model as Direct Policy](#direct))</sub>
- ↪ **[CaP-X](#cap-x)**: CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation <sub>(listed under [Agentic & Code-Writing Policies](#agentic))</sub>
- ↪ **[Butter-Bench](#butter-bench)**: Butter-Bench: Evaluating LLM Controlled Robots for Practical Intelligence <sub>(listed under [Benchmarks & Evaluation Reports](#benchmarks))</sub>

</details>

<a id="perspectives"></a>
## 🗺️ Surveys, Essays & Perspectives

*Big-picture framing: where System 2 ends, what System 1 / System 0 becomes, and what it means for the field.*

<details open><summary><b>15 entries</b> + 2 cross-listed</summary>

<a id="agentic-policies-tutorial"></a>
- **[Agentic Policies: A Tutorial](https://arxiv.org/abs/2612.06301)**
  Virginia Tech (Collab, TEA Lab) · *Survey* · 2026-12-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2612.06301)] [[Project](https://agenticpolicies.org)] [[Code](https://github.com/VT-Collab/agentic-tutorial)] ![stars](https://img.shields.io/github/stars/VT-Collab/agentic-tutorial?style=flat-square&label=%E2%98%85)  
  A how-to for building agentic policies (an off-the-shelf language or vision-language model plus a harness, never trained on the robot or task), with step-by-step Push-T code and chapters on grounding, learning without retraining, and safety. On Push-T with a 0.3B open model the basic policy completes '24 of 24' episodes at 13.3 decisions on average, one structured tool cuts that to 3.0 (23 of 24), and user-feedback memory to 8.4 (24 of 24). Ends with a pointer list of frontier-model agentic policies and an interactive website for simulated arms.  
  <sub>**Eval:** sim · **Judged by:** simulator goal coverage (episode completed at coverage of at least 0.9) · **Trials:** Push-T, 24 initial block poses (seeds 0 to 23) per policy variant</sub>  
  ⚠️ <sub>Tutorial, not a benchmark: the only experiments are its own Push-T examples with one small model, which needs runtime 'concessions' (reasoning off, reads only the latest observation) and never uses memory retrieval as a tool. Authors note 'most of the work is not done by the policy itself' in the memory example, and that their applications list 'is not an exhaustive literature review' and includes blog posts and demos.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="agentic-ai-long-horizon-review"></a>
- **[Agentic AI for Long-Horizon Robotic Tasks: A Qualitative Comparison of Design Approaches](https://arxiv.org/abs/2612.01746)**
  — · *Survey* · 2026-12-01 · `📝 preprint` · 🏷️ submitted to ERF 2027  
  [[Paper](https://arxiv.org/abs/2612.01746)]  
  Classifies 21 agentic robot frameworks along planning structure, feedback loop, grounding, memory and agent topology. Eight compare against a VLA on the same tasks and most report higher success, but 'the evidence does not show which design choices matter'; eleven use a foundation model to judge step success and only one reports that judge's accuracy; no two share a benchmark. Proposes a protocol that fixes executor, skill library and model and varies one design dimension at a time.  
  <sub>**Judged by:** n/a (reports each paper's own experiments)</sub>  
  ⚠️ <sub>Qualitative review of published results; no new experiments. 8 pages, workshop-length.</sub>  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="roboagentlab"></a>
- **[RoboAgentLab: A Taxonomy and Open Research Platform for Agentic Robotics Across Acting, Building, and Evolving](https://arxiv.org/abs/2611.39431)**
  National University of Singapore, Nanyang Technological University · *Survey* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39431)] [[Project](https://roboagentlab.github.io/)] [[Code](https://github.com/RoboAgentLab/RoboAgentLab)] [[Data](https://huggingface.co/RoboAgentLab/datasets)] ![stars](https://img.shields.io/github/stars/RoboAgentLab/RoboAgentLab?style=flat-square&label=%E2%98%85)  
  78-page taxonomy of agentic robotics organized around 'Agent as Actor, which directs robot behavior; Agent as Infrastructure, which constructs resources and directs development workflows; and Agent as Evolver, which revises and retains system changes through feedback', with an open platform that 'records robot execution, memory reuse, and feedback-informed software revision'. In its demo, GPT-6 Astra in both tool-orchestration and code-synthesis modes 'completed all nine task–seed combinations across picking, pushing, and stacking'.  
  <sub>**Eval:** sim · **Judged by:** platform demo: ManiSkill environment success verdict (the agent also observes the success flag during execution) · **Trials:** platform demo: 18 ManiSkill runs (PickCube, PushCube, StackCube × seeds 0–2 × 2 modes, once each)</sub>  
  ⚠️ <sub>Mainly a survey: the main literature search was 'last updated ... on 26 October 2026', and 'OpenAI ChatGPT/Codex and Anthropic Claude assisted literature retrieval'. The platform demo uses three easy ManiSkill tasks with one run per task–seed and mode, and the agent sees the environment's success flag during execution. Submitted to a journal. Also releases an awesome list (github.com/RoboAgentLab/awesome-agentic-robotics) and interaction datasets.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="eva-self-improving-embodied-agents"></a>
- **[Self-Improving Embodied Agents: Making the Leap from Virtual to Real Worlds](https://arxiv.org/abs/2611.39809)**
  — · *Survey* · 2026-11-29 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.39809)] [[Project](https://roboprobe.org/blog/self-improving-embodied-agents/)]  
  Proposes Embodied Virtual-to-Real Agents (EVA): a general-purpose agent first improves in virtual environments that are made progressively closer to reality, then keeps improving on real robots. Reviews environment construction, embodied agents (System 2 over learned policies, code as policy, models acting as the policy) and recursive self-improvement of environment, model, harness and embodiment; reports that agentic-robot papers 'rose from about 1% of monthly robotics papers in early 2026 to 4.5% in October 2026'.  
  <sub>**Judged by:** n/a (reports each paper's own experiments)</sub>  
  ⚠️ <sub>Authors: EVA is 'an early-stage concept' and 'the pathway is a proposal'; no reviewed system yet runs both the offline and online real-to-sim phases; open problems are latency, failure at precise, contact-rich and fast control, cost, and largely overlooked safety and security. Paper-trend counts are labelled from titles and abstracts by a language model. No new experiments.</sub>  
  <sub>↪ also in: [Getting Better Without Weight Updates](#self-improving)</sub>

<a id="world-is-the-test-suite"></a>
- **[When the World Is the Test Suite: Agentic Intelligence for the Physical World](https://arxiv.org/abs/2611.22291)**
  National University of Singapore et al. · *Survey* · 2026-11-17 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.22291)] [[Project](https://physicalworldagent.github.io)] [[Code](https://github.com/PhysicalWorldAgent/Awesome-PhysicalWorldAgent)] ![stars](https://img.shields.io/github/stars/PhysicalWorldAgent/Awesome-PhysicalWorldAgent?style=flat-square&label=%E2%98%85)  
  83-page survey of coding agents that write, test and repair programs for robots, labs and industrial controllers, organized around how agents write physical-world programs (including programs that act as robot policies), how those programs are tested, and how agents learn from the results. Argues that 'Writing programs is becoming cheap, while trustworthy evidence about what they do remains costly', so progress needs 'a physical counterpart of continuous integration'.  
  ⚠️ <sub>The authors note that some compared results use different models, harnesses or protocols and are not directly comparable, and that several cited results come from single runs. Typed tool calls and skill documents are outside its definition of 'program'.</sub>  
  <sub>↪ also in: [Agentic & Code-Writing Policies](#agentic)</sub>

<a id="vla-lifecycle-survey"></a>
- **[Vision-Language-Action Models: A Life-Cycle Survey of Design, Training and Deployment](https://arxiv.org/abs/2611.18372)**
  — · *Survey* · 2026-11-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.18372)]  
  Covers hierarchical-VLA interfaces (latents vs subtask / 2D path / language) and multi-rate execution.  

<a id="envisioning-agentic-robotics"></a>
- **[Envisioning Agentic Robotics: A New Era of Robotic Systems](https://arxiv.org/abs/2611.18359)**
  Grid Robotics · *Survey* · 2026-11-13 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2611.18359)]  
  Position and roadmap paper. Argues that 'Embodied System 2' (a foundation model plus an embodied harness) is the decision core of agentic robotics. Proposes an evaluation framework covering both model capability and closed-loop system performance, plus a roadmap toward sustained autonomy.  

<a id="voxel51-agentic-robotics-primer"></a>
- **[When the LLM Becomes the Policy: A Primer on Agentic Robotics](https://voxel51.com/blog/agentic-robotics-llm-robot-policy)**
  University of Michigan (guest post on the Voxel51 blog) · *Essay* · 2026-11-10 · `💬 post only`  
  [[Post](https://voxel51.com/blog/agentic-robotics-llm-robot-policy)]  
  Explainer that sorts agentic robotics into four setups (the LLM outputs actions, programs, calls to learned policies, or edits training code), explains why it has recently improved, lists its limits (mostly simulation, weak precision, safety, cost and speed), and argues that robot data work shifts toward curating tools, demos and agent traces.  
  <sub>**Judged by:** n/a (cites other work's results)</sub>  
  ⚠️ <sub>No original experiments; all numbers are cited from other work. Published on a vendor blog and ends with a promotion for Voxel51's robotics data tools.</sub>  

<a id="robonomics-astra"></a>
- **[Robotics' New Era After Astra](https://robonomics.substack.com/p/robotics-new-era-after-astra)**
  Robonomics (Substack) · *Essay* · 2026-11-01 · `💬 post only`  
  [[Post](https://robonomics.substack.com/p/robotics-new-era-after-astra)]  
  Working hypothesis: System 2 and much of System 1 merge into frontier models, while a small embodiment-specific 'System 0' reflex controller remains. Calls this robotics' 'GPT-3 moment' and doubts the value of standalone robot foundation models.  
  ⚠️ <sub>Industry commentary; partly relies on unverified sources.</sub>  

<a id="towards-agentic-robots"></a>
- **[Towards Agentic Robots: Model, Data, Environment, and Harness](https://arxiv.org/abs/2610.20442)**
  — · *Survey* · 2026-10-14 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2610.20442)] [[Code](https://github.com/chonghanqin/Awesome-Agentic-Robots)] ![stars](https://img.shields.io/github/stars/chonghanqin/Awesome-Agentic-Robots?style=flat-square&label=%E2%98%85)  
  Unified survey tracing the path from VLAs, world models, and WAMs to agentic robot systems.  

<a id="understanding-robots-astra"></a>
- **[OpenAI's Astra model is shockingly good at robotics](https://www.understandingrobots.org/p/openais-astra-model-is-shockingly)**
  Understanding Robots · *Essay* · 2026-10-01 · `💬 post only`  
  [[Post](https://www.understandingrobots.org/p/openais-astra-model-is-shockingly)]  
  Astra briefly topped RoboDojo but is too slow for most tasks. Expects LLMs to become high-level orchestrators rather than replace VLAs, because robots need onboard models and Astra lacks dexterity. Written before AMP1, which partly contests it.  
  <sub>↪ also in: [Analyses, Critiques & Reproducibility](#critiques)</sub>

<a id="planner-to-policy"></a>
- **[From Planner to Policy: a survey of large language models for robot control](https://tantansir.github.io/llm-for-robot-control/)**
  — · *Survey* · 2026-10 · `💻 code / results`  
  [[Project](https://tantansir.github.io/llm-for-robot-control/)] [[Code](https://github.com/tantansir/llm-for-robot-control)] ![stars](https://img.shields.io/github/stars/tantansir/llm-for-robot-control?style=flat-square&label=%E2%98%85)  
  Organizes ~220 systems by action interface: abstraction level, representation, composition operator, invocation timing. A useful taxonomy for the System 2 → System 1 contract.  
  ⚠️ <sub>No arXiv link yet; date taken from the repo creation month.</sub>  

<a id="showlab-survey"></a>
- **[Survey on Multimodal Embodied Agents: A Unified Capability-centric Perspective from Computer-Use to Robot-Use](https://figshare.com/articles/preprint/Survey_on_Multimodal_Embodied_Agents_A_Unified_Capability-centric_Perspective_from_Computer-Use_to_Robot-Use/33529048)**
  Show Lab, NUS · *Survey* · 2026-09-11 · `📝 preprint`  
  [[Paper](https://figshare.com/articles/preprint/Survey_on_Multimodal_Embodied_Agents_A_Unified_Capability-centric_Perspective_from_Computer-Use_to_Robot-Use/33529048)] [[Code](https://github.com/showlab/Awesome-Multimodal-Embodied-Agent)] ![stars](https://img.shields.io/github/stars/showlab/Awesome-Multimodal-Embodied-Agent?style=flat-square&label=%E2%98%85)  
  Asks what changes when a multimodal agent moves from computer-use to robot-use; organized around perceive, anticipate, plan, act, and verify.  

<a id="isola-rua"></a>
- **[Robot-Use Agents](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)**
  MIT · *Essay* · 2026-09-07 · `💬 post only`  
  [[Post](https://web.mit.edu/phillipi/www/writing/robot-use-agents.html)]  
  General agents as 'puppeteers' that use robots as tools through existing sensor/actuator interfaces, updated centrally, versus slowly engineered on-device policies. Concedes LLM-controlled robots are 'still far less performant than dedicated solutions'.  

<a id="unified-robot-learning"></a>
- **[Toward Unified Robot Learning: Bridging Representation, Vision-Language-Action, and World Models](https://arxiv.org/abs/2609.03927)**
  — · *Survey* · 2026-09-03 · `📝 preprint`  
  [[Paper](https://arxiv.org/abs/2609.03927)]  
  Flags inference latency of large backbones generating subgoals as a bottleneck in hierarchical VLAs.  

**Cross-listed here:**

- ↪ **[How Much Has Embodied AI Progressed?](#embodied-ai-progress-elo)**: How Much Has Embodied AI Progressed? A Meta-Analysis on Robot Manipulation Benchmarks vs. VLA, WAM, and LLM Agents <sub>(listed under [Analyses, Critiques & Reproducibility](#critiques))</sub>
- ↪ **[Efficient VLA survey](#efficient-vla-survey)**: A Survey on Efficient Vision-Language-Action Models <sub>(listed under [Making It Fast & Cheap](#fast))</sub>

</details>

<a id="foundations"></a>
## 🏛️ Foundations (pre-2025)

*The LLM-as-planner and code-as-policy lineage this area grew from.*

<details open><summary><b>5 entries</b></summary>

<a id="voxposer"></a>
- **[VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/abs/2307.05973)**
  Stanford · *Paper* · 2023-07-12 · `📄 peer-reviewed` · 🏷️ CoRL 2023  
  [[Paper](https://arxiv.org/abs/2307.05973)] [[Project](https://voxposer.github.io/)] [[Code](https://github.com/huangwl18/VoxPoser)] ![stars](https://img.shields.io/github/stars/huangwl18/VoxPoser?style=flat-square&label=%E2%98%85)  
  Zero-shot trajectory synthesis from LLM-composed value maps, with no learned System 1.  
  <sub>**Below it:** analytic (IK / waypoints / scripted) · **Interface:** LLM writes code that composes 3D value maps; a motion planner synthesizes trajectories · **Eval:** sim+real</sub>  

<a id="progprompt"></a>
- **[ProgPrompt: Generating Situated Robot Task Plans using Large Language Models](https://arxiv.org/abs/2209.11302)**
  — · *Paper* · 2022-09-22 · `📄 peer-reviewed` · 🏷️ ICRA 2023  
  [[Paper](https://arxiv.org/abs/2209.11302)]  
  Programmatic prompting for situated task plans.  
  <sub>**Below it:** analytic (IK / waypoints / scripted) · **Interface:** Program-like prompts listing available actions and objects · **Eval:** sim+real</sub>  

<a id="code-as-policies"></a>
- **[Code as Policies: Language Model Programs for Embodied Control](https://arxiv.org/abs/2209.07753)**
  Google · *Paper* · 2022-09-16 · `📄 peer-reviewed` · 🏷️ ICRA 2023  
  [[Paper](https://arxiv.org/abs/2209.07753)] [[Project](https://code-as-policies.github.io/)] [[Code](https://github.com/google-research/google-research/tree/master/code_as_policies)]  
  Direct ancestor of CaP-X, OpenRUA, and AMP1.  
  <sub>**Below it:** analytic (IK / waypoints / scripted) · **Interface:** LLM writes policy code over perception and control APIs · **Eval:** real</sub>  

<a id="inner-monologue"></a>
- **[Inner Monologue: Embodied Reasoning through Planning with Language Models](https://arxiv.org/abs/2207.05608)**
  Google · *Paper* · 2022-07-12 · `📄 peer-reviewed` · 🏷️ CoRL 2022  
  [[Paper](https://arxiv.org/abs/2207.05608)]  
  Closed-loop feedback for LLM planners, the ancestor of today's observe-and-repair agent loops.  
  <sub>**Below it:** frozen learned policy · **Interface:** Closed-loop language feedback (success detection, scene description) to an LLM planner · **Eval:** real</sub>  

<a id="saycan"></a>
- **[Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://arxiv.org/abs/2204.01691)**
  Google · *Paper* · 2022-04-04 · `📄 peer-reviewed` · 🏷️ CoRL 2022  
  [[Paper](https://arxiv.org/abs/2204.01691)]  
  The original 'LLM picks from a learned skill library' design.  
  <sub>**Model:** PaLM · **Below it:** frozen learned policy · **Interface:** LLM scores candidate skills; learned value functions ground feasibility · **Eval:** real</sub>  

</details>

## Legend

| Badge | Meaning |
|---|---|
| `📄 peer-reviewed` | Published at a peer-reviewed venue. |
| `📝 preprint` | arXiv / preprint only. |
| `💻 code / results` | Preprint or report **with** released code, data, or full results. |
| `💬 post only` | Blog, project page or report with no paper yet. |
| `🔁 secondary report` | Second-hand report; find and cite the primary source. |
| `⚠️ needs verification` | Not yet checked against the source by a maintainer. |

**Below it** says what the frontier model's output feeds into: `none`; `analytic` (IK, waypoint interpolation, scripted controllers); `frozen learned policy` (a VLA, WAM or whole-body tracker it steers but doesn't train); `jointly trained` (classic dual-system VLA); `trained by the agent` (the frontier model trains its own System 1).

## How this list is maintained

- **Data-first.** `README.md` is generated from [`data/entries.json`](data/entries.json), [`data/results.json`](data/results.json) and [`data/taxonomy.json`](data/taxonomy.json) by [`scripts/build_readme.py`](scripts/build_readme.py). Don't edit the README by hand.
- **Verified.** [`scripts/validate.py`](scripts/validate.py) checks the schema, checks every arXiv ID against the arXiv API title (`--arxiv`), and checks that links resolve (`--links`).
- **Daily, automated.** A scheduled Claude Code agent runs [`scripts/collect.py`](scripts/collect.py) (arXiv search, papers citing the anchor papers, new additions to the related lists, venue updates) and scans lab blogs and announcements, triages every candidate against the scope, edits the data, validates it, and pushes. Its instructions are in [MAINTAINING.md](MAINTAINING.md); every decision, including rejections, is recorded in [`data/seen.json`](data/seen.json) and [`data/changelog.json`](data/changelog.json). A GitHub Action re-validates every push and checks links daily. Spot an error? Open an issue; corrections win.
- **Editorial rules** (adapted from benchflow-ai/awesome-embodied-agents): numbers are quoted verbatim from the source; every result row says who measured it; sim vs real, trial counts and the success judge are recorded; authors' own stated limitations go in the caveats.

## Related lists

<sub>Stars and last push read from the GitHub API on 2026-12-12.</sub>

| List | ★ | Last push | Angle |
|---|---|---|---|
| [kairunwen/Awesome-Robot-Use-Agent](https://github.com/kairunwen/Awesome-Robot-Use-Agent) | 331 | 2026-12-08 | The largest robot-use-agent list: papers, projects, social demos, benchmarks, searchable site. |
| [visitworld123/Awesome-Robot-Use-Agent](https://github.com/visitworld123/Awesome-Robot-Use-Agent) | 115 | 2026-11-17 | Robot-use agents, a dual-system section, self-evolving agents, runtimes. |
| [zjwzcx/Awesome-Astra-Embodied-AI](https://github.com/zjwzcx/Awesome-Astra-Embodied-AI) | 1255 | 2026-12-07 | GPT-6 Astra only; mostly case-by-case demos (X / RedNote). |
| [showlab/Awesome-Multimodal-Embodied-Agent](https://github.com/showlab/Awesome-Multimodal-Embodied-Agent) | 300 | 2026-12-04 | Paper list behind Show Lab's computer-use → robot-use survey. |
| [benchflow-ai/awesome-embodied-agents](https://github.com/benchflow-ai/awesome-embodied-agents) | 9 | 2026-10-25 | Strong editorial rules (verbatim numbers, who judged success, trial counts). This list borrows them. |
| [w-xb/awesome-agentic-robotics](https://github.com/w-xb/awesome-agentic-robotics) | 35 | 2026-12-04 | Memory, planning, world models, verification, failure recovery. |
| [tantansir/llm-for-robot-control](https://github.com/tantansir/llm-for-robot-control) | 2 | 2026-12-10 | Survey catalog of ~220 systems organized by action interface. |
| [chonghanqin/Awesome-Agentic-Robots](https://github.com/chonghanqin/Awesome-Agentic-Robots) | 243 | 2026-12-06 | Companion list to the 'Towards Agentic Robots' survey. |
| [lysandre001/awesome-code-as-policy-Robot-learning](https://github.com/lysandre001/awesome-code-as-policy-Robot-learning) | 20 | 2026-06-24 | Short code-as-policy list (17 entries). |
| [GT-RIPL/Awesome-LLM-Robotics](https://github.com/GT-RIPL/Awesome-LLM-Robotics) | 4511 | 2026-10-29 | The classic broad LLM-for-robotics list. |
| [zchoi/Awesome-Embodied-Robotics-and-Agent](https://github.com/zchoi/Awesome-Embodied-Robotics-and-Agent) | 1934 | 2026-12-11 | Broad embodied AI with LLMs. |
| [SajjadPSavoji/awesome-weight-space-programming](https://github.com/SajjadPSavoji/awesome-weight-space-programming) | 13 | 2026-12-11 | Not robotics-specific; its data-driven, daily-rebuilt format inspired this list. |

## Contributing

Add or fix an entry in `data/entries.json` (and `data/results.json` for numbers), then run:

```bash
python3 scripts/validate.py --arxiv      # schema + arXiv title check
python3 scripts/build_readme.py          # regenerate README.md
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the entry schema and editorial rules.

## Citation

```bibtex
@misc{awesome_frontier_robot_policies,
  title  = {Awesome Frontier Models as Robot Policies},
  year   = {2026},
  note   = {https://github.com/liuxjerry/awesome-frontier-models-as-robot-policies}
}
```

License: [CC0 1.0](LICENSE). To the extent possible under law, the contributors have waived all copyright to this list.
