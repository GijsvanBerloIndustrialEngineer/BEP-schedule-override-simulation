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
age 21, female, occupation: student, no children, aims for about 2 workouts a week.

# Calendar of week 7 (17 Aug - 23 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-08-17 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-20:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-22:00 raining or snowing

### Tuesday 2026-08-18 (planned busy time 11.8 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:10, 17:40-17:50, 19:39-19:50
Observed context: 12:00-14:00 psychological behavioural capability; 12:00-16:30 social behavioural opportunity; 15:30-21:30 physical behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-19:00 social behavioural opportunity; 17:30-19:30 suitable for outdoor; 19:30-20:30 raining or snowing

### Wednesday 2026-08-19 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-10:30 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 12:00-13:30 social behavioural opportunity; 12:00-14:00 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-19:30 suitable for outdoor; 18:30-21:30 social behavioural opportunity; 19:30-20:00 raining or snowing

### Thursday 2026-08-20 (planned busy time 11.8 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:10, 17:40-17:50, 19:39-19:50
Observed context: 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-20:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-19:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 19:30-20:30 raining or snowing

### Friday 2026-08-21 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-14:00 physical behavioural opportunity; 12:00-13:30 social behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:49-19:49 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity

### Saturday 2026-08-22 (planned busy time 9.8 h)
Free windows: 06:00-07:49, 10:00-12:00, 13:58-14:11, 15:01-17:10, 17:30-17:40, 21:10-21:26, 21:36-21:50
Observed context: 12:00-13:30 social behavioural opportunity; 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 15:30-21:30 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 18:30-21:30 social behavioural opportunity

### Sunday 2026-08-23 (planned busy time 10.5 h)
Free windows: 06:00-07:49, 07:59-12:15, 19:30-19:40
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-13:30 social behavioural opportunity; 12:00-14:00 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 18:30-19:30 raining or snowing; 18:30-21:30 social behavioural opportunity

# Health tasks of week 7
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W7T01 | Add One Personal Touch 🪴 | 15 min | 1 | MentalWellbeing | standalone |
| W7T02 | Ask One Person for Support 💬 | 20 min | 1 | MentalWellbeing | alongside |
| W7T03 | Block Distractions 📵 | 5 min | 1 | MentalWellbeing | alongside |
| W7T04 | Care for One Friendship 🫂 | 10 min | 1 | MentalWellbeing | standalone |
| W7T05 | Eat A Lighter Dinner 🍽️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T06 | Eat Dinner Earlier 🗓️ | 15 min | 1 | MentalWellbeing | alongside |
| W7T07 | Log Afternoon Caffeine ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W7T08 | Make a Calming Drink ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W7T09 | Message One New Contact 💬 | 30 min | 1 | MentalWellbeing | standalone |
| W7T10 | Move in the Afternoon 🚶 | 15 min | 1 | MentalWellbeing | alongside |
| W7T11 | Plan a Low-Cost Outing 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T12 | Plan Three Recharge Activities 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T13 | Play a Guided Meditation 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W7T14 | Play Calm Sleep Sounds 🎶 | 10 min | 1 | MentalWellbeing | alongside |
| W7T15 | Read Something Calm 📖 | 20 min | 1 | MentalWellbeing | standalone |
| W7T16 | Schedule a Short Rest Break 🗓️ | 10 min | 1 | MentalWellbeing | alongside |
| W7T17 | Schedule One Enjoyable Activity 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T18 | Set a Podcast Sleep Timer 🎙️ | 15 min | 1 | MentalWellbeing | alongside |
| W7T19 | Set a Repeatable Bedtime 😴 | 10 min | 1 | MentalWellbeing | alongside |
| W7T20 | Set Up a Calm Spot 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W7T21 | Step Outside for Fresh Air 🌬️ | 5 min | 1 | MentalWellbeing | alongside |
| W7T22 | Write One Meaningful Action ✍️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T23 | Write Tomorrow's List ✍️ | 10 min | 1 | MentalWellbeing | alongside |
| W7T24 | Batch-Cook Healthy Meal 🍲 | 120 min | 2 | Nutrition | standalone |
| W7T25 | Eat One Screen-Free Meal 😌 | 20 min | 1 | Nutrition | standalone |
| W7T26 | Swap A Meaty Meal for Legumes 🍲 | 30 min | 2 | Nutrition | standalone |
| W7T27 | Try a Different Fruit 🥝 | 30 min | 1 | Nutrition | standalone |
| W7T28 | Try a Veggie Recipe 🧑‍🍳 | 30 min | 2 | Nutrition | standalone |
| W7T29 | Write a Grocery List 🛒 | 30 min | 1 | Nutrition | standalone |
| W7T30 | Do 30 Minutes of Cardio 💪 | 30 min | 3 | PhysicalActivity | standalone |
| W7T31 | Do 45 Minutes of Cardio 💪 | 45 min | 4 | PhysicalActivity | standalone |
| W7T32 | Make One Trip Car-Free 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W7T33 | Walk Over 10,000 Steps 🚶 | 85 min | 3 | PhysicalActivity | standalone |
| W7T34 | Walk Over 8,000 Steps 🚶 | 70 min | 3 | PhysicalActivity | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 6
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Ask One Person for Support 💬 | Wed 12 Aug 13:20 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 19/20 | skipped 1x |
| Block Distractions 📵 | Tue 11 Aug 12:00 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 15/20 | skipped 3x, replaced 2x |
| Log Afternoon Caffeine ☕ | Fri 14 Aug 13:30 | 11.7 h | psychological behavioural capability | 15/20 | skipped 4x, replaced 1x |
| Move in the Afternoon 🚶 | Thu 13 Aug 13:20 | 11.3 h | physical behavioural opportunity | 18/20 | replaced 2x |
| Plan a Coffee Chat ☕ | Thu 13 Aug 14:30 | 11.3 h | social behavioural opportunity | 16/20 | skipped 4x |
| Play a Guided Meditation 🧘 | Tue 11 Aug 14:00 | 11.3 h | physical behavioural opportunity | 18/20 | skipped 1x, replaced 1x |
| Schedule One Enjoyable Activity 🗓️ | Mon 10 Aug 14:40 | 11.7 h | - | 19/20 | replaced 1x |
| Set a Podcast Sleep Timer 🎙️ | Tue 11 Aug 13:00 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Write Tomorrow's List ✍️ | Fri 14 Aug 14:30 | 11.7 h | - | 16/20 | skipped 3x, replaced 1x |
| Batch-Cook Healthy Meal 🍲 | Sun 16 Aug 10:10 | 10.3 h | - | 15/20 | skipped 4x, replaced 1x |
| Eat Dinner Earlier 🗓️ | Wed 12 Aug 17:30 | 11.7 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 20/20 | - |
| Make a Calming Drink ☕ | Mon 10 Aug 13:00 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | replaced 3x, skipped 1x |
| Share a Meal 🌮 | Wed 12 Aug 12:10 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 17/20 | skipped 3x |
| Add Five Walk Minutes 🚶 | Fri 14 Aug 13:10 | 11.7 h | psychological behavioural capability | 18/20 | replaced 2x |
| Clean Actively for 10 Minutes 🧹 | Mon 10 Aug 13:20 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | replaced 1x |
| Clean Actively for 20 Minutes 🧹 | Tue 11 Aug 13:10 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | replaced 1x, skipped 1x |
| Do 20 Minutes of Cardio 💪 | Fri 14 Aug 12:10 | 11.7 h | psychological behavioural capability | 19/20 | replaced 1x |
| Do 30 Minutes of Cardio 💪 | Thu 13 Aug 12:10 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Make One Trip Car-Free 🚶 | Thu 13 Aug 12:50 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 2x |
| Try Walk-Run Intervals 🏃 | Wed 12 Aug 12:50 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 17/20 | skipped 2x, replaced 1x |
| Walk 4,000 to 6,000 Steps 🚶 | Tue 11 Aug 12:10 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 15/20 | skipped 5x |
| Walk 6,000 to 8,000 Steps 🚶 | Mon 10 Aug 12:10 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 12/20 | skipped 5x, replaced 3x |
| Walk One Routine Route 🚶 | Fri 14 Aug 12:40 | 11.7 h | psychological behavioural capability | 18/20 | skipped 1x, replaced 1x |
| Message One New Contact 💬 | Mon 10 Aug 14:00 | 11.7 h | - | 18/20 | replaced 2x |
| Write One Kind No ✍️ | Fri 14 Aug 14:00 | 11.7 h | - | 20/20 | - |
| Write One Meaningful Action ✍️ | Wed 12 Aug 14:00 | 11.7 h | - | 18/20 | skipped 2x |

## Memory: completion rate of your placements so far (weeks 1-6)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 76 | 1324 / 1520 | 87% |
| time of day | morning | 14 | 216 / 280 | 77% |
| day type | weekday | 79 | 1379 / 1580 | 87% |
| day type | weekend | 13 | 199 / 260 | 77% |
| day load | heavy (>9 h) | 92 | 1578 / 1840 | 86% |
| intensity | intensity 1 | 61 | 1057 / 1220 | 87% |
| intensity | intensity 2 | 27 | 450 / 540 | 83% |
| intensity | intensity 3 | 4 | 71 / 80 | 89% |
| observed context at the planned time | psychological behavioural capability | 50 | 866 / 1000 | 87% |
| observed context at the planned time | physical behavioural opportunity | 41 | 705 / 820 | 86% |
| observed context at the planned time | social behavioural opportunity | 18 | 311 / 360 | 86% |
| observed context at the planned time | suitable for outdoor | 3 | 55 / 60 | 92% |

## Your lessons from last week
Weekday midday (12:10-13:30) is highly reliable (about 80-95% in week 5), including cardio and cleaning, so active tasks go there, spread across all five weekdays. Early afternoon works well for short planning and writing tasks (about 90-95%). Long walks and planning at lunch are sometimes skipped or replaced (about 75-80%). Weekends are weaker; only the 120-minute batch cook goes there (Sunday late morning, 75%). Social tasks are placed in social windows. Dinner tasks at 17:30 work well (90%).

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\free_spirited_social_student_0000\feedback_a\run_1\week_7_plan.json`
