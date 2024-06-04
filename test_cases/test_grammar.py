import contextlib
import io
from pathlib import Path
import tempfile
from os import path
import shutil
import unittest
from project4 import run_program
from grammar import Grammar, Rule, Option, Variable, Terminal
from file_reader import create_rules_list, create_rules_dictionary
from test_doubles import FakeRule

class TestReadingFileWithTempFile(unittest.TestCase):
    def setUp(self):
        self.test_directory = tempfile.mkdtemp()
        file = open(path.join(self.test_directory, 'sample.txt'), 'w')
        lines = ['{\n','HowIsBoo\n','1 Boo is [Adjective] today\n','}\n','\n', '{\n']
        file.writelines(lines)
        lines = ['Adjective\n', '3 happy\n', '3 perfect\n', '1 relaxing\n', '1 fulfilled\n', '2 excited\n', '}\n']
        file.writelines(lines)
        file.close()
    def tearDown(self):
        shutil.rmtree(self.test_directory)
    def test_create_rules_list_works(self):
        path = Path(self.test_directory + '/' + 'sample.txt')
        rule_list = create_rules_list(path)
        self.assertEqual(len(rule_list), 2)

class TestGrammarWithTestDoubles(unittest.TestCase):
    def test_create_rules_dictionary_works(self):
        rule_list = [['HowIsBoo', '1 Boo is [Adjective] today'], ['Adjective', '3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']]
        rule_dict = create_rules_dictionary(rule_list)
        self.assertEqual(len(rule_dict), 2)
    def test_grammar_object_initialization_works(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] today'], 'Adjective': ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']}
        num_of_lines = 1
        start_var = 'HowIsBoo'
        grammar = Grammar(rule_dict, num_of_lines, start_var)
        self.assertEqual(grammar.num_lines, num_of_lines)
    def test_rule_object_initialization_works(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] today'],'Adjective': ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled','2 excited']}
        list_of_options = ['1 Boo is [Adjective] today']
        rule = Rule(list_of_options, rule_dict)
        self.assertEqual(rule.rule_dict, rule_dict)
    def test_variable_object_initialization_works(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] today'],'Adjective': ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled','2 excited']}
        variable = 'HowIsBoo'
        var = Variable(variable, rule_dict)
        self.assertEqual(var.rule_dict, rule_dict)
    def test_terminal_object_initialization_works(self):
        symbol = "Boo"
        terminal = Terminal(symbol)
        self.assertEqual(terminal.symbol, symbol)
    def test_generate_fragment_method_with_one_variable(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] today'],'Adjective': ['1 fulfilled']}
        num_of_lines = 1
        start_variable = 'HowIsBoo'
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_program(rule_dict, num_of_lines, start_variable)
        self.assertEqual(output.getvalue(), 'Boo is fulfilled today\n')
    def test_generate_fragment_method_with_no_variables(self):
        rule_dict = {'HowIsBoo': ['1 Boo is happy today'],'Adjective': ['1 fulfilled']}
        num_of_lines = 1
        start_variable = 'HowIsBoo'
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_program(rule_dict, num_of_lines, start_variable)
        self.assertEqual(output.getvalue(), 'Boo is happy today\n')
    def test_generate_fragment_method_with_two_variables(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] [Day]'],'Adjective': ['1 fulfilled'], 'Day': ['1 today']}
        num_of_lines = 1
        start_variable = 'HowIsBoo'
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_program(rule_dict, num_of_lines, start_variable)
        self.assertEqual(output.getvalue(), 'Boo is fulfilled today\n')
    def test_generate_fragment_method_works_for_more_than_one_line(self):
        rule_dict = {'HowIsBoo': ['1 Boo is [Adjective] today'],'Adjective': ['1 fulfilled']}
        num_of_lines = 2
        start_variable = 'HowIsBoo'
        with contextlib.redirect_stdout(io.StringIO()) as output:
            run_program(rule_dict, num_of_lines, start_variable)
        self.assertEqual(output.getvalue(), 'Boo is fulfilled today\nBoo is fulfilled today\n')


    class TestRandomWithTestDoubles(unittest.TestCase):
        def test_rule_separates_options_and_weights_correctly(self):
            list_of_options = ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']
            rule = FakeRule(list_of_options)
            new_list = [['happy'], ['perfect'], ['relaxing'], ['fulfilled'], ['excited']]
            self.assertEqual(rule.list_of_options, new_list)

        def test_rule_calculates_total_weight_correctly(self):
            list_of_options = ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']
            rule = FakeRule(list_of_options)
            total_weight = 10
            self.assertEqual(rule.total_weight, total_weight)

        def test_rule_returns_weighted_list_correctly(self):
            list_of_options = ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']
            rule = FakeRule(list_of_options)
            weighted_list = [['happy'], ['happy'], ['happy'], ['perfect'], ['perfect'], ['perfect'],
                             ['relaxing'], ['fulfilled'], ['excited'], ['excited']]
            self.assertEqual(rule.pick_option(), weighted_list)

        def test_rule_picks_option_within_list_correctly(self):
            list_of_options = ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']
            rule = FakeRule(list_of_options)
            inside = rule.option in rule.list_of_options
            self.assertEqual(inside, True)

        def test_rule_test_double_returns_correct_option(self):
            list_of_options = ['3 happy', '3 perfect', '1 relaxing', '1 fulfilled', '2 excited']
            rule = FakeRule(list_of_options)
            self.assertEqual(rule.option, ['happy'])


    if __name__ == '__main__':
        unittest.main()