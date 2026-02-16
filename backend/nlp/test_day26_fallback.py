from backend.nlp.graph_planner import GraphPlanner


def run_test(query):
    print("\nQUERY:", query)
    result = GraphPlanner.plan(
        intent=query["intent"],
        entities=query["entities"]
    )
    print("RESULT:", result)


# -----------------------------
# TEST CASES
# -----------------------------

# 1️⃣ Missing variable
run_test({
    "intent": "graph",
    "entities": {}
})

# 2️⃣ Unsupported variable
run_test({
    "intent": "graph",
    "entities": {
        "variables": ["oxygen"]
    }
})

# 3️⃣ Time series without depth
run_test({
    "intent": "graph",
    "entities": {
        "variables": ["temperature"],
        "start_date": "2020-01-01",
        "end_date": "2023-01-01"
    }
})

# 4️⃣ Valid depth profile
run_test({
    "intent": "graph",
    "entities": {
        "variables": ["salinity"],
        "min_depth": 0,
        "max_depth": 200
    }
})
