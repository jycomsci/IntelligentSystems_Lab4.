class ExpertSystem:
    def __init__ (self):
        self.facts = set()
        self.rules = []

def add_fact(self, fact):
    self.facts.add(fact)

def add_rule(self, rule):
    self.rules.append(rule)

def infer_forward(self):
    pass

def infer_backward(self, goal, visited=None, depth=0):
    indent = "  " * depth
    if visited is None:
        visited = set()

    print(f"{indent}Checking: {goal}")

    if goal in visited:
        print(f"{indent}Already visited {goal}, skipping to avoid loop.")
        return False
    visited.add(goal)

    if goal in self.facts:
        print(f"{indent}{goal} is a known fact.")
        return True

    applicable_rules = [r for r in self.rules if r['consequent'] == goal]

    if not applicable_rules:
        response = input(f"{indent}Does the animal have the feature '{goal}'? (y/n): ").strip().lower()
        while response not in ('y', 'n'):
            response = input(f"{indent}Please type 'y' for yes or 'n' for no: ").strip().lower()
        if response == 'y':
            self.facts.add(goal)
            print(f"{indent}Added {goal} as a fact.")
            return True
        else:
            print(f"{indent}Cannot confirm {goal}.")
            return False

    for rule in applicable_rules:
        print(f"{indent}Trying rule: IF {rule['antecedent']} THEN {goal}")
        all_met = True
        for condition in rule['antecedent']:
            if not self.infer_backward(condition, visited.copy(), depth + 1):
                all_met = False
                print(f"{indent}Rule failed for {goal} due to {condition}")
                break
        if all_met:
            self.facts.add(goal)
            print(f"{indent}Rule succeeded. Added {goal} as a fact.")
            return True

    print(f"{indent}No rules could prove {goal}.")
    return False

if __name__ == "__main__":
    system = ExpertSystem()

system.add_fact("has_gills")
system.add_fact("can_swim")
system.add_fact("lays_egg")

system.add_rule({"antecedent": ["has_fur", "eats_meat", "has_tawny_color", "has_dark_spots"], "consequent": "cheetah"})
system.add_rule({"antecedent": ["has_fur", "eats_meat", "has_tawny_color", "has_black_stripes"], "consequent": "tiger"})
system.add_rule({"antecedent": ["has_feathers", "can_fly", "lays_eggs"], "consequent": "bird"})
system.add_rule({"antecedent": ["has_fur", "gives_birth"], "consequent": "mammal"})
system.add_rule({"antecedent": ["has_scales", "lays_egg"], "consequent": "reptile"})
system.add_rule({"antecedent": ["can_swim", "lays_egg", "has_gills"], "consequent": "fish"})
system.add_rule({"antecedent": ["mammal"], "consequent": "has_fur"})
system.add_rule({"antecedent": ["mammal", "has_hooves"], "consequent": "ungulate"})

goal = input("Enter the animal to identify (e.g., 'cheetah'): ")
result = system.infer_backward(goal, depth=0)

print(f"\nConclusion: The hypothesis that it is a '{goal}' is {result}.")
print(f"Final set of facts: {system.facts}")
