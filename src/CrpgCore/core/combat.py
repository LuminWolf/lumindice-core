from .dice import roll, d20


_crit = 2


def attak(ac: int, modifier: int, advantage: int=0) -> int:
    """
    攻击检定\n
    0 = 失败 1 = 成功 2 = 重击
    :param advantage: 0=没有优势 1=优势 2=劣势
    :param modifier: 关键属性调整值
    :param ac: 护甲等级
    :return:
    """
    # d20
    point = d20(advantage)
    # 大成功
    if point == 20:
        return _crit
    elif point == 1:
        return 0
    # 调整值
    point += modifier
    # AC对比
    if point >= ac:
        return 1
    else:
        return 0


def damage(number, sides, modifier, critical: int) -> int:
    """
    伤害骰

    :param number:
    :param sides:
    :param modifier:
    :param critical: 是否重击
    :return:
    """
    if critical == _crit:
        point = roll(number * 2, sides)
    elif critical == 0:
        point = 0
    else:
        point = roll(number, sides)
    return point + modifier


def saving(dc, modifier=0, advantage=0) -> int:
    """
    豁免检定

    0 = 失败 1 = 成功
    :param advantage: 1 优势 2 劣势
    :param dc: 难度等级
    :param modifier: 豁免属性调整值
    :return:
    """
    base_point = d20(advantage)
    if base_point + modifier >= dc:
        return 1
    else:
        return 0



def spell_damage(number, sides, saving_flag=0) -> int:
    base_damage = roll(number, sides)
    point = 0
    if saving_flag == 1:
        point = base_damage // 2
    elif saving_flag == 0:
        point = base_damage
    return point


def check_ability(modifier: int, proficiency: int, dc: int) -> int:
    """

    :param modifier: 属性调整值
    :param proficiency: 熟练加值
    :param dc: 难度等级
    :return: 0: 失败 1: 成功
    """
    point = d20()
    point += modifier + proficiency
    if point >= dc:
        return 1
    else:
        return 0


def calc_initiative(modifier=0, proficiency=0)->int:
    """

    :param modifier: 先攻加值
    :param proficiency: 熟练加值
    :return:
    """
    # 敏捷检定
    point = d20()
    point += modifier + proficiency
    return point
