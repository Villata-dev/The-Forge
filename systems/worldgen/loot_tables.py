import random
class LootRoller:
    def roll_drop(self, weights_dict):
        total = sum(weights_dict.values())
        pick = random.uniform(0, total)
        current = 0
        for item, weight in weights_dict.items():
            current += weight
            if current >= pick: return item
