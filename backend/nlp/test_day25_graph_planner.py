from backend.nlp.graph_planner import GraphPlanner

test_cases = [
    {
        "intent": "graph",
        "entities": {
            "variables": ["temperature"],
            "min_depth": 0,
            "max_depth": 200
        }
    },
    {
        "intent": "graph",
        "entities": {
            "variables": ["temperature"],
            "start_date": "2020-01-01",
            "end_date": "2023-12-31"
        }
    },
    {
        "intent": "graph",
        "entities": {
            "variables": ["temperature", "salinity"]
        }
    },
    {
        "intent": "map",
        "entities": {}
    },
    {
        "intent": "stats",
        "entities": {
            "variables": ["temperature"]
        }
    }
]

for case in test_cases:
    plan = GraphPlanner.plan(
        intent=case["intent"],
        entities=case["entities"]
    )

    print("=" * 60)
    print("INPUT:", case)
    print("GRAPH PLAN:", plan)
