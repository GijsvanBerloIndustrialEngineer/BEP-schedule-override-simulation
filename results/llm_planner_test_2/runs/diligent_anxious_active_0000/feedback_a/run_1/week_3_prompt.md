# Role
You are the scheduling engine of a personal healthy-lifestyle app. Each week you place the
person's new health tasks into their existing calendar.

# Goal
Maximise the number of health tasks the person **actually carries out**. A task that is
placed but then skipped, postponed or replaced by something else counts as a failure.
Think about when this person is most likely to follow through, not only about where a
task fits.

# Hard rules
1. Place every task of this week exactly once, on one of the seven days listed below.
2. Start times on a 10-minute grid (HH:00, HH:10, ... HH:50); the whole task between 06:00 and 22:00.
3. A task marked `standalone` must lie entirely inside one of the free windows of that day and
   must not overlap your other standalone placements.
4. A task marked `alongside` can run at the same time as other activities (for example drinking
   water during work); it may overlap busy time, but must still lie between 06:00 and 22:00.

# Output
Write **only** a JSON file to the output path given at the end, with exactly this structure:
```json
{"placements": [{"task": "W1T01", "date": "2026-07-06", "start": "07:30"}],
 "lessons": "max 120 words: what you have learned or assume about when this person follows through"}
```
Do not write anything else to that file.

# Person
age 31, female, occupation: fulltime, no children, aims for about 5 workouts a week.

# Calendar of week 3 (20 Jul - 26 Jul 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-07-20 (planned busy time 12.0 h)
Free windows: 07:00-07:50, 12:30-13:09, 18:00-18:50, 19:55-20:10, 20:20-20:54, 21:14-21:42
Observed context: 06:30-07:00 intention to enact a behaviour; 06:30-08:30 physical behavioural opportunity; 06:49-07:51 social behavioural opportunity; 08:09-10:41 social behavioural opportunity; 12:00-12:05 disposition to attend to one s goals; 12:00-12:15 low self efficacy; 12:41-15:41 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-18:30 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-21:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Tuesday 2026-07-21 (planned busy time 13.5 h)
Free windows: 06:20-06:50, 07:40-08:16, 19:00-19:15, 20:30-20:54, 21:14-21:42
Observed context: 06:30-07:30 social behavioural opportunity; 06:30-08:17 psychological behavioural capability; 07:11-07:31 intention to enact a behaviour; 07:51-10:51 social behavioural opportunity; 11:00-12:00 social behavioural opportunity; 12:00-12:15 low self efficacy; 12:00-16:00 physical behavioural opportunity; 12:41-14:41 psychological behavioural capability; 17:30-18:30 suitable for outdoor; 17:30-19:00 habitual behaviour; 17:30-21:30 physical behavioural opportunity; 18:30-20:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Wednesday 2026-07-22 (planned busy time 13.2 h)
Free windows: 06:00-06:50, 12:40-13:09, 17:43-18:20, 19:55-20:20, 21:30-21:42
Observed context: 06:30-06:50 intention to enact a behaviour; 06:30-08:30 physical behavioural opportunity; 07:09-11:41 social behavioural opportunity; 12:00-12:10 disposition to attend to one s goals; 12:00-12:30 low self efficacy; 12:41-14:41 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-18:30 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-19:30 suitable for outdoor

### Thursday 2026-07-23 (planned busy time 13.5 h)
Free windows: 06:20-06:50, 07:40-08:16, 19:00-19:15, 20:30-20:54, 21:14-21:42
Observed context: 06:30-07:30 social behavioural opportunity; 07:11-07:41 intention to enact a behaviour; 09:51-10:51 social behavioural opportunity; 11:00-12:00 social behavioural opportunity; 12:00-12:15 low self efficacy; 12:41-14:41 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 19:30-20:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Friday 2026-07-24 (planned busy time 11.9 h)
Free windows: 06:00-06:40, 07:00-07:40, 10:46-11:00, 17:24-17:40, 18:10-18:40, 19:55-20:54, 21:14-21:42
Observed context: 06:30-07:00 intention to enact a behaviour; 06:30-11:09 social behavioural opportunity; 12:00-12:10 disposition to attend to one s goals; 12:00-12:15 low self efficacy; 12:00-14:00 physical behavioural opportunity; 12:41-15:41 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-19:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-19:30 suitable for outdoor

### Saturday 2026-07-25 (planned busy time 11.0 h)
Free windows: 06:00-06:50, 07:00-11:12, 12:42-13:09, 18:10-18:21
Observed context: 06:30-07:00 intention to enact a behaviour; 12:00-12:05 disposition to attend to one s goals; 12:00-12:30 low self efficacy; 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-17:50 intention not to enact a behaviour; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 17:30-20:30 social behavioural opportunity; 17:30-21:30 physical behavioural opportunity; 19:30-21:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Sunday 2026-07-26 (planned busy time 7.8 h)
Free windows: 06:00-06:50, 07:00-09:04, 10:54-13:09, 13:39-15:30, 19:30-19:50, 20:10-20:50, 21:10-21:20
Observed context: 06:30-06:50 intention to enact a behaviour; 12:00-12:05 disposition to attend to one s goals; 12:00-12:30 low self efficacy; 12:00-15:00 psychological behavioural capability; 17:30-18:30 habitual behaviour; 17:30-20:30 social behavioural opportunity; 17:30-21:30 physical behavioural opportunity

# Health tasks of week 3
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W3T01 | Log Afternoon Caffeine ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W3T02 | Move in the Afternoon 🚶 | 15 min | 1 | MentalWellbeing | alongside |
| W3T03 | Plan Three Recharge Activities 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W3T04 | Play a Guided Meditation 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W3T05 | Read Something Calm 📖 | 20 min | 1 | MentalWellbeing | standalone |
| W3T06 | Schedule One Social Moment 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W3T07 | Set a Repeatable Bedtime 😴 | 10 min | 1 | MentalWellbeing | alongside |
| W3T08 | Write One Difficult Thought ✍️ | 15 min | 1 | MentalWellbeing | alongside |
| W3T09 | Write One Meaningful Action ✍️ | 15 min | 1 | MentalWellbeing | standalone |
| W3T10 | Write Tomorrow's List ✍️ | 10 min | 1 | MentalWellbeing | alongside |
| W3T11 | Eat One Screen-Free Meal 😌 | 20 min | 1 | Nutrition | standalone |
| W3T12 | Do 15 Minutes of Cardio 💪 | 15 min | 3 | PhysicalActivity | standalone |
| W3T13 | Log Run Wins 🏅 | 5 min | 1 | PhysicalActivity | alongside |
| W3T14 | Tidy Up for 5 Minutes 🧹 | 5 min | 1 | PhysicalActivity | standalone |
| W3T15 | Walk Somewhere Nearby 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W3T16 | Write a Backup Plan 🗓️ | 5 min | 1 | PhysicalActivity | standalone |
| W3T17 | Plan a Coffee Chat ☕ | 30 min | 1 | Unknown | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 2
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Care for One Friendship 🫂 | Mon 13 Jul 20:20 | 12.0 h | suitable for outdoor | 18/20 | skipped 2x |
| Eat A Lighter Dinner 🍽️ | Wed 15 Jul 17:50 | 13.2 h | habitual behaviour, physical behavioural opportunity | 19/20 | skipped 1x |
| Get Morning Light ☀️ | Tue 14 Jul 07:00 | 13.5 h | psychological behavioural capability, social behavioural opportunity | 17/20 | skipped 2x, replaced 1x |
| Schedule a Short Rest Break 🗓️ | Thu 16 Jul 17:30 | 13.5 h | habitual behaviour, intention not to enact a behaviour | 19/20 | replaced 1x |
| Step Outside for Fresh Air 🌬️ | Fri 17 Jul 17:30 | 11.9 h | habitual behaviour, intention not to enact a behaviour, physical behavioural opportunity | 17/20 | replaced 2x, skipped 1x |
| Write About Stressors ⚡ | Sun 19 Jul 17:30 | 7.8 h | habitual behaviour, intention not to enact a behaviour, physical behavioural opportunity, social behavioural opportunity, suitable for outdoor | 20/20 | - |
| Write Control Table ✍️ | Sat 18 Jul 17:30 | 11.0 h | habitual behaviour, intention not to enact a behaviour, physical behavioural opportunity, social behavioural opportunity, suitable for outdoor | 19/20 | skipped 1x |
| Log Veggie Servings 📒 | Tue 14 Jul 18:00 | 13.5 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 18/20 | skipped 2x |
| Swap A Meaty Meal for Legumes 🍲 | Sun 19 Jul 18:40 | 7.8 h | physical behavioural opportunity, raining or snowing, social behavioural opportunity | 18/20 | skipped 1x, replaced 1x |
| Tea Time ☕ | Wed 15 Jul 18:30 | 13.2 h | habitual behaviour, physical behavioural opportunity | 18/20 | replaced 2x |
| Write a Grocery List 🛒 | Sat 18 Jul 09:00 | 11.0 h | - | 16/20 | replaced 3x, skipped 1x |
| Add Five Walk Minutes 🚶 | Mon 13 Jul 18:00 | 12.0 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 18/20 | skipped 1x, replaced 1x |
| Log How Movement Felt ✍️ | Mon 13 Jul 18:20 | 12.0 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 20/20 | - |
| Prepare Your Workout Clothes 👟 | Mon 13 Jul 06:30 | 12.0 h | intention to enact a behaviour, physical behavioural opportunity | 17/20 | skipped 2x, replaced 1x |

## Memory: completion rate of your placements so far (weeks 1-2)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | evening | 16 | 299 / 320 | 93% |
| time of day | morning | 7 | 117 / 140 | 84% |
| day type | weekday | 18 | 326 / 360 | 91% |
| day type | weekend | 6 | 107 / 120 | 89% |
| day load | heavy (>9 h) | 21 | 377 / 420 | 90% |
| day load | medium (6-9 h) | 3 | 56 / 60 | 93% |
| intensity | intensity 1 | 16 | 288 / 320 | 90% |
| intensity | intensity 2 | 7 | 127 / 140 | 91% |
| observed context at the planned time | physical behavioural opportunity | 18 | 331 / 360 | 92% |
| observed context at the planned time | habitual behaviour | 13 | 243 / 260 | 93% |
| observed context at the planned time | suitable for outdoor | 11 | 208 / 220 | 95% |
| observed context at the planned time | social behavioural opportunity | 6 | 108 / 120 | 90% |
| observed context at the planned time | intention not to enact a behaviour | 4 | 75 / 80 | 94% |
| observed context at the planned time | psychological behavioural capability | 3 | 51 / 60 | 85% |

## Your lessons from last week
She follows through best in the 17:30-19:00 habitual evening window (95% evening vs 84% morning), especially when outdoor-suitable, and at the 06:30 intention window. Midday shows low self-efficacy, and late evening (21:30+) and rain are poor. Walks go in dry early evenings, longer tasks on weekend mornings or Sunday evening, and light alongside tasks are attached to the habitual evening window.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\diligent_anxious_active_0000\feedback_a\run_1\week_3_plan.json`
