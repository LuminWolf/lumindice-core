import unittest

from core import combat


class TestCombat(unittest.TestCase):
    def setUp(self):
        ability_modifier = 0  # 关键施法属性调整值
        proficiency = 2  # 熟练项加值
        self.spell_dc = 8 + ability_modifier + proficiency

    def tearDown(self):
        print("测试结束...\n")

    def test_calc_initiative(self):
        initiative = combat.calc_initiative(2)
        print(initiative)

    def test_fireball(self):
        # 火球术
        sav = combat.saving(self.spell_dc)
        print(combat.spell_damage(8, 6, sav))


if __name__ == '__main__':
    unittest.main()
