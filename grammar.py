from random import randint
class Grammar:
    def __init__(self, rule_dict: dict, num_of_lines: int, start: str) -> None:
        self.rule_dict = rule_dict
        self.num_lines = num_of_lines
        self.start = start
    def generate_fragment(self):
        '''generates fragment for grammar creating a Rule object and calling
            its generate fragment method'''
        rule = Rule(self.rule_dict[self.start], self.rule_dict)
        yield from rule.generate_fragment()

