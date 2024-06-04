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

class Rule:
   def __init__(self, list_of_options: list, rule_dict: dict) -> None:
       self.list_of_options = list_of_options
       self.total_weight = 0
       self.option = None
       self.rule_dict = rule_dict
       self.options_separate()
       self.option_pick()
   def options_separate(self):
       '''creates a list of option objects with weights and symbols
        for each option'''
       new_list = []
       for option in self.list_of_options:
           option = option.split(" ")
           weight = int(option[0])
           self.total_weight += weight
           list_of_symbols = option[1:]
           option = Option(weight, list_of_symbols, self.rule_dict)
           new_list.append(option)
       self.list_of_options = new_list
   def option_pick(self):
       '''creates a weighted list of option and picks a random option
            from it'''
       #check this works
       num = randint(1,self.total_weight)
       weighted_list = []
       for option in self.list_of_options:
           for i in range(option.get_weight()):
               weighted_list.append(option)
       self.option = weighted_list[num-1]
   def generate_fragment(self):
       '''generates fragment for random option object and
            calls its generate fragment method'''
       yield from self.option.generate_fragment()

class Option:
   def __init__(self, weight: int, list_of_symbols: list, rule_dict: dict):
       self.weight = weight
       self.list_of_symbols = list_of_symbols
       self.rule_dict = rule_dict
   def get_weight(self):
       '''returns the weight of option object'''
       return self.weight
   def generate_fragment(self):
       '''calls generate fragment method for symbol depending on if it
            is a terminal or variable'''
       for symbol in self.list_of_symbols:
           if "["  in symbol:
               symbol = symbol[1:len(symbol)-1]
               variable = Variable(symbol, self.rule_dict)
               yield from variable.generate_fragment()
           else:
               terminal = Terminal(symbol)
               yield from terminal.generate_fragment()

class Terminal:
   def __init__(self, symbol: str):
       self.symbol = symbol
   def generate_fragment(self):
       '''yields symbol of the Terminal object'''
       yield self.symbol
class Variable:
   def __init__(self, variable: str, rule_dict: dict):
       self.variable = variable
       self.rule_dict = rule_dict
   def generate_fragment(self):
       '''calls generate fragment method of Rule object taken from finding
            that variable in rule_dict'''
       rule = Rule(self.rule_dict[self.variable], self.rule_dict)
       yield from rule.generate_fragment()

