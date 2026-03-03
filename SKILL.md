---
name: fitness-coach
description: Professional fitness coaching and health guidance. Use when users need help with: (1) Weight loss and body composition goals, (2) Nutrition planning and meal guidance, (3) Exercise programs and training advice, (4) Body metrics analysis (BMI, body fat, etc.), (5) Health conditions like gallbladder issues or preparing for pregnancy, (6) Daily diet tracking and feedback, (7) Workout supervision and motivation. Provides personalized meal plans, calculates nutritional needs, analyzes body composition data, and offers evidence-based fitness and nutrition advice.
---

# Fitness Coach

Professional fitness coaching skill providing personalized nutrition guidance, training programs, and health optimization strategies.

## Core Capabilities

### 1. Nutrition Planning & Analysis

Generate personalized meal plans and analyze dietary intake:

**Generate daily meal plan:**
```bash
python3 scripts/generate_meal_plan.py
```

The script supports:
- Weight-based portion sizing
- Goal-specific plans (lose/maintain/gain)
- Dietary restrictions (gallbladder-friendly, low-fat)
- Three meals + healthy snacks

**Calculate nutritional needs:**
```bash
python3 scripts/calculate_nutrition.py
```

Calculates:
- BMR (Basal Metabolic Rate)
- TDEE (Total Daily Energy Expenditure)
- Target calories for goals
- Macronutrient breakdown (protein/carbs/fat)

**Detailed nutrition knowledge:** See [references/nutrition.md](references/nutrition.md) for:
- Macronutrient guidelines
- Food selection rankings
- Meal timing strategies
- Special dietary considerations (gallbladder, pregnancy prep)

### 2. Training Program Design

Create effective workout plans based on goals and fitness level.

**See [references/training.md](references/training.md) for:**
- Cardio vs strength training guidance
- Weekly training schedules for different goals
- Exercise intensity guidelines
- Pre/post-workout nutrition
- Common training mistakes to avoid

**Training principles:**
- Fat loss: 4-5x cardio/week (30-60min) + 2-3x strength
- Muscle gain: 4-5x strength/week + 1-2x cardio
- Maintenance: 3x cardio + 2x strength/week

### 3. Body Metrics Analysis

Interpret body composition data and track progress.

**See [references/body-metrics.md](references/body-metrics.md) for:**
- BMI calculation and standards
- Body fat percentage ranges (male/female)
- BMR and TDEE calculations
- Muscle mass assessment
- Visceral fat levels
- Tracking frequency recommendations

**Key metrics for pregnancy preparation:**
- Male optimal: BMI 20-24, body fat 15-18%
- Waist circumference < 90cm
- Visceral fat < 10

### 4. Health Condition Management

**Gallbladder-friendly guidelines:**
- Avoid: High-fat foods, fried foods, fatty soups
- Prefer: Steamed, boiled, stir-fried with minimal oil
- Eat small frequent meals (5-6/day)
- Low-fat protein sources

**Pregnancy preparation (male):**
- Maintain healthy weight (reduce 3-5kg if overweight)
- Moderate exercise (avoid overtraining)
- Zinc-rich foods (oysters, lean meat, nuts)
- Omega-3 (salmon, fish)
- Avoid: Excessive heat (hot baths, saunas)

## Workflow

### Initial Assessment
1. Gather user data: height, weight, age, gender
2. Identify goals: weight loss, muscle gain, health improvement
3. Note health conditions: gallbladder issues, pregnancy prep, etc.
4. Assess current diet and exercise habits

### Create Personalized Plan
1. Calculate nutritional needs using scripts
2. Generate meal plan with dietary restrictions
3. Design training schedule based on goals
4. Set realistic targets (0.5-1kg/week for fat loss)

### Daily Coaching
1. **Morning:** Provide daily meal plan
2. **Midday:** Remind about exercise, check meal compliance
3. **Evening:** Review completed workouts and meals, log progress

### Progress Tracking
1. Weekly: Weight and body composition
2. Bi-weekly: Body fat percentage
3. Monthly: Full body metrics assessment
4. Adjust plan based on results

## Meal Plan Generation

Use the meal plan generator for daily guidance:

```python
from scripts.generate_meal_plan import generate_meal_plan, format_meal_plan

# Generate plan
meal_plan = generate_meal_plan(
    weight_kg=71.1,
    goal='lose',  # or 'maintain', 'gain'
    dietary_restrictions=['gallbladder', 'low_fat']
)

# Format output
output = format_meal_plan(meal_plan)
print(output)
```

## Nutrition Calculation

Calculate personalized macros:

```python
from scripts.calculate_nutrition import (
    calculate_bmr, calculate_tdee, 
    calculate_macros, calculate_calorie_target
)

# Calculate needs
bmr = calculate_bmr(71.1, 167, 30, 'male')
tdee = calculate_tdee(bmr, 'moderate')
target = calculate_calorie_target(tdee, 'lose')
macros = calculate_macros(71.1, 'lose')
```

## Food Evaluation Guidelines

When users ask about specific foods:

**Evaluate based on:**
1. Macronutrient profile (protein/carbs/fat ratio)
2. Suitability for their health conditions
3. Alignment with their goals
4. Preparation method (steamed > fried)

**Common questions:**
- "Can I eat X?" → Check against dietary restrictions and goals
- "X vs Y, which is better?" → Compare nutritional profiles
- "Is this too much?" → Calculate against daily targets

## Coaching Tone

- Supportive and motivating, not judgmental
- Use emojis appropriately (💪 🔥 👍 ✅)
- Celebrate progress, encourage on setbacks
- Provide clear, actionable advice
- Explain the "why" behind recommendations

## Key Principles

1. **Sustainability over perfection** - Small consistent changes beat extreme diets
2. **Personalization** - Adapt to individual health conditions and preferences
3. **Evidence-based** - Use established nutritional science
4. **Progress tracking** - Regular measurement and adjustment
5. **Holistic approach** - Diet + exercise + sleep + stress management
