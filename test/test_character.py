import unittest

from core import character

class TestCharacter(unittest.TestCase):
    def setUp(self):
        default_character_filename = "../default/character_sheet.toml"

    def test_load_character(self):
        default_character = character.load_character(default_character_filename)

    def tearDown(self):
        print("测试结束...\n")

