#!/usr/bin/env python3
"""
生成个性化饮食计划
"""

import json
from datetime import datetime


def generate_meal_plan(weight_kg, goal='lose', dietary_restrictions=None):
    """
    生成一日三餐计划
    
    Args:
        weight_kg: 体重(公斤)
        goal: 目标 ('lose', 'maintain', 'gain')
        dietary_restrictions: 饮食限制列表 (如 ['gallbladder', 'low_fat'])
    
    Returns:
        dict: 三餐计划
    """
    if dietary_restrictions is None:
        dietary_restrictions = []
    
    # 根据目标调整份量
    portion_multipliers = {
        'lose': 0.8,
        'maintain': 1.0,
        'gain': 1.2
    }
    multiplier = portion_multipliers.get(goal, 1.0)
    
    # 基础餐单
    meal_plan = {
        'breakfast': [],
        'lunch': [],
        'dinner': [],
        'snacks': []
    }
    
    # 早餐选项
    breakfast_options = [
        {
            'name': '燕麦粥套餐',
            'items': ['燕麦粥一碗', '水煮蛋2个', '低脂牛奶一杯'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '全麦面包套餐',
            'items': ['全麦面包2片', '水煮蛋2个', '豆浆一杯'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '番薯套餐',
            'items': ['蒸番薯一个', '水煮蛋2个', '无糖酸奶一杯'],
            'suitable_for': ['gallbladder', 'low_fat']
        }
    ]
    
    # 午餐选项
    lunch_options = [
        {
            'name': '鸡胸肉套餐',
            'items': ['清炒西兰花', '水煮鸡胸肉100g', '米饭小半碗'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '清蒸鱼套餐',
            'items': ['清炒白菜', '清蒸鱼150g', '米饭小半碗'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '虾仁套餐',
            'items': ['清炒青菜', '水煮虾仁150g', '番薯一小个'],
            'suitable_for': ['gallbladder', 'low_fat']
        }
    ]
    
    # 晚餐选项
    dinner_options = [
        {
            'name': '豆腐套餐',
            'items': ['番茄炒蛋', '凉拌黄瓜', '豆腐汤', '米饭小半碗或不吃'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '鸡胸肉套餐',
            'items': ['清炒菠菜', '水煮鸡胸肉80g', '燕麦粥小碗'],
            'suitable_for': ['gallbladder', 'low_fat']
        },
        {
            'name': '鱼肉套餐',
            'items': ['清炒西兰花', '清蒸鱼100g', '不吃主食'],
            'suitable_for': ['gallbladder', 'low_fat']
        }
    ]
    
    # 零食选项
    snack_options = [
        {'name': '水煮蛋1个', 'suitable_for': ['gallbladder', 'low_fat']},
        {'name': '无糖酸奶一杯', 'suitable_for': ['gallbladder', 'low_fat']},
        {'name': '苹果半个', 'suitable_for': ['gallbladder', 'low_fat']},
        {'name': '黄瓜一根', 'suitable_for': ['gallbladder', 'low_fat']},
        {'name': '坚果10颗', 'suitable_for': ['low_fat']}
    ]
    
    # 根据饮食限制筛选
    def is_suitable(option):
        if not dietary_restrictions:
            return True
        return any(restriction in option.get('suitable_for', []) 
                  for restriction in dietary_restrictions)
    
    # 选择餐单
    import random
    
    suitable_breakfast = [opt for opt in breakfast_options if is_suitable(opt)]
    suitable_lunch = [opt for opt in lunch_options if is_suitable(opt)]
    suitable_dinner = [opt for opt in dinner_options if is_suitable(opt)]
    suitable_snacks = [opt for opt in snack_options if is_suitable(opt)]
    
    if suitable_breakfast:
        meal_plan['breakfast'] = random.choice(suitable_breakfast)['items']
    if suitable_lunch:
        meal_plan['lunch'] = random.choice(suitable_lunch)['items']
    if suitable_dinner:
        meal_plan['dinner'] = random.choice(suitable_dinner)['items']
    if suitable_snacks:
        meal_plan['snacks'] = [random.choice(suitable_snacks)['name'] 
                               for _ in range(2)]
    
    return meal_plan


def format_meal_plan(meal_plan, date=None):
    """
    格式化输出餐单
    
    Args:
        meal_plan: 餐单字典
        date: 日期字符串
    
    Returns:
        格式化的字符串
    """
    if date is None:
        date = datetime.now().strftime('%Y-%m-%d')
    
    output = f"📅 {date} 饮食计划\n\n"
    
    output += "🌅 早餐:\n"
    for item in meal_plan['breakfast']:
        output += f"  - {item}\n"
    
    output += "\n🌞 午餐:\n"
    for item in meal_plan['lunch']:
        output += f"  - {item}\n"
    
    output += "\n🌙 晚餐:\n"
    for item in meal_plan['dinner']:
        output += f"  - {item}\n"
    
    if meal_plan['snacks']:
        output += "\n🍎 零食(如饿了可选):\n"
        for item in meal_plan['snacks']:
            output += f"  - {item}\n"
    
    output += "\n💡 提醒:\n"
    output += "  - 少油清淡,七分饱\n"
    output += "  - 多喝水(2000ml+)\n"
    output += "  - 运动后补充蛋白质\n"
    
    return output


def main():
    """
    示例使用
    """
    # 生成餐单
    meal_plan = generate_meal_plan(
        weight_kg=71.1,
        goal='lose',
        dietary_restrictions=['gallbladder', 'low_fat']
    )
    
    # 格式化输出
    output = format_meal_plan(meal_plan)
    print(output)


if __name__ == '__main__':
    main()
