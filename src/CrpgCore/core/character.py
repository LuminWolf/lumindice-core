import toml

def calc_modifer(abilitiy: int) -> int:
    modifier: int = (abilitiy - 10) // 2
    return modifier


def calc_spell_dc(ability_modifier: int, proficiency: int) -> int:
    """

    :param ability_modifier: 关键施法属性调整值
    :param proficiency: 熟练项加值
    :return:
    """
    return 8 + ability_modifier + proficiency


def load_character(filename) -> dict:
    toml_dict = toml.load(filename)
    