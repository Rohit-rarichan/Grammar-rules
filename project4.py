# project4.py
#
# ICS 33 Spring 2024
# Project 4: Still Looking for Something

from file_reader import create_rules_dictionary,create_rules_list

def main() -> None:
    '''takes the input'''
    file =  input()
    rule_list = create_rules_list(file)
    rule_dict = create_rules_dictionary(rule_list)
    num_of_lines = int(input())
    start = input()


if __name__ == '__main__':
    main()
