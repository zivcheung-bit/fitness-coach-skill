#!/usr/bin/env python3
"""
计算每日营养需求和热量目标
"""

def calculate_bmr(weight_kg, height_cm, age, gender='male'):
    """
    计算基础代谢率 (Harris-Benedict公式)
    
    Args:
        weight_kg: 体重(公斤)
        height_cm: 身高(厘米)
        age: 年龄
        gender: 性别 ('male' 或 'female')
    
    Returns:
        基础代谢率(kcal/天)
    """
    if gender == 'male':
        bmr = 66 + (13.7 * weight_kg) + (5 * height_cm) - (6.8 * age)
    else:
        bmr = 655 + (9.6 * weight_kg) + (1.8 * height_cm) - (4.7 * age)
    
    return round(bmr)


def calculate_tdee(bmr, activity_level):
    """
    计算每日总消耗 (TDEE)
    
    Args:
        bmr: 基础代谢率
        activity_level: 活动水平
            - 'sedentary': 久坐不动
            - 'light': 轻度活动 (每周1-3次)
            - 'moderate': 中度活动 (每周3-5次)
            - 'active': 高度活动 (每周6-7次)
            - 'very_active': 极高活动 (每天2次)
    
    Returns:
        每日总消耗(kcal/天)
    """
    activity_multipliers = {
        'sedentary': 1.2,
        'light': 1.375,
        'moderate': 1.55,
        'active': 1.725,
        'very_active': 1.9
    }
    
    multiplier = activity_multipliers.get(activity_level, 1.55)
    tdee = bmr * multiplier
    
    return round(tdee)


def calculate_macros(weight_kg, goal='maintain'):
    """
    计算三大营养素需求
    
    Args:
        weight_kg: 体重(公斤)
        goal: 目标
            - 'lose': 减脂
            - 'maintain': 维持
            - 'gain': 增肌
    
    Returns:
        dict: 蛋白质、碳水、脂肪克数
    """
    # 蛋白质 (g/kg体重)
    protein_ratios = {
        'lose': 2.0,      # 减脂期高蛋白
        'maintain': 1.6,  # 维持期
        'gain': 2.2       # 增肌期
    }
    
    # 碳水化合物 (g/kg体重)
    carb_ratios = {
        'lose': 2.5,      # 减脂期低碳水
        'maintain': 3.5,  # 维持期
        'gain': 5.0       # 增肌期高碳水
    }
    
    protein = round(weight_kg * protein_ratios.get(goal, 1.6))
    carbs = round(weight_kg * carb_ratios.get(goal, 3.5))
    
    # 脂肪根据总热量的25%计算
    # 1g蛋白质=4kcal, 1g碳水=4kcal, 1g脂肪=9kcal
    protein_cals = protein * 4
    carb_cals = carbs * 4
    total_from_protein_carbs = protein_cals + carb_cals
    
    # 脂肪占总热量25%
    fat_cals = total_from_protein_carbs * 0.33  # 25%/(1-25%)
    fat = round(fat_cals / 9)
    
    return {
        'protein_g': protein,
        'carbs_g': carbs,
        'fat_g': fat
    }


def calculate_calorie_target(tdee, goal='maintain'):
    """
    计算热量目标
    
    Args:
        tdee: 每日总消耗
        goal: 目标
            - 'lose': 减脂 (TDEE - 400)
            - 'maintain': 维持 (TDEE)
            - 'gain': 增肌 (TDEE + 300)
    
    Returns:
        目标热量(kcal/天)
    """
    adjustments = {
        'lose': -400,
        'maintain': 0,
        'gain': 300
    }
    
    adjustment = adjustments.get(goal, 0)
    target = tdee + adjustment
    
    return round(target)


def calculate_bmi(weight_kg, height_cm):
    """
    计算BMI
    
    Args:
        weight_kg: 体重(公斤)
        height_cm: 身高(厘米)
    
    Returns:
        BMI值
    """
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    
    return round(bmi, 1)


def get_bmi_category(bmi):
    """
    获取BMI分类
    
    Args:
        bmi: BMI值
    
    Returns:
        分类描述
    """
    if bmi < 18.5:
        return "偏瘦"
    elif bmi < 24:
        return "正常"
    elif bmi < 28:
        return "超重"
    else:
        return "肥胖"


def main():
    """
    示例使用
    """
    # 示例数据
    weight = 71.1
    height = 167
    age = 30
    gender = 'male'
    activity = 'moderate'
    goal = 'lose'
    
    # 计算
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = calculate_tdee(bmr, activity)
    target_calories = calculate_calorie_target(tdee, goal)
    macros = calculate_macros(weight, goal)
    bmi = calculate_bmi(weight, height)
    bmi_cat = get_bmi_category(bmi)
    
    # 输出
    print(f"=== 营养计算结果 ===")
    print(f"身高: {height}cm")
    print(f"体重: {weight}kg")
    print(f"BMI: {bmi} ({bmi_cat})")
    print(f"\n基础代谢率: {bmr} kcal/天")
    print(f"每日总消耗: {tdee} kcal/天")
    print(f"目标热量: {target_calories} kcal/天 (减脂)")
    print(f"\n每日营养素目标:")
    print(f"  蛋白质: {macros['protein_g']}g")
    print(f"  碳水化合物: {macros['carbs_g']}g")
    print(f"  脂肪: {macros['fat_g']}g")


if __name__ == '__main__':
    main()
