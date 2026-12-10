---
title: "Reinforcement Learning for Resident Evil Outbreak File #2"
shortTitle: "Reinforcement Learning for Resident Evil Outbreak File #2"
description: "A Gym environment and a reinforcement learning gameplay agent for Resident Evil Outbreak File #2."
order: 4
category: current
featured: false
image: "/images/outbreak-rl/demo-thumbnail.jpg"
video: "/images/outbreak-rl/demo.mp4"
videoCaption: "Video 1: Demonstration of a successful run using the final trained policy."
imageAlt: "Resident Evil Outbreak File #2 gameplay demo"
tags:
  - Reverse Engineering
  - Reinforcement Learning
links:
  - label: GitHub
    href: "https://github.com/Shade9378/outbreak2_env"
---

## Project Overview

For this project, I developed a Gym environment based on the video game *Resident Evil Outbreak: File #2* to investigate how reinforcement learning (RL) methods can be effectively applied to this game. I believe this is a pretty natural application of RL because the player needs to make a series of decisions through interactions with the environment, where the effectiveness of each decision often depends on its long-term consequences rather than just its immediate outcomes. However, it also inherits many of the challenges that traditional RL algorithms can struggle with, such as long-horizon decision-making, temporal credit assignment, relational learning, and exploration under resource constraints. One prime example of these problems is the Underbelly scenario, in which the player needs to complete a series of interdependent objectives across different areas of a subway station to escape from it. Certain items can only be used on specific objects under certain environmental conditions, such as repair tape only being usable on a damaged pipe after the water supply has been shut off. Some actions also have consequences much later in the scenario, such as repairing the pipe and restoring the water supply allowing the sprinkler system to function when a train eventually crashes and starts a fire. All of this has to be done while dealing with enemies, managing limited inventory space, health, and resources such as healing items and ammunition, and doing so in a timely manner, as the player's infection gauge increases over time and once it reaches 100% the game will instantly kill you. Navigation itself can also be challenging because, like many older Resident Evil games, the game uses predetermined camera angles that change depending on the player's location, making it more difficult for an agent to maintain spatial awareness and consistent movement based on visual observations alone. So these problems combined make me think this project is very interesting from both a research and an engineering standpoint. Right now, I am interested in exploring this from two aspects:

1. **Environment and infrastructure design:** How can we formulate the learning problem through the design of the observation space, action space, and reward structure, and design the underlying training infrastructure to improve the effectiveness, efficiency, and scalability of learning?
2. **Algorithmic approaches:** What types of RL algorithms and learning strategies are better suited to addressing the challenges presented by this game, and how can we adapt or combine existing methods to address these challenges?

## Preliminary Experimental Setup

For my preliminary experiments, I focused on a small starting section of the Wild Things scenario (outside of the zoo), where the agent needs to enter the Elephant Restaurant, acquire and read Joseph's notebook, exit the restaurant, return to the zoo gate, and enter the zoo. Each episode starts from the same save state, with enemies and unrelated collectible items removed so that I can focus on navigation and interaction learning for now.

### Observation and Action Spaces

The camera-angle problem I previously mentioned, combined with the fact that inventory and health information are hidden unless explicitly toggled on, made learning from visual observations alone really problematic. So instead, I reverse-engineered important game-state variables like the agent's position, orientation, task progress, recent action feedback, and relative position to its targets, and constructed a 90-dimensional state vector containing these infos and fed it to the agent as an observation. The agent has seven discrete actions covering movement, interaction, and document handling, with some of the UI related interaction like opening/closing document/interaction prompts handlled automatically by the environment.

### Training Approach

I used PPO (CleanRL) with curriculum learning, progressively introducing different stages of the task:

**Restaurant entry => Notebook acquisition => Restaurant exit => Unified restaurant route => Zoo entry**

Previously learned policies were combined through supervised policy distillation and further fine-tuned using PPO, so that a single policy that can perform the entire sequence without switching between policies.

### Reward Design

For the reward function, there are three main things I want to encourage: completion of task objectives, progress toward the current target, and efficient use of time. Since different actions also take different amounts of game time to execute, I take action duration into consideration when computing the reward.

<div style="overflow-x: auto; padding: 1rem 0;" aria-label="Reward equation"><math display="block"><msub><mi>r</mi><mi>t</mi></msub><mo>=</mo><mn>100</mn><mo>[</mo><msup><mi>&gamma;</mi><msub><mi>&tau;</mi><mi>t</mi></msub></msup><msub><mi>b</mi><mi>t</mi></msub><mo>+</mo><msup><mi>&gamma;</mi><msub><mi>&tau;</mi><mi>t</mi></msub></msup><mi>&Phi;</mi><mo>(</mo><msub><mi>s</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>)</mo><mo>-</mo><mi>&Phi;</mi><mo>(</mo><msub><mi>s</mi><mi>t</mi></msub><mo>)</mo><mo>-</mo><mn>0.001</mn><msub><mi>&tau;</mi><mi>t</mi></msub><mfrac><msub><mi>d</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mrow><msub><mi>d</mi><mrow><mi>t</mi><mo>+</mo><mn>1</mn></mrow></msub><mo>+</mo><mn>4000</mn></mrow></mfrac><mo>]</mo></math></div>

Where:

- &gamma; = 0.995 is the discount factor.
- &tau;<sub>t</sub> is the elapsed game-counter units divided by 30.
- b<sub>t</sub> is the sum of newly completed milestone bonuses.
- d<sub>t+1</sub> is the distance to the current target.
- &Phi;(s) = 0.5 / (1 + d/4000) when the agent is in the target room, and zero otherwise. The next-state potential is also set to zero on terminal transitions.

For the full zoo entry task, the milestone bonuses are defined as follows:

| Milestone                                | Bonus before scaling |
| ---------------------------------------- | -------------------: |
| Open restaurant door                     |                 0.20 |
| Enter restaurant                         |                 0.10 |
| Acquire notebook                         |                 1.00 |
| Read and close notebook                  |                 0.30 |
| Return outside after notebook completion |                 0.10 |
| Interact with zoo gate                   |                 0.25 |
| Enter zoo                                |                 1.00 |

Each milestone can only be rewarded once per episode to prevent the agent from exploiting repeated interactions. During curriculum learning, the successful terminal objective of each training stage is assigned a bonus of 1.0 before scaling.

The reason I reward intermediate objectives is that it would be pretty difficult for the agent to discover the entire sequence of actions needed to enter the zoo through exploration alone. Even between these objectives, the agent needs to perform a considerable number of actions, which is why I also use potential-based reward shaping to provide the agent with feedback on whether it is making progress toward its current target.

Another thing I want to encourage is for the agent to complete these objectives in a timely manner, especially considering how important time management is in the actual game. However, I also want to give the agent some flexibility when it is close to a target, since it may need to spend some time adjusting its position and orientation to interact with an object. This is why the time penalty decreases as the agent gets closer to its target.

Of course, there are some problems with this design. For example, getting closer to a target does not necessarily mean the agent is making useful progress, since there could be obstacles between the agent and the target. There is also the question of how much each objective should be rewarded relative to the others, how strongly inefficient movement should be penalized, etc. Most of these values are currently based on my own reasoning and experimentation rather than a systematic evaluation of different reward configurations.

## Preliminary Results

### Training Progression

| Stage | Objective                                       | Successful episodes |
| ----- | ----------------------------------------------- | ------------------: |
| 1     | Enter the restaurant                            |       12/29 (41.4%) |
| 2     | Enter and acquire the notebook                  |      84/120 (70.0%) |
| 3     | Exit after acquiring and reading the notebook   |      53/100 (53.0%) |
| 4     | Complete the entire restaurant route            |       48/60 (80.0%) |
| 5     | Complete the restaurant route and enter the zoo |       22/35 (62.9%) |

The recorded demonstration shows the agent completing the entire task in 1,270 decisions over approximately 3 minutes and 41 seconds under accelerated emulation, without manual intervention or policy updates.

Across the 22 successful training episodes of the full task, the average recorded episode interval was approximately 180 seconds, compared to approximately 20–30 seconds when I play the same section myself. However, this is not a controlled comparison given the differences in emulator speed and the inclusion of reset and training overhead in the agent's recorded time.

## Limitations

These preliminary results demonstrate that a single policy can perform a sequence of interdependent navigation and interaction objectives through curriculum learning, but there are still quite a few problems, both with the training infrastructure and the learning approach itself, that I am currently working on or would like to explore further:

- **Training speed and computational resources:** One of the biggest problems I have encountered so far is how slowly I can collect training samples. For example, even when I set the emulator speed to 100×, the actual free-running emulation speed I was able to achieve was only around 8.53×. I also experimented with running multiple emulator instances in parallel, but the increase in throughput was not proportional to the number of instances.

| Workers | Sampling throughput |
| ------- | ------------------: |
| 1       |   17.73 decisions/s |
| 2       |   27.10 decisions/s |
| 4       |   46.55 decisions/s |

During actual PPO training with four workers, I was able to achieve around 30.36 decisions/s, with the workers collectively consuming approximately 5.10 GiB of private memory. At this rate, collecting just 500,000 decisions would take around 4.6 hours. There is also a limit to how many emulator instances I can run given the amount of memory available on my machine, which makes experimenting with different environment configurations and learning algorithms very time-consuming.

- **Dependence on curriculum learning and reward engineering:** Even for a section of the game this small, I had to manually break down the task into multiple stages, combine previously learned policies, and spend quite a bit of time experimenting with the reward function. One thing I am concerned about is how well this approach will scale as I introduce longer and more complex objectives. Ideally, I would like to explore approaches that require less prior knowledge about how a task should be completed.

- **Simplification of the learning problem:** For now, I have simplified the game quite significantly by removing enemies and unrelated items, providing the agent with information directly extracted from the game's memory, and automating certain interactions. This means that many of the problems that initially motivated me to work on this project, such as resource management, combat, and exploration under time constraints, have not really been addressed yet.

- **Reliability and generalizability:** So far, I have only experimented with a small section of one scenario, with the agent starting from the same save state. I would like to see whether the skills that the agent has learned can transfer to different starting positions, characters, difficulties, or even other scenarios of the game.
