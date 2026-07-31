<div align="center">

# 🎯 PPO CartPole-v1 Reinforcement Learning

### Solving the Gymnasium CartPole-v1 Environment using **Proximal Policy Optimization (PPO)** and **Stable-Baselines3**

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red?logo=pytorch)
![Stable-Baselines3](https://img.shields.io/badge/Stable--Baselines3-Reinforcement%20Learning-green)
![Gymnasium](https://img.shields.io/badge/Gymnasium-CartPole--v1-orange)
![License](https://img.shields.io/badge/License-MIT-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

</p>

</div>

---

# 📖 Project Overview

This project demonstrates the application of **Deep Reinforcement Learning (DRL)** by training an intelligent agent to solve the classic **CartPole-v1** environment from **Gymnasium** using the **Proximal Policy Optimization (PPO)** algorithm.

The objective is to keep a pole balanced on a moving cart by learning an optimal policy through interaction with the environment. Rather than relying on predefined control rules, the agent improves its behavior over thousands of training episodes using reward-based learning.

The implementation uses **Stable-Baselines3**, a widely adopted reinforcement learning library built on **PyTorch**, to train, evaluate, and visualize the PPO agent.

---

# 🎯 Objectives

- Train an autonomous agent using PPO.
- Learn optimal balancing behavior through reinforcement learning.
- Evaluate the trained model across multiple episodes.
- Visualize the agent's performance.
- Demonstrate practical implementation of policy-gradient methods.

---

# 🌍 Environment Details

| Property | Value |
|-----------|-------|
| Environment | CartPole-v1 |
| Framework | Gymnasium |
| Algorithm | Proximal Policy Optimization (PPO) |
| RL Library | Stable-Baselines3 |
| Backend | PyTorch |
| Observation Space | 4 Continuous Variables |
| Action Space | 2 Discrete Actions |

---

# 📌 Observation Space

The environment provides four continuous observations:

- Cart Position
- Cart Velocity
- Pole Angle
- Pole Angular Velocity

---

# 🎮 Action Space

| Action | Description |
|---------|-------------|
| 0 | Push Cart Left |
| 1 | Push Cart Right |

---

# 🧠 PPO Training Workflow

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
            CartPole Environment
                      │
                      ▼
           Reward + Next Observation
                      │
                      ▼
             PPO Policy Optimization
```

---

# 📂 Project Structure

```
PPO-CartPole-v1-Reinforcement-Learning/

│
├── models/
│   └── ppo_model.zip
│
├── graphs/
│   └── learning_curve.png
│
├── screenshots/
│
├── train.py
├── evaluate.py
├── test.py
│
├── evaluation_report.txt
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
| Training Timesteps | 50,000 |

---

# 📈 Training Process

During training, the PPO agent repeatedly:

- Observes the current environment state.
- Selects an action.
- Receives a reward.
- Updates its policy network.
- Improves future decisions.

Training continues until the agent consistently balances the pole for long durations.

---

# 📊 Results

The trained PPO agent successfully learns to balance the pole and achieves stable performance after sufficient training.

### Evaluation

- Deterministic policy evaluation
- 100 test episodes
- Learning curve visualization
- Model checkpoint saved after training

> Detailed performance metrics are available in **evaluation_report.txt**.

---

# 📷 Screenshots

Create a **screenshots** folder and add images such as:

```
screenshots/

├── training_curve.png
├── cartpole_environment.png
├── successful_episode.png
├── evaluation_results.png
└── reward_graph.png
```

---

# 🛠 Technologies Used

- Python
- Gymnasium
- Stable-Baselines3
- PyTorch
- NumPy
- Matplotlib

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/chouhanshaktiraj-netizen/PPO-CartPole-v1-Reinforcement-Learning.git
```

Move into the project

```bash
cd PPO-CartPole-v1-Reinforcement-Learning
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Train the PPO Agent

```bash
python train.py
```

## Evaluate the Trained Model

```bash
python evaluate.py
```

## Test the Agent

```bash
python test.py
```

---

# 📈 Outputs

The project generates:

- Trained PPO model
- Learning curve graph
- Evaluation report
- Live environment visualization

---

# 🎓 Learning Outcomes

This project demonstrates practical implementation of:

- Reinforcement Learning
- Deep Reinforcement Learning
- PPO Algorithm
- Policy Gradient Methods
- Markov Decision Processes (MDP)
- Gymnasium Environments
- Stable-Baselines3
- Agent Evaluation
- Autonomous Decision Making

---

# 🔮 Future Improvements

- Hyperparameter Optimization
- TensorBoard Integration
- Curriculum Learning
- DQN vs PPO Comparison
- A2C Implementation
- SAC Implementation
- Video Recording of Episodes
- Model Deployment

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