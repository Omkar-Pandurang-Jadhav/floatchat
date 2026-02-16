from backend.nlp.entity_extractor import EntityExtractor

queries = [
    "Show temperature and salinity for float 1901443",
    "Plot oxygen and chlorophyll below 500 m",
    "Compare temperature, salinity and oxygen between 2020 and 2023",
    "Show nitrate profile",
    "Plot pH and conductivity at depth 0 to 200"
]

for q in queries:
    print("=" * 80)
    print("Query:", q)
    entities = EntityExtractor.extract(q)
    for k, v in entities.items():
        print(f"{k}: {v}")
