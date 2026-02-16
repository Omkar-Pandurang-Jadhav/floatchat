import re


class EntityExtractor:
    """
    Robust entity extraction with strict context rules.
    Backward-compatible with Day 28.
    """

    VARIABLE_ALIASES = {
        "temperature": ["temperature", "temp"],
        "salinity": ["salinity", "salt"],
        "pressure": ["pressure", "pres"]
    }

    FLOAT_ID_PATTERN = r"\b\d{7}\b"

    def extract(self, message: str) -> dict:
        msg = message.lower()

        entities = {
            "variables": [],
            "float_ids": [],
            "comparison": False,
            "start_date": None,
            "end_date": None,
            "min_depth": None,
            "max_depth": None
        }

        # -----------------------------
        # FLOAT IDS (NEW, SAFE)
        # -----------------------------
        entities["float_ids"] = re.findall(self.FLOAT_ID_PATTERN, msg)

        if len(entities["float_ids"]) >= 2:
            entities["comparison"] = True

        # -----------------------------
        # VARIABLES (STRICT WORD BOUNDARY)
        # -----------------------------
        for canonical, aliases in self.VARIABLE_ALIASES.items():
            for alias in aliases:
                if re.search(rf"\b{alias}\b", msg):
                    entities["variables"].append(canonical)
                    break

        # -----------------------------
        # DATE RANGE (YEARS ONLY)
        # -----------------------------
        years = re.findall(r"\b(19\d{2}|20\d{2})\b", msg)

        if len(years) >= 1:
            entities["start_date"] = f"{years[0]}-01-01"
        if len(years) >= 2:
            entities["end_date"] = f"{years[1]}-12-31"

        # -----------------------------
        # DEPTH RANGE — STRICT (NO YEAR CONFUSION)
        # -----------------------------
        depth_between = re.search(
            r"(?:depth\s*)?(?:between\s*)?(\d+)\s*(?:m|meter|meters|db|decibar)\s*(?:to|and)\s*(\d+)\s*(?:m|meter|meters|db|decibar)",
            msg
        )

        if depth_between:
            entities["min_depth"] = float(depth_between.group(1))
            entities["max_depth"] = float(depth_between.group(2))
            return entities

        depth_simple = re.search(
            r"(?:depth\s*)?(\d+)\s*(?:to|and)\s*(\d+)\s*(?:m|meter|meters|db|decibar)",
            msg
        )

        if depth_simple:
            entities["min_depth"] = float(depth_simple.group(1))
            entities["max_depth"] = float(depth_simple.group(2))
            return entities

        depth_below = re.search(
            r"(?:below|under)\s*(\d+)\s*(?:m|meter|meters|db|decibar)",
            msg
        )
        if depth_below:
            entities["max_depth"] = float(depth_below.group(1))
            return entities

        depth_above = re.search(
            r"(?:above|over)\s*(\d+)\s*(?:m|meter|meters|db|decibar)",
            msg
        )
        if depth_above:
            entities["min_depth"] = float(depth_above.group(1))
            return entities
        
        # -----------------------------
        # FLOAT IDs (WMO numbers)
        # -----------------------------
        float_ids = re.findall(r"\b\d{7}\b", msg)
        if float_ids:
            entities["float_ids"] = float_ids
        else:
            entities["float_ids"] = []

        return entities
