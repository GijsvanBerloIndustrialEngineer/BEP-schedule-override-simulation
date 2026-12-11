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
| Walk 6,000 to 8,000 Steps 🚶 | Tue 18 Aug 08:40 | 10.2 h | - | 17/20 | replaced 2x, skipped 1x |
| Do 30 Minutes of Cardio 💪 | Mon 17 Aug 18:40 | 11.3 h | habitual behaviour, suitable for outdoor | 20/20 | - |
| Do 45 Minutes of Cardio 💪 | Wed 19 Aug 18:40 | 12.5 h | habitual behaviour, suitable for outdoor | 18/20 | skipped 2x |
| Try Walk-Run Intervals 🏃 | Thu 20 Aug 18:40 | 12.2 h | habitual behaviour, low physical opportunity to enact a behaviour | 20/20 | - |
| Walk Over 8,000 Steps 🚶 | Fri 21 Aug 10:40 | 9.7 h | - | 16/20 | skipped 3x, replaced 1x |
| Walk Over 10,000 Steps 🚶 | Mon 17 Aug 07:50 | 11.3 h | - | 19/20 | skipped 1x |
| Make One Trip Car-Free 🚶 | Sat 22 Aug 09:00 | 11.5 h | physical behavioural opportunity | 17/20 | skipped 3x |
| Clean Actively for 30 Minutes 🧹 | Fri 21 Aug 14:20 | 9.7 h | - | 14/20 | skipped 5x, replaced 1x |
| Plan a Coffee Chat ☕ | Tue 18 Aug 12:50 | 10.2 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Try a Veggie Recipe 🧑‍🍳 | Fri 21 Aug 18:40 | 9.7 h | social behavioural opportunity | 12/20 | skipped 6x, replaced 2x |
| Swap A Meaty Meal for Legumes 🍲 | Tue 18 Aug 20:00 | 10.2 h | - | 19/20 | skipped 1x |
| Try a Different Fruit 🥝 | Sat 22 Aug 11:30 | 11.5 h | suitable for outdoor | 20/20 | - |
| Write a Grocery List 🛒 | Mon 17 Aug 07:20 | 11.3 h | - | 17/20 | skipped 3x |
| Eat One Screen-Free Meal 😌 | Sun 23 Aug 12:00 | 12.3 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Eat A Lighter Dinner 🍽️ | Tue 18 Aug 18:40 | 10.2 h | habitual behaviour, social behavioural opportunity | 16/20 | skipped 4x |
| Care for One Friendship 🫂 | Sat 22 Aug 18:40 | 11.5 h | habitual behaviour, raining or snowing | 17/20 | skipped 3x |
| Schedule One Social Moment 🗓️ | Mon 17 Aug 12:00 | 11.3 h | psychological behavioural capability | 18/20 | replaced 1x, skipped 1x |
| Schedule One Enjoyable Activity 🗓️ | Wed 19 Aug 12:00 | 12.5 h | psychological behavioural capability | 18/20 | skipped 1x, replaced 1x |
| Play a Guided Meditation 🧘 | Sat 22 Aug 13:00 | 11.5 h | psychological behavioural capability | 16/20 | skipped 4x |
| Read Something Calm 📖 | Thu 20 Aug 11:50 | 12.2 h | - | 14/20 | skipped 4x, replaced 2x |
| Write One Meaningful Action ✍️ | Fri 21 Aug 12:00 | 9.7 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 2x |
| Set Up a Calm Spot 🧘 | Mon 17 Aug 10:20 | 11.3 h | physical behavioural opportunity | 18/20 | skipped 2x |
| Add One Personal Touch 🪴 | Wed 19 Aug 09:10 | 12.5 h | physical behavioural opportunity | 17/20 | replaced 2x, skipped 1x |
| Ask One Person for Support 💬 | Sat 22 Aug 17:30 | 11.5 h | habitual behaviour, social behavioural opportunity, suitable for outdoor | 16/20 | skipped 4x |
| Move in the Afternoon 🚶 | Tue 18 Aug 13:00 | 10.2 h | physical behavioural opportunity | 13/20 | skipped 6x, replaced 1x |
| Step Outside for Fresh Air 🌬️ | Fri 21 Aug 17:40 | 9.7 h | habitual behaviour, social behavioural opportunity, suitable for outdoor | 19/20 | replaced 1x |
| Log Afternoon Caffeine ☕ | Thu 20 Aug 13:00 | 12.2 h | - | 18/20 | skipped 2x |
| Block Distractions 📵 | Wed 19 Aug 12:30 | 12.5 h | psychological behavioural capability | 16/20 | replaced 3x, skipped 1x |
| Mute Non-Essential Notifications 🔕 | Mon 17 Aug 12:50 | 11.3 h | psychological behavioural capability | 18/20 | skipped 2x |
| Schedule a Short Rest Break 🗓️ | Thu 20 Aug 12:20 | 12.2 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Set a Repeatable Bedtime 😴 | Sun 23 Aug 18:30 | 12.3 h | habitual behaviour, social behavioural opportunity | 13/20 | skipped 7x |
| Write Tomorrow's List ✍️ | Mon 17 Aug 18:10 | 11.3 h | habitual behaviour, social behavioural opportunity, suitable for outdoor | 18/20 | skipped 2x |
| Set a Podcast Sleep Timer 🎙️ | Thu 20 Aug 21:00 | 12.2 h | - | 18/20 | skipped 2x |

## Memory: completion rate of your placements so far (weeks 1-7)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 54 | 905 / 1080 | 84% |
| time of day | evening | 37 | 643 / 740 | 87% |
| time of day | morning | 31 | 524 / 620 | 85% |
| day type | weekday | 100 | 1707 / 2000 | 85% |
| day type | weekend | 22 | 365 / 440 | 83% |
| day load | heavy (>9 h) | 122 | 2072 / 2440 | 85% |
| intensity | intensity 1 | 83 | 1409 / 1660 | 85% |
| intensity | intensity 2 | 29 | 490 / 580 | 84% |
| intensity | intensity 3 | 10 | 173 / 200 | 86% |
| observed context at the planned time | physical behavioural opportunity | 46 | 785 / 920 | 85% |
| observed context at the planned time | psychological behavioural capability | 44 | 740 / 880 | 84% |
| observed context at the planned time | habitual behaviour | 28 | 495 / 560 | 88% |
| observed context at the planned time | suitable for outdoor | 22 | 386 / 440 | 88% |
| observed context at the planned time | social behavioural opportunity | 20 | 341 / 400 | 85% |
| observed context at the planned time | raining or snowing | 4 | 71 / 80 | 89% |
| observed context at the planned time | low physical opportunity to enact a behaviour | 3 | 53 / 60 | 88% |

## Your lessons from last week
Completion stays around 85% across time, day type, load and intensity, so most differences are likely noise. Social, outdoor and habit slots in early evening, plus midday capability windows, are slightly more reliable (coffee chat and routine walk 20/20). Weaker: late-evening sleep timer, early-afternoon movement and message-a-contact without context (13-14/20). Keep outdoor activity in dry slots, put social tasks in social or capability windows, and spread long walks and cardio across days.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\unemployed_family_caregiver_0000\feedback_b\run_2\week_8_plan.json`
