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

# Calendar of week 4 (27 Jul - 02 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-07-27 (planned busy time 12.0 h)
Free windows: 07:00-07:50, 12:30-13:09, 18:00-18:50, 19:55-20:10, 20:20-20:54, 21:14-21:42
Observed context: 06:30-07:00 intention to enact a behaviour; 06:49-07:51 social behavioural opportunity; 08:09-10:41 social behavioural opportunity; 10:00-16:00 physical behavioural opportunity; 12:00-12:05 disposition to attend to one s goals; 12:00-12:15 low self efficacy; 12:41-15:41 psychological behavioural capability; 17:30-17:50 intention not to enact a behaviour; 17:30-18:30 suitable for outdoor; 17:30-19:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 18:30-19:30 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Tuesday 2026-07-28 (planned busy time 13.5 h)
Free windows: 06:20-06:50, 07:40-08:16, 19:00-19:15, 20:30-20:54, 21:14-21:42
Observed context: 07:11-07:41 intention to enact a behaviour; 07:19-08:19 social behavioural opportunity; 11:00-12:00 social behavioural opportunity; 12:00-12:05 disposition to attend to one s goals; 12:00-12:15 low self efficacy; 12:41-15:41 psychological behavioural capability; 15:30-21:30 physical behavioural opportunity; 17:30-17:50 intention not to enact a behaviour; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor

### Wednesday 2026-07-29 (planned busy time 13.2 h)
Free windows: 06:00-06:50, 12:40-13:09, 17:43-18:20, 19:55-20:20, 21:30-21:42
Observed context: 06:30-07:00 intention to enact a behaviour; 06:30-08:30 physical behavioural opportunity; 06:30-10:51 social behavioural opportunity; 12:00-12:10 disposition to attend to one s goals; 12:00-12:15 low self efficacy; 12:41-14:41 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-19:30 physical behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

### Thursday 2026-07-30 (planned busy time 13.5 h)
Free windows: 06:20-06:50, 07:40-08:16, 19:00-19:15, 20:30-20:54, 21:14-21:42
Observed context: 07:11-07:31 intention to enact a behaviour; 07:19-08:19 social behavioural opportunity; 11:00-12:00 social behavioural opportunity; 12:00-12:15 low self efficacy; 12:00-14:00 physical behavioural opportunity; 12:41-15:41 psychological behavioural capability; 17:30-19:00 habitual behaviour; 17:30-20:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

### Friday 2026-07-31 (planned busy time 11.9 h)
Free windows: 06:00-06:40, 07:00-07:40, 10:46-11:00, 17:24-17:40, 18:10-18:40, 19:55-20:54, 21:14-21:42
Observed context: 06:30-06:50 intention to enact a behaviour; 06:49-07:49 social behavioural opportunity; 08:09-11:09 social behavioural opportunity; 12:00-12:10 disposition to attend to one s goals; 12:00-14:00 physical behavioural opportunity; 12:41-14:41 psychological behavioural capability; 15:30-19:30 physical behavioural opportunity; 17:30-17:40 intention not to enact a behaviour; 17:30-18:30 habitual behaviour; 17:30-20:30 suitable for outdoor; 20:30-21:30 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Saturday 2026-08-01 (planned busy time 11.0 h)
Free windows: 06:00-06:50, 07:00-11:12, 12:42-13:09, 18:10-18:21
Observed context: 06:30-06:50 intention to enact a behaviour; 06:30-08:30 physical behavioural opportunity; 06:30-09:30 suitable for outdoor; 09:30-10:00 raining or snowing; 10:00-12:00 physical behavioural opportunity; 12:00-12:10 disposition to attend to one s goals; 12:00-12:30 low self efficacy; 12:00-14:00 psychological behavioural capability; 17:30-17:40 intention not to enact a behaviour; 17:30-19:00 habitual behaviour; 17:30-19:30 social behavioural opportunity; 19:30-21:30 physical behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

### Sunday 2026-08-02 (planned busy time 7.3 h)
Free windows: 06:00-06:50, 07:00-09:20, 09:50-11:30, 12:50-13:09, 13:39-14:40, 16:10-18:00, 20:40-21:20
Observed context: 06:30-07:00 intention to enact a behaviour; 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-12:15 low self efficacy; 12:00-14:00 psychological behavioural capability; 17:30-19:00 habitual behaviour; 17:30-19:30 physical behavioural opportunity; 17:30-20:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-21:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

# Health tasks of week 4
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W4T01 | Add One Personal Touch 🪴 | 15 min | 1 | MentalWellbeing | standalone |
| W4T02 | Ask One Person for Support 💬 | 20 min | 1 | MentalWellbeing | alongside |
| W4T03 | Set Up a Calm Spot 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W4T04 | Share a Meal 🌮 | 30 min | 1 | Nutrition | standalone |
| W4T05 | Clean Actively for 10 Minutes 🧹 | 10 min | 1 | PhysicalActivity | standalone |
| W4T06 | Do 20 Minutes of Cardio 💪 | 20 min | 3 | PhysicalActivity | standalone |
| W4T07 | Plan Sitting Breaks 🗓️ | 5 min | 1 | PhysicalActivity | standalone |
| W4T08 | Plan This Week's Exercises 🗓️ | 30 min | 2 | PhysicalActivity | standalone |
| W4T09 | Tell Someone Your Plan 💬 | 10 min | 1 | PhysicalActivity | alongside |
| W4T10 | Walk 4,000 to 6,000 Steps 🚶 | 60 min | 2 | PhysicalActivity | standalone |
| W4T11 | Write One Movement Step ✍️ | 5 min | 1 | PhysicalActivity | alongside |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 3
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Walk Somewhere Nearby 🚶 | Mon 20 Jul 18:00 | 12.0 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 18/20 | replaced 2x |
| Move in the Afternoon 🚶 | Fri 24 Jul 13:00 | 11.9 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Do 15 Minutes of Cardio 💪 | Wed 22 Jul 17:50 | 13.2 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 19/20 | skipped 1x |
| Plan a Coffee Chat ☕ | Sun 26 Jul 13:50 | 7.8 h | psychological behavioural capability | 18/20 | skipped 1x, replaced 1x |
| Schedule One Social Moment 🗓️ | Tue 21 Jul 19:00 | 13.5 h | physical behavioural opportunity, raining or snowing | 19/20 | skipped 1x |
| Plan Three Recharge Activities 🗓️ | Thu 23 Jul 19:00 | 13.5 h | physical behavioural opportunity, suitable for outdoor | 19/20 | skipped 1x |
| Read Something Calm 📖 | Fri 24 Jul 20:00 | 11.9 h | - | 18/20 | skipped 1x, replaced 1x |
| Play a Guided Meditation 🧘 | Wed 22 Jul 20:00 | 13.2 h | - | 18/20 | replaced 1x, skipped 1x |
| Write One Meaningful Action ✍️ | Fri 24 Jul 18:10 | 11.9 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 15/20 | replaced 5x |
| Eat One Screen-Free Meal 😌 | Sun 26 Jul 12:00 | 7.8 h | disposition to attend to one s goals, low self efficacy, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Tidy Up for 5 Minutes 🧹 | Fri 24 Jul 17:30 | 11.9 h | habitual behaviour, intention not to enact a behaviour, physical behavioural opportunity, suitable for outdoor | 20/20 | - |
| Write a Backup Plan 🗓️ | Mon 20 Jul 18:40 | 12.0 h | physical behavioural opportunity, suitable for outdoor | 18/20 | skipped 1x, replaced 1x |
| Log Afternoon Caffeine ☕ | Tue 21 Jul 17:30 | 13.5 h | habitual behaviour, physical behavioural opportunity, suitable for outdoor | 19/20 | replaced 1x |
| Set a Repeatable Bedtime 😴 | Thu 23 Jul 20:30 | 13.5 h | physical behavioural opportunity | 18/20 | skipped 1x, replaced 1x |
| Write One Difficult Thought ✍️ | Wed 22 Jul 18:30 | 13.2 h | physical behavioural opportunity, suitable for outdoor | 19/20 | replaced 1x |
| Write Tomorrow's List ✍️ | Mon 20 Jul 19:00 | 12.0 h | physical behavioural opportunity, suitable for outdoor | 20/20 | - |
| Log Run Wins 🏅 | Sat 25 Jul 18:10 | 11.0 h | habitual behaviour, physical behavioural opportunity, social behavioural opportunity, suitable for outdoor | 20/20 | - |

## Memory: completion rate of your placements so far (weeks 1-3)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | evening | 29 | 542 / 580 | 93% |
| time of day | morning | 8 | 129 / 160 | 81% |
| time of day | afternoon | 4 | 72 / 80 | 90% |
| day type | weekday | 33 | 602 / 660 | 91% |
| day type | weekend | 8 | 141 / 160 | 88% |
| day load | heavy (>9 h) | 36 | 653 / 720 | 91% |
| day load | medium (6-9 h) | 5 | 90 / 100 | 90% |
| intensity | intensity 1 | 31 | 563 / 620 | 91% |
| intensity | intensity 2 | 8 | 144 / 160 | 90% |
| observed context at the planned time | physical behavioural opportunity | 31 | 573 / 620 | 92% |
| observed context at the planned time | suitable for outdoor | 22 | 410 / 440 | 93% |
| observed context at the planned time | habitual behaviour | 16 | 298 / 320 | 93% |
| observed context at the planned time | social behavioural opportunity | 7 | 123 / 140 | 88% |
| observed context at the planned time | psychological behavioural capability | 6 | 104 / 120 | 87% |

## Your lessons from last week
Early evening (17:30-19:00, habitual and physical opportunity, dry) works best: week 2 slots there reached 85-100%. Mornings are weaker, especially around 06:30 with skips, so I avoid them. Heavy workdays do not reduce completion. Walks and cardio go in dry early-evening slots. Light alongside tasks go in evenings. Calm tasks fit around 18:00-20:30. Avoid midday low self-efficacy where possible, rain, and after 21:30.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\diligent_anxious_active_0000\feedback_a\run_3\week_4_plan.json`
