<div align="center">

# 🌕 Autonomous Lunar Landing using Proximal Policy Optimization (PPO)

### Deep Reinforcement Learning for Autonomous Spacecraft Landing using PPO, Stable-Baselines3, and Gymnasium LunarLander-v3

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red?logo=pytorch)
![Stable-Baselines3](https://img.shields.io/badge/Stable--Baselines3-RL-green)
![Gymnasium](https://img.shields.io/badge/Gymnasium-Reinforcement%20Learning-orange)
![Box2D](https://img.shields.io/badge/Box2D-Physics%20Engine-blue)
![License](https://img.shields.io/badge/License-MIT-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

</p>

</div>

---

# 📖 Project Overview

This project demonstrates how **Deep Reinforcement Learning (DRL)** can be used to train an autonomous spacecraft to safely land on a designated landing pad in the **Gymnasium LunarLander-v3** environment.

The agent is trained using **Proximal Policy Optimization (PPO)**, a policy-gradient reinforcement learning algorithm that balances exploration and stable policy updates through clipped optimization. PPO is widely used for continuous and discrete control tasks because of its strong empirical performance and training stability. :contentReference[oaicite:0]{index=0}

Instead of relying on manually designed control rules, the agent learns optimal landing strategies through trial-and-error interactions with the simulated environment.

---

# 🎯 Objectives

- Train an autonomous lunar lander using PPO.
- Learn optimal landing policies from environmental rewards.
- Evaluate policy performance across multiple episodes.
- Visualize learning progress during training.
- Demonstrate practical Reinforcement Learning implementation.

---

# 🚀 Environment

| Property | Value |
|-----------|-------|
| Environment | LunarLander-v3 |
| Framework | Gymnasium |
| Physics Engine | Box2D |
| Observation Space | 8 Continuous Variables |
| Action Space | 4 Discrete Actions |

### Available Actions

| Action | Description |
|---------|-------------|
| 0 | Do Nothing |
| 1 | Fire Left Engine |
| 2 | Fire Main Engine |
| 3 | Fire Right Engine |

---

# 🧠 PPO Workflow

```
             Environment
                  │
                  ▼
          Current Observation
                  │
                  ▼
          PPO Policy Network
                  │
                  ▼
             Selected Action
                  │
                  ▼
     LunarLander Environment
                  │
                  ▼
        Reward + Next State
                  │
                  ▼
        PPO Policy Update
```

---

# 📂 Project Structure

```
Autonomous-Lunar-Landing-PPO/

│
├── models/
│   └── ppo_lunarlander.zip
│
├── logs/
│   └── training_monitor.csv
│
├── graphs/
│   └── learning_curve.png
│
├── videos/
│   └── rl-video-episode-0.mp4
│
├── screenshots/
│
├── train.py
├── evaluate.py
├── test.py
├── plot_training.py
├── record_video.py
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# ⚙️ PPO Hyperparameters

| Hyperparameter | Value |
|---------------|-------|
| Policy | MlpPolicy |
| Learning Rate | 0.0003 |
| Discount Factor (γ) | 0.99 |
| Batch Size | 64 |
| Rollout Steps | 2048 |
| Epochs | 10 |
| Clip Range | 0.2 |

---

# 📈 Training Process

The PPO agent learns by repeatedly:

- Observing the environment
- Selecting an action
- Receiving rewards
- Updating the policy network
- Improving future decisions

Training continues until the policy converges toward stable landings.

---

# 📊 Results

## Evaluation Performance

| Metric | Value |
|---------|-------|
| Mean Reward | **170.91** |
| Standard Deviation | **101.20** |
| Training Timesteps | **500,000** |

### Sample Episode Rewards

| Episode | Reward |
|---------|--------|
| 1 | 256.16 |
| 2 | 193.09 |
| 3 | 233.42 |
| 4 | 240.13 |
| 5 | 234.41 |

The trained policy consistently achieves stable landings and demonstrates strong control performance.

---

# 📷 Screenshots

Create a **screenshots** folder and add:

```
screenshots/

├── environment.png
├── training_curve.png
├── reward_plot.png
├── successful_landing.png
├── evaluation_results.png
└── video_demo.png
```

---

# 🛠 Technologies Used

- Python
- Gymnasium
- Stable-Baselines3
- PyTorch
- NumPy
- Pandas
- Matplotlib
- Box2D

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/Autonomous-Lunar-Landing-PPO.git
```

Move into the project

```bash
cd Autonomous-Lunar-Landing-PPO
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Train Agent

```bash
python train.py
```

## Evaluate Agent

```bash
python evaluate.py
```

## Test Agent

```bash
python test.py
```

## Record Gameplay

```bash
python record_video.py
```

## Plot Learning Curve

```bash
python plot_training.py
```

---

# 📊 Learning Outcomes

This project demonstrates practical knowledge of:

- Reinforcement Learning
- Markov Decision Processes
- Policy Gradient Methods
- PPO Algorithm
- Actor-Critic Architecture
- Reward Optimization
- Gymnasium Environment
- Stable-Baselines3
- Autonomous Decision Making

---

# 🔮 Future Improvements

- Continuous Action PPO
- Hyperparameter Optimization
- TensorBoard Integration
- Curriculum Learning
- Domain Randomization
- SAC and TD3 Comparison
- Multi-Agent Landing
- Deployment on Realistic Simulators

---

# 👨‍💻 Author

**Shaktiraj Singh Chouhan**

Integrated M.Tech (Artificial Intelligence)

VIT Bhopal University

**Registration Number:** 23MIM10143

**Application Number:** IN26010341

**Batch:** 1A

**Email:** shaktiraj.23mim10143@vitbhopal.ac.in

**GitHub**

https://github.com/chouhanshaktiraj-netizen

---

# 📄 License

This project is licensed under the MIT License.

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

</div>