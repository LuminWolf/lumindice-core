import unittest

from core import character

class TestCharacter(unittest.TestCase):
    def setUp(self):
        default_character_filename = "../default/character_sheet.toml"
        print("测试开始...\n")

    def test_load_character(self):
        default_character = character.calc_modifer(10)
        print(default_character)

    def tearDown(self):
        print("测试结束...\n")

