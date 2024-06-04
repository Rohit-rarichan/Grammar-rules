from pathlib import Path
def create_rules_list(file: str) -> list:
    '''reads file and creates list of rules'''
    input_file = Path(file)
    rules = []
    with open(file, 'r') as input_file:
        rule = []
        for line in input_file:
            if line.startswith("{"):
                rule = []
            elif line.startswith("}"):
                rules.append(rule)
            elif line.isspace():
                pass
            else:
                rule.append(line[:-1])
    return rules

def create_rules_dictionary(rule_list: list):
    '''creates dictionary from rule list with key being variable name and
        value being the rule'''
    rules_dict = {}
    for rule in rule_list:
        rules_dict[rule[0]] = rule[1:]
    return rules_dict
