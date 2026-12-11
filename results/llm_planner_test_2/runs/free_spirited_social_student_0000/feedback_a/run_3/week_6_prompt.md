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

# Calendar of week 6 (10 Aug - 16 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-08-10 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:49-19:49 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity

### Tuesday 2026-08-11 (planned busy time 11.3 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:40, 19:10-19:29, 21:10-21:26
Observed context: 12:00-14:00 psychological behavioural capability; 12:00-16:00 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity

### Wednesday 2026-08-12 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-13:30 social behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-19:30 suitable for outdoor; 18:30-21:30 social behavioural opportunity

### Thursday 2026-08-13 (planned busy time 11.3 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:00, 17:00-17:50, 21:10-21:26
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 14:30-19:00 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-21:30 physical behavioural opportunity; 20:00-21:30 social behavioural opportunity

### Friday 2026-08-14 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-20:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-19:30 suitable for outdoor; 19:30-20:00 raining or snowing

### Saturday 2026-08-15 (planned busy time 9.8 h)
Free windows: 06:00-07:49, 10:00-12:00, 13:58-14:11, 15:01-17:10, 17:30-17:40, 21:10-21:26, 21:36-21:50
Observed context: 12:00-13:30 social behavioural opportunity; 12:00-14:00 psychological behavioural capability; 15:30-21:30 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-18:30 suitable for outdoor; 18:30-19:00 raining or snowing; 18:30-21:30 social behavioural opportunity

### Sunday 2026-08-16 (planned busy time 10.3 h)
Free windows: 06:00-07:49, 07:59-12:15, 19:30-19:40, 21:10-21:26
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-16:00 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity; 19:30-21:00 raining or snowing

# Health tasks of week 6
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W6T01 | Ask One Person for Support 💬 | 20 min | 1 | MentalWellbeing | alongside |
| W6T02 | Block Distractions 📵 | 5 min | 1 | MentalWellbeing | alongside |
| W6T03 | Log Afternoon Caffeine ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W6T04 | Move in the Afternoon 🚶 | 15 min | 1 | MentalWellbeing | alongside |
| W6T05 | Plan a Coffee Chat ☕ | 30 min | 1 | MentalWellbeing | standalone |
| W6T06 | Play a Guided Meditation 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W6T07 | Schedule One Enjoyable Activity 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W6T08 | Set a Podcast Sleep Timer 🎙️ | 15 min | 1 | MentalWellbeing | alongside |
| W6T09 | Write Tomorrow's List ✍️ | 10 min | 1 | MentalWellbeing | alongside |
| W6T10 | Batch-Cook Healthy Meal 🍲 | 120 min | 2 | Nutrition | standalone |
| W6T11 | Eat Dinner Earlier 🗓️ | 15 min | 1 | Nutrition | alongside |
| W6T12 | Make a Calming Drink ☕ | 10 min | 1 | Nutrition | alongside |
| W6T13 | Share a Meal 🌮 | 30 min | 1 | Nutrition | standalone |
| W6T14 | Add Five Walk Minutes 🚶 | 15 min | 2 | PhysicalActivity | standalone |
| W6T15 | Clean Actively for 10 Minutes 🧹 | 10 min | 2 | PhysicalActivity | standalone |
| W6T16 | Clean Actively for 20 Minutes 🧹 | 20 min | 2 | PhysicalActivity | standalone |
| W6T17 | Do 20 Minutes of Cardio 💪 | 20 min | 2 | PhysicalActivity | standalone |
| W6T18 | Do 30 Minutes of Cardio 💪 | 30 min | 2 | PhysicalActivity | standalone |
| W6T19 | Make One Trip Car-Free 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W6T20 | Try Walk-Run Intervals 🏃 | 30 min | 2 | PhysicalActivity | standalone |
| W6T21 | Walk 4,000 to 6,000 Steps 🚶 | 60 min | 2 | PhysicalActivity | standalone |
| W6T22 | Walk 6,000 to 8,000 Steps 🚶 | 70 min | 2 | PhysicalActivity | standalone |
| W6T23 | Walk One Routine Route 🚶 | 25 min | 2 | PhysicalActivity | standalone |
| W6T24 | Message One New Contact 💬 | 30 min | 1 | Unknown | standalone |
| W6T25 | Write One Kind No ✍️ | 10 min | 1 | Unknown | standalone |
| W6T26 | Write One Meaningful Action ✍️ | 15 min | 1 | Unknown | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 5
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Plan Meals and Groceries 🗓️ | Sat 08 Aug 10:30 | 9.8 h | - | 16/20 | skipped 3x, replaced 1x |
| Batch-Cook Healthy Meal 🍲 | Sun 09 Aug 10:00 | 10.3 h | - | 12/20 | skipped 6x, replaced 2x |
| Walk 6,000 to 8,000 Steps 🚶 | Mon 03 Aug 12:10 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 14/20 | skipped 3x, replaced 3x |
| Do 30 Minutes of Cardio 💪 | Tue 04 Aug 12:10 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 4x |
| Plan a Low-Cost Outing 🗓️ | Tue 04 Aug 13:00 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 2x |
| Try Walk-Run Intervals 🏃 | Thu 06 Aug 12:10 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 3x |
| Schedule One Enjoyable Activity 🗓️ | Thu 06 Aug 13:00 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 2x |
| Make One Trip Car-Free 🚶 | Wed 05 Aug 12:10 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | replaced 2x |
| Clean Actively for 20 Minutes 🧹 | Sat 08 Aug 15:10 | 9.8 h | - | 17/20 | replaced 3x |
| Message One New Contact 💬 | Fri 07 Aug 12:10 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Write One Kind No ✍️ | Wed 05 Aug 13:00 | 11.7 h | physical behavioural opportunity | 19/20 | replaced 1x |
| Eat Dinner Earlier 🗓️ | Wed 05 Aug 17:40 | 11.7 h | habitual behaviour, physical behavioural opportunity, social behavioural opportunity, suitable for outdoor | 16/20 | replaced 2x, skipped 2x |
| Make a Calming Drink ☕ | Fri 07 Aug 19:40 | 11.7 h | social behavioural opportunity, suitable for outdoor | 19/20 | replaced 1x |
| Set a Podcast Sleep Timer 🎙️ | Mon 03 Aug 21:30 | 11.7 h | - | 19/20 | replaced 1x |

## Memory: completion rate of your placements so far (weeks 1-5)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 51 | 877 / 1020 | 86% |
| time of day | morning | 12 | 192 / 240 | 80% |
| day type | weekday | 53 | 910 / 1060 | 86% |
| day type | weekend | 13 | 213 / 260 | 82% |
| day load | heavy (>9 h) | 66 | 1123 / 1320 | 85% |
| intensity | intensity 1 | 46 | 788 / 920 | 86% |
| intensity | intensity 2 | 16 | 267 / 320 | 83% |
| intensity | intensity 3 | 4 | 68 / 80 | 85% |
| observed context at the planned time | psychological behavioural capability | 40 | 684 / 800 | 86% |
| observed context at the planned time | physical behavioural opportunity | 33 | 574 / 660 | 87% |
| observed context at the planned time | social behavioural opportunity | 18 | 301 / 360 | 84% |
| observed context at the planned time | suitable for outdoor | 4 | 66 / 80 | 82% |

## Your lessons from last week
Weekday lunch (12:10-13:30) stays reliable (about 85-90%), especially with physical opportunity plus psychological capability. Reflective writing and some walks or social tasks are skipped more (70-80%), so I give them lunch slots with good context. Spread about two daytime tasks per day, keep workouts on separate weekdays, put long cooking and chores on weekends, and attach evening habits to their natural moment.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\free_spirited_social_student_0000\feedback_a\run_3\week_6_plan.json`
