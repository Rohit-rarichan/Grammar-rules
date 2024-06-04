from random import randint
class FakeRule:
   def __init__(self, list_of_options: list):
       self.list_of_options = list_of_options
       self.total_weight = 0
       self.option = None
       self.weights = []
       self.separate_options()
       self.pick_option()
   def separate_options(self):
       '''creates a list of Options'''
       new_list = []
       for option in self.list_of_options:
           option = option.split(" ")
           weight = int(option[0])
           self.total_weight += weight
           self.weights.append(weight)
           list_of_symbols = option[1:]
           new_list.append(list_of_symbols)
       self.list_of_options = new_list
   def pick_option(self):
        '''creates weighted list and picks first option from weighted list'''
        weighted_list = []
        for i in range(len(self.list_of_options)):
            for j in range(self.weights[i]):
                weighted_list.append(self.list_of_options[i])
        self.option = self.list_of_options[0]
        return weighted_list