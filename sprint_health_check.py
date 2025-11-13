import json

def assess_sprint_health(metrics):
    """Simple sprint health evaluator"""
    score = (metrics["velocity_reliability"] + metrics["commitment_accuracy"] + metrics["team_happiness"]) / 3
    return round(score, 1)

# Example
sample_metrics = {
    "velocity_reliability": 8,
    "commitment_accuracy": 7,
    "team_happiness": 9
}

print(f"Sprint Health Score: {assess_sprint_health(sample_metrics)} / 10")
