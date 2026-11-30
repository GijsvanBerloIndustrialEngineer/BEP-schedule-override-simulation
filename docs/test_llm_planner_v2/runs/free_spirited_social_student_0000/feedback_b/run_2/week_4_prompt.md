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

# Calendar of week 4 (27 Jul - 02 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-07-27 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-13:30 social behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 17:49-19:49 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity; 19:30-21:00 raining or snowing

### Tuesday 2026-07-28 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 16:00-17:30, 19:39-19:50
Observed context: 08:00-12:00 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-21:30 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity

### Wednesday 2026-07-29 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 16:00-17:30 social behavioural opportunity; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-19:30 physical behavioural opportunity; 18:30-21:30 social behavioural opportunity

### Thursday 2026-07-30 (planned busy time 11.3 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-14:20, 16:20-17:40, 19:10-19:29, 19:39-19:50
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-13:30 social behavioural opportunity; 14:30-19:00 social behavioural opportunity; 15:30-21:30 physical behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 19:30-20:30 raining or snowing

### Friday 2026-07-31 (planned busy time 11.7 h)
Free windows: 06:00-07:49, 12:04-13:38, 13:58-15:30, 19:39-19:50
Observed context: 06:30-08:30 physical behavioural opportunity; 10:00-12:00 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 12:00-13:30 social behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:49-19:49 physical behavioural opportunity; 18:30-20:00 raining or snowing; 18:30-21:30 social behavioural opportunity

### Saturday 2026-08-01 (planned busy time 9.8 h)
Free windows: 06:00-07:49, 10:00-12:00, 13:58-14:11, 15:01-17:10, 17:30-17:40, 21:10-21:26, 21:36-21:50
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 14:30-17:30 social behavioural opportunity; 15:30-21:30 physical behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-18:30 suitable for outdoor; 18:30-19:30 raining or snowing; 18:30-21:30 social behavioural opportunity

### Sunday 2026-08-02 (planned busy time 10.3 h)
Free windows: 06:00-07:49, 07:59-12:15, 19:30-19:40, 21:10-21:26
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-13:30 social behavioural opportunity; 12:00-16:00 physical behavioural opportunity; 16:00-17:30 social behavioural opportunity; 17:30-18:00 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-21:30 physical behavioural opportunity; 18:30-19:00 raining or snowing; 18:30-21:30 social behavioural opportunity

# Health tasks of week 4
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W4T01 | Set Up a Calm Spot 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W4T02 | Clean Actively for 10 Minutes 🧹 | 10 min | 2 | PhysicalActivity | standalone |
| W4T03 | Move for 10 Minutes 💪 | 10 min | 1 | PhysicalActivity | alongside |
| W4T04 | Move in the Afternoon 🚶 | 15 min | 1 | PhysicalActivity | alongside |
| W4T05 | Plan Sitting Breaks 🗓️ | 5 min | 1 | PhysicalActivity | standalone |
| W4T06 | Plan This Week's Exercises 🗓️ | 30 min | 1 | PhysicalActivity | standalone |
| W4T07 | Walk One Routine Route 🚶 | 25 min | 2 | PhysicalActivity | standalone |
| W4T08 | Walk Somewhere Nearby 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W4T09 | Write One Movement Step ✍️ | 5 min | 1 | PhysicalActivity | alongside |
| W4T10 | 7-Minute Workout 💪 | 7 min | 3 | Unknown | alongside |
| W4T11 | Write About Stressors ⚡ | 15 min | 1 | Unknown | alongside |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 3
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Walk 4,000 to 6,000 Steps 🚶 | Sat 25 Jul 10:00 | 9.8 h | - | 16/20 | skipped 4x |
| Do 20 Minutes of Cardio 💪 | Sat 25 Jul 15:40 | 9.8 h | physical behavioural opportunity | 15/20 | skipped 3x, replaced 2x |
| Do 15 Minutes of Cardio 💪 | Tue 21 Jul 12:10 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 14/20 | skipped 5x, replaced 1x |
| Add Five Walk Minutes 🚶 | Thu 23 Jul 12:10 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Walk a New Route 🚶 | Fri 24 Jul 12:10 | 11.7 h | psychological behavioural capability, social behavioural opportunity, suitable for outdoor | 15/20 | skipped 3x, replaced 2x |
| Play a Guided Meditation 🧘 | Wed 22 Jul 12:10 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 18/20 | skipped 2x |
| Read Something Calm 📖 | Sun 26 Jul 10:00 | 10.3 h | - | 16/20 | replaced 3x, skipped 1x |
| Schedule One Social Moment 🗓️ | Mon 20 Jul 12:10 | 11.7 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Write One Meaningful Action ✍️ | Mon 20 Jul 07:00 | 11.7 h | physical behavioural opportunity | 13/20 | skipped 5x, replaced 2x |
| Plan a Coffee Chat ☕ | Sun 26 Jul 10:40 | 10.3 h | - | 17/20 | replaced 2x, skipped 1x |
| Write a Backup Plan 🗓️ | Tue 21 Jul 12:40 | 11.3 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Log Afternoon Caffeine ☕ | Thu 23 Jul 13:00 | 11.8 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 2x, replaced 2x |
| Set a Repeatable Bedtime 😴 | Wed 22 Jul 13:00 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 16/20 | skipped 4x |
| Write Tomorrow's List ✍️ | Fri 24 Jul 13:00 | 11.7 h | psychological behavioural capability, social behavioural opportunity | 16/20 | replaced 2x, skipped 2x |
| Log How Movement Felt ✍️ | Sat 25 Jul 16:10 | 9.8 h | physical behavioural opportunity, social behavioural opportunity | 17/20 | skipped 2x, replaced 1x |
| Prepare Your Workout Clothes 👟 | Fri 24 Jul 07:10 | 11.7 h | physical behavioural opportunity | 17/20 | skipped 2x, replaced 1x |
| Write One Difficult Thought ✍️ | Sun 26 Jul 11:20 | 10.3 h | - | 19/20 | replaced 1x |

## Memory: completion rate of your placements so far (weeks 1-3)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 27 | 462 / 540 | 86% |
| time of day | morning | 14 | 240 / 280 | 86% |
| day type | weekday | 28 | 480 / 560 | 86% |
| day type | weekend | 13 | 222 / 260 | 85% |
| day load | heavy (>9 h) | 41 | 702 / 820 | 86% |
| intensity | intensity 1 | 32 | 551 / 640 | 86% |
| intensity | intensity 2 | 8 | 133 / 160 | 83% |
| observed context at the planned time | physical behavioural opportunity | 22 | 380 / 440 | 86% |
| observed context at the planned time | psychological behavioural capability | 20 | 341 / 400 | 85% |
| observed context at the planned time | social behavioural opportunity | 9 | 154 / 180 | 86% |

## Your lessons from last week
Follow-through is high overall (about 86%). Lunch windows with physical opportunity or psychological capability, early Monday mornings and the late Saturday afternoon slot worked well (up to 95%). Intensity 2 tasks did well, though from few placements. Weaker results: a Sunday early-morning chore, a Sunday logging task and a Friday outdoor break, though differences may be chance. This week workouts go to lunch breaks and Saturday, the long walk to Saturday morning, calm tasks to midday and weekend mornings; evenings are avoided.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\free_spirited_social_student_0000\feedback_b\run_2\week_4_plan.json`
