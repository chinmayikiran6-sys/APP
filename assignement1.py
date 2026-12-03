import math

delivery_agents = [
    {"code": "P201", "name": "Arjun", "position": (12, 11),
     "availability": 1, "completed_orders": 8, "customer_rating": 5, "waiting_time": 10},

    {"code": "P202", "name": "Meera", "position": (9, 8),
     "availability": 1, "completed_orders": 4, "customer_rating": 4, "waiting_time": 8},

    {"code": "P203", "name": "Vikram", "position": (9, 8),
     "availability": 0, "completed_orders": 4, "customer_rating": 3, "waiting_time": 12},

    {"code": "P204", "name": "Sneha", "position": (11, 9),
     "availability": 1, "completed_orders": 2, "customer_rating": 5, "waiting_time": 6}
]

pickup_point = (6, 7)


def calculate_distance(agent):
    current_x, current_y = agent["position"]
    pickup_x, pickup_y = pickup_point

    return math.sqrt(
        (current_x - pickup_x) ** 2 +
        (current_y - pickup_y) ** 2
    )


# 1. Select only available delivery agents
free_agents = [
    agent for agent in delivery_agents
    if agent["availability"] == 1
]

if not free_agents:
    print("All delivery agents are busy. Order added to waiting queue.")

else:
    # 2. Select agents with the fewest completed orders
    least_orders = min(
        agent["completed_orders"]
        for agent in free_agents
    )

    shortlisted = [
        agent for agent in free_agents
        if agent["completed_orders"] == least_orders
    ]

    # 3. Select the agent with the highest customer rating
    best_rating = max(
        agent["customer_rating"]
        for agent in shortlisted
    )

    shortlisted = [
        agent for agent in shortlisted
        if agent["customer_rating"] == best_rating
    ]

    # 4. Select the nearest agent
    shortest_distance = min(
        calculate_distance(agent)
        for agent in shortlisted
    )

    shortlisted = [
        agent for agent in shortlisted
        if calculate_distance(agent) == shortest_distance
    ]

    # 5. If still tied, select the agent who has waited longest
    assigned_agent = max(
        shortlisted,
        key=lambda agent: agent["waiting_time"]
    )

    # Update the selected agent's details
    assigned_agent["availability"] = 0
    assigned_agent["completed_orders"] += 1

    print("Delivery Assigned to", assigned_agent["code"])