import random

# This module is to build rewards dictionaries in minor, medium, and major categories. These rewards are used to motivate me to complete tasks.

micro_rewards = [
    "High-protein snack",
    "Specialty drink",
    "20 minutes of reading your current book"
]

medium_rewards = [
    "Watch an episode of your favorite show",
    "30 min movie break",
    "Working on a personal costume project for 30 minutes",
    "Work on a Warhammer 40k model for 30 minutes",
    "30 minutes of gaming",
    "30 minutes of Lego time"
]

major_rewards = [
    "Research and purchase a new part for the homelab",
    "Pick up a new project for the homelab",
    "Design a new seciton of home improvement",
    "1 hour in the garage working on a project",
    "1 hour of gaming"
]

def get_reward(tier):
    tier = tier.lower()
    if tier == "micro":
        return random.choice(micro_rewards)
    elif tier == "medium":
        return random.choice(medium_rewards)
    elif tier == "major":
        return random.choice(major_rewards)
    else:
        raise ValueError("Invalid tier. Please choose 'micro', 'medium', or 'major'.")

#Example usage:
if __name__ == "__main__":
    chosen_tier = input("Enter reward tier (micro, medium, major): ")
    print(f"Your reward: {get_reward(chosen_tier)}")