# project4.py
#
# ICS 33 Spring 2024
# Project 4: Still Looking for Something

from file_reader import create_rules_dictionary,create_rules_list
from grammar import Grammar

def main() -> None:
    '''takes the input'''
    file =  input()
    rule_list = create_rules_list(file)
    rule_dict = create_rules_dictionary(rule_list)
    num_of_lines = int(input())
    start = input()
    run_program(rule_dict, num_of_lines, start)

def run_program(rule_dict: dict, num_of_lines: int, start: str) -> None:
    '''creates Grammar object and calls its generate fragment method
        and prints generated lines'''
    grammar = Grammar(rule_dict, num_of_lines, start)
    for i in range(num_of_lines):
        fragment = grammar.generate_fragment()
        str_print = ""
        for part in fragment:
            str_print+= str(part) + " "
        str_print = str_print.strip()
        print(str_print)



if __name__ == '__main__':
    main()
