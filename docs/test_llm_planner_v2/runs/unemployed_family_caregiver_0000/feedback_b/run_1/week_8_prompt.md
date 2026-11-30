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
age 37, female, occupation: unemployed, has children, aims for about 0 workouts a week.

# Calendar of week 8 (24 Aug - 30 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-08-24 (planned busy time 12.2 h)
Free windows: 06:00-06:29, 06:39-06:55, 08:25-08:40, 11:10-12:21, 12:41-13:30, 15:00-15:10, 16:40-17:00, 18:34-18:50, 20:20-20:30, 21:40-21:50
Observed context: 07:41-10:41 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

### Tuesday 2026-08-25 (planned busy time 10.3 h)
Free windows: 06:00-06:29, 06:39-06:55, 08:25-09:55, 11:25-12:40, 13:10-13:30, 13:50-14:50, 19:40-20:00, 21:40-22:00
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-18:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-22:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Wednesday 2026-08-26 (planned busy time 12.2 h)
Free windows: 06:39-06:55, 10:30-11:20, 11:50-12:21, 13:20-14:00, 18:34-20:00, 21:40-22:00
Observed context: 09:01-11:01 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 habitual behaviour; 17:30-18:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-21:00 raining or snowing; 20:30-22:00 low physical opportunity to enact a behaviour

### Thursday 2026-08-27 (planned busy time 12.4 h)
Free windows: 06:39-06:55, 08:40-09:08, 11:08-12:21, 12:41-13:00, 14:30-14:40, 16:10-17:00, 18:34-19:10, 19:40-20:00, 21:40-22:00
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 17:30-19:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 17:30-19:30 suitable for outdoor; 20:30-22:00 low physical opportunity to enact a behaviour

### Friday 2026-08-28 (planned busy time 10.8 h)
Free windows: 06:00-06:29, 06:39-06:55, 08:25-09:55, 11:25-12:21, 18:34-21:00
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-15:00 physical behavioural opportunity; 17:30-18:30 social behavioural opportunity; 17:30-18:30 suitable for outdoor; 17:30-19:30 habitual behaviour; 18:30-20:00 raining or snowing; 19:30-22:00 low physical opportunity to enact a behaviour

### Saturday 2026-08-29 (planned busy time 10.2 h)
Free windows: 06:39-06:55, 08:30-08:50, 09:20-09:55, 11:25-12:21, 12:41-13:40, 14:10-15:00, 18:34-20:20, 20:50-21:30, 21:40-22:00
Observed context: 07:19-10:19 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 19:30-20:00 raining or snowing; 20:30-22:00 low physical opportunity to enact a behaviour

### Sunday 2026-08-30 (planned busy time 11.8 h)
Free windows: 06:39-06:55, 11:08-12:21, 12:41-13:10, 16:10-16:50, 17:20-18:04, 18:34-19:40, 21:10-21:30, 21:40-22:00
Observed context: 12:00-14:00 psychological behavioural capability; 12:00-15:00 physical behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-21:30 raining or snowing; 20:30-22:00 low physical opportunity to enact a behaviour

# Health tasks of week 8
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W8T01 | Ask One Person for Support 💬 | 20 min | 1 | MentalWellbeing | alongside |
| W8T02 | Block Distractions 📵 | 5 min | 1 | MentalWellbeing | alongside |
| W8T03 | Care for One Friendship 🫂 | 10 min | 1 | MentalWellbeing | standalone |
| W8T04 | Eat A Lighter Dinner 🍽️ | 15 min | 1 | MentalWellbeing | standalone |
| W8T05 | Log Afternoon Caffeine ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W8T06 | Message One New Contact 💬 | 30 min | 1 | MentalWellbeing | standalone |
| W8T07 | Move in the Afternoon 🚶 | 15 min | 2 | MentalWellbeing | alongside |
| W8T08 | Mute Non-Essential Notifications 🔕 | 5 min | 1 | MentalWellbeing | alongside |
| W8T09 | Plan a Coffee Chat ☕ | 30 min | 1 | MentalWellbeing | standalone |
| W8T10 | Plan Three Recharge Activities 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W8T11 | Play a Guided Meditation 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W8T12 | Play Calm Sleep Sounds 🎶 | 10 min | 1 | MentalWellbeing | alongside |
| W8T13 | Read Something Calm 📖 | 20 min | 1 | MentalWellbeing | standalone |
| W8T14 | Schedule a Short Rest Break 🗓️ | 10 min | 1 | MentalWellbeing | alongside |
| W8T15 | Schedule One Enjoyable Activity 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W8T16 | Schedule One Social Moment 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W8T17 | Set a Podcast Sleep Timer 🎙️ | 15 min | 1 | MentalWellbeing | alongside |
| W8T18 | Set a Repeatable Bedtime 😴 | 10 min | 1 | MentalWellbeing | alongside |
| W8T19 | Set Up a Calm Spot 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W8T20 | Start One Conversation 💬 | 10 min | 1 | MentalWellbeing | standalone |
| W8T21 | Step Outside for Fresh Air 🌬️ | 5 min | 1 | MentalWellbeing | alongside |
| W8T22 | Write About Stressors ⚡ | 15 min | 1 | MentalWellbeing | alongside |
| W8T23 | Write One Kind No ✍️ | 10 min | 1 | MentalWellbeing | standalone |
| W8T24 | Write One Meaningful Action ✍️ | 15 min | 1 | MentalWellbeing | standalone |
| W8T25 | Write Tomorrow's List ✍️ | 10 min | 1 | MentalWellbeing | alongside |
| W8T26 | Eat One Screen-Free Meal 😌 | 20 min | 1 | Nutrition | standalone |
| W8T27 | Plan Meals and Groceries 🗓️ | 60 min | 1 | Nutrition | standalone |
| W8T28 | Share a Meal 🌮 | 30 min | 1 | Nutrition | standalone |
| W8T29 | Swap A Meaty Meal for Legumes 🍲 | 30 min | 2 | Nutrition | standalone |
| W8T30 | Try a Different Fruit 🥝 | 30 min | 1 | Nutrition | standalone |
| W8T31 | Try a Veggie Recipe 🧑‍🍳 | 30 min | 2 | Nutrition | standalone |
| W8T32 | Write a Grocery List 🛒 | 30 min | 1 | Nutrition | standalone |
| W8T33 | Do 30 Minutes of Cardio 💪 | 30 min | 3 | PhysicalActivity | standalone |
| W8T34 | Do 45 Minutes of Cardio 💪 | 45 min | 3 | PhysicalActivity | standalone |
| W8T35 | Make One Trip Car-Free 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W8T36 | Walk Over 8,000 Steps 🚶 | 70 min | 2 | PhysicalActivity | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 7
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Do 30 Minutes of Cardio 💪 | Mon 17 Aug 07:30 | 11.3 h | - | 12/20 | skipped 8x |
| Write One Meaningful Action ✍️ | Mon 17 Aug 12:00 | 11.3 h | psychological behavioural capability | 18/20 | skipped 1x, replaced 1x |
| Play a Guided Meditation 🧘 | Mon 17 Aug 12:50 | 11.3 h | psychological behavioural capability | 17/20 | replaced 2x, skipped 1x |
| Move in the Afternoon 🚶 | Mon 17 Aug 14:00 | 11.3 h | - | 16/20 | replaced 2x, skipped 2x |
| Mute Non-Essential Notifications 🔕 | Mon 17 Aug 09:20 | 11.3 h | physical behavioural opportunity | 18/20 | replaced 1x, skipped 1x |
| Clean Actively for 30 Minutes 🧹 | Mon 17 Aug 08:30 | 11.3 h | - | 18/20 | skipped 2x |
| Walk 6,000 to 8,000 Steps 🚶 | Tue 18 Aug 08:50 | 10.2 h | - | 16/20 | skipped 2x, replaced 2x |
| Schedule One Enjoyable Activity 🗓️ | Tue 18 Aug 12:00 | 10.2 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | replaced 2x |
| Eat One Screen-Free Meal 😌 | Tue 18 Aug 12:50 | 10.2 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 2x |
| Log Afternoon Caffeine ☕ | Tue 18 Aug 14:00 | 10.2 h | - | 17/20 | skipped 2x, replaced 1x |
| Eat A Lighter Dinner 🍽️ | Tue 18 Aug 18:40 | 10.2 h | habitual behaviour, social behavioural opportunity | 17/20 | skipped 3x |
| Try Walk-Run Intervals 🏃 | Wed 19 Aug 09:10 | 12.5 h | physical behavioural opportunity | 16/20 | skipped 3x, replaced 1x |
| Schedule One Social Moment 🗓️ | Wed 19 Aug 12:00 | 12.5 h | psychological behavioural capability | 15/20 | skipped 3x, replaced 2x |
| Set Up a Calm Spot 🧘 | Wed 19 Aug 12:50 | 12.5 h | psychological behavioural capability | 18/20 | skipped 2x |
| Swap A Meaty Meal for Legumes 🍲 | Wed 19 Aug 18:40 | 12.5 h | habitual behaviour, suitable for outdoor | 18/20 | skipped 2x |
| Block Distractions 📵 | Wed 19 Aug 09:00 | 12.5 h | physical behavioural opportunity | 18/20 | skipped 2x |
| Do 45 Minutes of Cardio 💪 | Thu 20 Aug 11:10 | 12.2 h | - | 16/20 | skipped 3x, replaced 1x |
| Care for One Friendship 🫂 | Thu 20 Aug 12:00 | 12.2 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | replaced 2x, skipped 1x |
| Schedule a Short Rest Break 🗓️ | Thu 20 Aug 12:50 | 12.2 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 4x |
| Try a Veggie Recipe 🧑‍🍳 | Thu 20 Aug 18:40 | 12.2 h | habitual behaviour, low physical opportunity to enact a behaviour | 18/20 | replaced 1x, skipped 1x |
| Walk Over 8,000 Steps 🚶 | Fri 21 Aug 14:20 | 9.7 h | - | 17/20 | skipped 3x |
| Write a Grocery List 🛒 | Fri 21 Aug 10:50 | 9.7 h | - | 17/20 | skipped 3x |
| Read Something Calm 📖 | Fri 21 Aug 12:00 | 9.7 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Add One Personal Touch 🪴 | Fri 21 Aug 12:50 | 9.7 h | physical behavioural opportunity, psychological behavioural capability | 15/20 | skipped 5x |
| Ask One Person for Support 💬 | Fri 21 Aug 17:30 | 9.7 h | habitual behaviour, social behavioural opportunity, suitable for outdoor | 17/20 | skipped 3x |
| Make One Trip Car-Free 🚶 | Sat 22 Aug 09:10 | 11.5 h | physical behavioural opportunity | 17/20 | skipped 3x |
| Plan a Coffee Chat ☕ | Sat 22 Aug 12:50 | 11.5 h | psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Step Outside for Fresh Air 🌬️ | Sat 22 Aug 10:30 | 11.5 h | physical behavioural opportunity, suitable for outdoor | 18/20 | skipped 2x |
| Set a Podcast Sleep Timer 🎙️ | Sat 22 Aug 21:00 | 11.5 h | low physical opportunity to enact a behaviour | 15/20 | skipped 4x, replaced 1x |
| Walk Over 10,000 Steps 🚶 | Tue 18 Aug 20:00 | 10.2 h | - | 18/20 | skipped 2x |
| Try a Different Fruit 🥝 | Sun 23 Aug 11:20 | 12.3 h | - | 17/20 | skipped 2x, replaced 1x |
| Write Tomorrow's List ✍️ | Sun 23 Aug 14:00 | 12.3 h | - | 17/20 | skipped 3x |
| Set a Repeatable Bedtime 😴 | Sun 23 Aug 19:50 | 12.3 h | - | 18/20 | skipped 1x, replaced 1x |

## Memory: completion rate of your placements so far (weeks 1-7)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 58 | 993 / 1160 | 86% |
| time of day | morning | 40 | 682 / 800 | 85% |
| time of day | evening | 24 | 411 / 480 | 86% |
| day type | weekday | 99 | 1682 / 1980 | 85% |
| day type | weekend | 23 | 404 / 460 | 88% |
| day load | heavy (>9 h) | 122 | 2086 / 2440 | 85% |
| intensity | intensity 1 | 83 | 1433 / 1660 | 86% |
| intensity | intensity 2 | 29 | 482 / 580 | 83% |
| intensity | intensity 3 | 10 | 171 / 200 | 86% |
| observed context at the planned time | physical behavioural opportunity | 46 | 785 / 920 | 85% |
| observed context at the planned time | psychological behavioural capability | 41 | 699 / 820 | 85% |
| observed context at the planned time | habitual behaviour | 16 | 274 / 320 | 86% |
| observed context at the planned time | suitable for outdoor | 14 | 235 / 280 | 84% |
| observed context at the planned time | social behavioural opportunity | 11 | 186 / 220 | 85% |
| observed context at the planned time | low physical opportunity to enact a behaviour | 5 | 87 / 100 | 87% |
| observed context at the planned time | raining or snowing | 4 | 69 / 80 | 86% |

## Your lessons from last week
Completion stays about 86% across times, days, loads and intensities. Daytime and early-afternoon slots do well, including without context cues (Move in Afternoon, Cardio 20/20). Meal or habit-time evening slots are also good (18:40 walk 19/20). Weaker: outing planning, mid-morning walk scheduling (13/20), and some late-afternoon list writing (15/20). Differences are mostly noise. Spread exercise across days in daytime windows, tie meals to dinner time, and avoid rain for outdoor tasks.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\unemployed_family_caregiver_0000\feedback_b\run_1\week_8_plan.json`
