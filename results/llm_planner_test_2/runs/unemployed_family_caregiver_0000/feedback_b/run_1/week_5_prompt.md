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

# Calendar of week 5 (03 Aug - 09 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-08-03 (planned busy time 11.3 h)
Free windows: 06:39-06:55, 08:25-08:40, 09:10-09:55, 11:25-12:20, 14:20-15:50, 16:10-16:20, 18:34-20:00, 21:40-22:00
Observed context: 07:41-09:41 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-19:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 20:30-21:30 raining or snowing; 20:30-22:00 low physical opportunity to enact a behaviour

### Tuesday 2026-08-04 (planned busy time 11.2 h)
Free windows: 06:00-06:29, 06:39-06:55, 08:25-08:40, 12:10-12:21, 12:41-14:00, 18:34-21:30
Observed context: 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 19:30-20:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Wednesday 2026-08-05 (planned busy time 10.4 h)
Free windows: 06:39-06:55, 09:10-09:55, 11:25-12:21, 12:41-13:00, 13:30-14:50, 16:20-16:30, 18:34-20:00, 20:30-21:30, 21:40-22:00
Observed context: 07:41-09:41 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 17:30-19:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 17:30-20:30 suitable for outdoor; 19:30-22:00 low physical opportunity to enact a behaviour; 20:30-21:30 raining or snowing

### Thursday 2026-08-06 (planned busy time 13.2 h)
Free windows: 06:39-06:55, 08:25-09:08, 11:08-11:20, 12:41-13:00, 15:00-15:10, 16:40-17:00, 18:34-19:10, 20:40-21:30, 21:40-22:00
Observed context: 06:30-07:30 habitual behaviour; 11:00-12:00 habitual behaviour; 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-18:30 suitable for outdoor; 20:30-22:00 low physical opportunity to enact a behaviour

### Friday 2026-08-07 (planned busy time 10.8 h)
Free windows: 07:10-09:00, 10:00-10:40, 12:40-13:40, 14:00-14:30, 17:30-18:04, 18:34-19:50, 21:40-22:00
Observed context: 12:00-13:00 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 15:30-17:30 physical behavioural opportunity; 17:30-18:30 low physical opportunity to enact a behaviour; 17:30-18:30 social behavioural opportunity; 17:30-18:30 suitable for outdoor; 17:30-19:00 habitual behaviour

### Saturday 2026-08-08 (planned busy time 10.7 h)
Free windows: 06:39-06:55, 09:00-09:55, 11:25-12:21, 12:41-13:40, 14:10-16:00, 18:34-19:10, 20:40-21:30, 21:40-22:00
Observed context: 07:31-09:31 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-19:00 habitual behaviour; 17:30-19:30 social behavioural opportunity; 17:30-19:30 suitable for outdoor; 19:30-21:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Sunday 2026-08-09 (planned busy time 13.4 h)
Free windows: 06:39-06:55, 09:50-10:00, 10:30-11:00, 16:40-18:10, 20:10-21:00, 21:40-22:00
Observed context: 11:30-12:00 habitual behaviour; 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-19:00 habitual behaviour; 17:30-19:30 social behavioural opportunity; 19:30-22:00 low physical opportunity to enact a behaviour

# Health tasks of week 5
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W5T01 | Set a Podcast Sleep Timer 🎙️ | 15 min | 1 | MentalWellbeing | alongside |
| W5T02 | Batch-Cook Healthy Meal 🍲 | 120 min | 2 | Nutrition | standalone |
| W5T03 | Eat Dinner Earlier 🗓️ | 15 min | 1 | Nutrition | alongside |
| W5T04 | Plan Meals and Groceries 🗓️ | 60 min | 1 | Nutrition | standalone |
| W5T05 | Do 30 Minutes of Cardio 💪 | 30 min | 3 | PhysicalActivity | standalone |
| W5T06 | Move in the Afternoon 🚶 | 15 min | 1 | PhysicalActivity | alongside |
| W5T07 | Try Walk-Run Intervals 🏃 | 30 min | 3 | PhysicalActivity | standalone |
| W5T08 | Walk 6,000 to 8,000 Steps 🚶 | 70 min | 2 | PhysicalActivity | standalone |
| W5T09 | Walk One Routine Route 🚶 | 25 min | 2 | PhysicalActivity | standalone |
| W5T10 | Message One New Contact 💬 | 30 min | 1 | Unknown | standalone |
| W5T11 | Plan a Low-Cost Outing 🗓️ | 15 min | 1 | Unknown | standalone |
| W5T12 | Schedule One Enjoyable Activity 🗓️ | 15 min | 1 | Unknown | standalone |
| W5T13 | Write One Kind No ✍️ | 10 min | 1 | Unknown | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 4
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Plan This Week's Exercises 🗓️ | Mon 27 Jul 09:10 | 10.4 h | physical behavioural opportunity | 18/20 | skipped 2x |
| Plan Sitting Breaks 🗓️ | Mon 27 Jul 12:10 | 10.4 h | psychological behavioural capability | 16/20 | replaced 2x, skipped 2x |
| Do 20 Minutes of Cardio 💪 | Tue 28 Jul 08:40 | 11.2 h | - | 18/20 | skipped 2x |
| Plan Three Recharge Activities 🗓️ | Wed 29 Jul 12:00 | 11.2 h | psychological behavioural capability | 18/20 | skipped 2x |
| Tell Someone Your Plan 💬 | Thu 30 Jul 12:00 | 12.2 h | physical behavioural opportunity, psychological behavioural capability | 14/20 | skipped 3x, replaced 3x |
| Plan a Coffee Chat ☕ | Fri 31 Jul 12:50 | 9.7 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 2x, replaced 2x |
| Set Up a Calm Spot 🧘 | Sat 01 Aug 11:30 | 11.2 h | suitable for outdoor | 17/20 | skipped 2x, replaced 1x |
| Log Run Wins 🏅 | Sat 01 Aug 13:30 | 11.2 h | psychological behavioural capability | 20/20 | - |

## Memory: completion rate of your placements so far (weeks 1-4)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 25 | 427 / 500 | 85% |
| time of day | morning | 17 | 298 / 340 | 88% |
| time of day | evening | 8 | 139 / 160 | 87% |
| day type | weekday | 42 | 722 / 840 | 86% |
| day type | weekend | 8 | 142 / 160 | 89% |
| day load | heavy (>9 h) | 50 | 864 / 1000 | 86% |
| intensity | intensity 1 | 38 | 656 / 760 | 86% |
| intensity | intensity 2 | 11 | 190 / 220 | 86% |
| observed context at the planned time | physical behavioural opportunity | 23 | 394 / 460 | 86% |
| observed context at the planned time | psychological behavioural capability | 18 | 308 / 360 | 86% |
| observed context at the planned time | suitable for outdoor | 7 | 124 / 140 | 89% |
| observed context at the planned time | habitual behaviour | 6 | 103 / 120 | 86% |
| observed context at the planned time | social behavioural opportunity | 5 | 86 / 100 | 86% |

## Your lessons from last week
Completion is high (about 87%) in mornings and afternoons, even on busy days. Midday windows with psychological capability or physical opportunity, and mid-morning slots, have worked best (often 18-19/20). Short, concrete tasks late Saturday morning also did well. Early evening social slots were weaker (14-16/20), mainly through skipping or replacement, so avoid them when daytime windows exist. Plan the week's exercise early, spread one or two tasks per day, stay inside real free windows, and avoid late low-opportunity evenings.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\unemployed_family_caregiver_0000\feedback_b\run_1\week_5_plan.json`
