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

# Calendar of week 7 (17 Aug - 23 Aug 2026)
Free windows are the times without planned activities between 06:00 and 22:00. Observed context comes from the person's sensors and check-ins.

### Monday 2026-08-17 (planned busy time 11.3 h)
Free windows: 07:10-09:40, 10:10-11:10, 11:40-12:21, 12:41-13:20, 18:34-19:30, 21:00-21:30
Observed context: 09:11-11:11 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 19:30-20:30 raining or snowing; 20:30-22:00 low physical opportunity to enact a behaviour

### Tuesday 2026-08-18 (planned busy time 10.2 h)
Free windows: 06:40-06:55, 08:40-10:10, 10:40-12:21, 12:41-13:30, 18:34-19:00, 20:00-21:30, 21:40-22:00
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 17:30-19:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

### Wednesday 2026-08-19 (planned busy time 12.5 h)
Free windows: 06:39-06:55, 09:00-09:55, 11:25-12:21, 12:41-13:50, 14:20-14:40, 16:30-17:00, 18:34-19:30
Observed context: 06:59-09:59 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-19:00 habitual behaviour; 17:30-19:30 suitable for outdoor; 19:30-21:00 raining or snowing; 21:30-22:00 low physical opportunity to enact a behaviour

### Thursday 2026-08-20 (planned busy time 12.2 h)
Free windows: 06:00-06:29, 06:39-06:55, 08:25-09:08, 11:08-12:21, 15:50-16:30, 18:34-19:30
Observed context: 06:30-07:30 suitable for outdoor; 07:30-09:00 raining or snowing; 12:00-13:00 physical behavioural opportunity; 12:00-13:00 psychological behavioural capability; 16:30-17:30 physical behavioural opportunity; 17:30-18:30 social behavioural opportunity; 17:30-19:30 habitual behaviour; 17:30-19:30 low physical opportunity to enact a behaviour; 21:30-22:00 low physical opportunity to enact a behaviour

### Friday 2026-08-21 (planned busy time 9.7 h)
Free windows: 06:39-06:55, 10:00-10:10, 10:40-12:21, 12:41-13:40, 14:10-16:30, 18:34-20:00, 21:40-22:00
Observed context: 12:00-14:00 physical behavioural opportunity; 12:00-14:00 psychological behavioural capability; 17:30-18:30 habitual behaviour; 17:30-18:30 suitable for outdoor; 17:30-19:30 social behavioural opportunity; 20:30-22:00 low physical opportunity to enact a behaviour

### Saturday 2026-08-22 (planned busy time 11.5 h)
Free windows: 06:00-06:29, 06:39-06:55, 09:00-09:55, 11:25-12:21, 12:41-13:40, 15:40-16:10, 18:34-19:30
Observed context: 07:31-10:31 physical behavioural opportunity; 10:00-12:00 suitable for outdoor; 12:00-14:00 psychological behavioural capability; 17:30-18:30 social behavioural opportunity; 17:30-18:30 suitable for outdoor; 17:30-19:30 habitual behaviour; 18:30-19:00 raining or snowing; 19:30-22:00 low physical opportunity to enact a behaviour

### Sunday 2026-08-23 (planned busy time 12.3 h)
Free windows: 06:39-07:20, 07:50-09:08, 11:08-12:21, 15:40-16:40, 21:40-22:00
Observed context: 12:00-13:00 psychological behavioural capability; 12:00-14:00 physical behavioural opportunity; 17:30-18:30 suitable for outdoor; 17:30-19:30 habitual behaviour; 17:30-19:30 social behavioural opportunity; 21:30-22:00 low physical opportunity to enact a behaviour

# Health tasks of week 7
| id | task | duration | intensity (1-4) | domain | type |
|---|---|---|---|---|---|
| W7T01 | Add One Personal Touch 🪴 | 15 min | 1 | MentalWellbeing | standalone |
| W7T02 | Ask One Person for Support 💬 | 20 min | 1 | MentalWellbeing | alongside |
| W7T03 | Block Distractions 📵 | 5 min | 1 | MentalWellbeing | alongside |
| W7T04 | Care for One Friendship 🫂 | 10 min | 1 | MentalWellbeing | standalone |
| W7T05 | Eat A Lighter Dinner 🍽️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T06 | Log Afternoon Caffeine ☕ | 10 min | 1 | MentalWellbeing | alongside |
| W7T07 | Move in the Afternoon 🚶 | 15 min | 2 | MentalWellbeing | alongside |
| W7T08 | Mute Non-Essential Notifications 🔕 | 5 min | 1 | MentalWellbeing | alongside |
| W7T09 | Plan a Coffee Chat ☕ | 30 min | 1 | MentalWellbeing | standalone |
| W7T10 | Play a Guided Meditation 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W7T11 | Read Something Calm 📖 | 20 min | 1 | MentalWellbeing | standalone |
| W7T12 | Schedule a Short Rest Break 🗓️ | 10 min | 1 | MentalWellbeing | alongside |
| W7T13 | Schedule One Enjoyable Activity 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T14 | Schedule One Social Moment 🗓️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T15 | Set a Podcast Sleep Timer 🎙️ | 15 min | 1 | MentalWellbeing | alongside |
| W7T16 | Set a Repeatable Bedtime 😴 | 10 min | 1 | MentalWellbeing | alongside |
| W7T17 | Set Up a Calm Spot 🧘 | 15 min | 1 | MentalWellbeing | standalone |
| W7T18 | Step Outside for Fresh Air 🌬️ | 5 min | 1 | MentalWellbeing | alongside |
| W7T19 | Write One Meaningful Action ✍️ | 15 min | 1 | MentalWellbeing | standalone |
| W7T20 | Write Tomorrow's List ✍️ | 10 min | 1 | MentalWellbeing | alongside |
| W7T21 | Eat One Screen-Free Meal 😌 | 20 min | 1 | Nutrition | standalone |
| W7T22 | Swap A Meaty Meal for Legumes 🍲 | 30 min | 2 | Nutrition | standalone |
| W7T23 | Try a Different Fruit 🥝 | 30 min | 1 | Nutrition | standalone |
| W7T24 | Try a Veggie Recipe 🧑‍🍳 | 30 min | 2 | Nutrition | standalone |
| W7T25 | Write a Grocery List 🛒 | 30 min | 1 | Nutrition | standalone |
| W7T26 | Clean Actively for 30 Minutes 🧹 | 30 min | 3 | PhysicalActivity | standalone |
| W7T27 | Do 30 Minutes of Cardio 💪 | 30 min | 2 | PhysicalActivity | standalone |
| W7T28 | Do 45 Minutes of Cardio 💪 | 45 min | 3 | PhysicalActivity | standalone |
| W7T29 | Make One Trip Car-Free 🚶 | 30 min | 2 | PhysicalActivity | standalone |
| W7T30 | Try Walk-Run Intervals 🏃 | 30 min | 3 | PhysicalActivity | standalone |
| W7T31 | Walk 6,000 to 8,000 Steps 🚶 | 70 min | 2 | PhysicalActivity | standalone |
| W7T32 | Walk Over 10,000 Steps 🚶 | 85 min | 3 | PhysicalActivity | standalone |
| W7T33 | Walk Over 8,000 Steps 🚶 | 70 min | 2 | PhysicalActivity | standalone |

# Learning model: feedback from the executed calendar
Your plans were each carried out 20 times under varying day-to-day circumstances. The numbers below count in how many of these executions a task was fully done.
## What happened to your plan of week 6
| task | planned at | busy time that day | observed context then | done (of 20) | most common failures |
|---|---|---|---|---|---|
| Do 30 Minutes of Cardio 💪 | Mon 10 Aug 18:40 | 11.2 h | habitual behaviour | 16/20 | skipped 3x, replaced 1x |
| Schedule One Enjoyable Activity 🗓️ | Mon 10 Aug 12:00 | 11.2 h | physical behavioural opportunity, psychological behavioural capability | 16/20 | skipped 2x, replaced 2x |
| Move in the Afternoon 🚶 | Mon 10 Aug 14:00 | 11.2 h | - | 18/20 | skipped 2x |
| Write One Meaningful Action ✍️ | Mon 10 Aug 12:50 | 11.2 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Set a Podcast Sleep Timer 🎙️ | Mon 10 Aug 21:10 | 11.2 h | - | 19/20 | replaced 1x |
| Plan a Low-Cost Outing 🗓️ | Tue 11 Aug 12:50 | 10.2 h | physical behavioural opportunity, psychological behavioural capability | 17/20 | skipped 2x, replaced 1x |
| Walk One Routine Route 🚶 | Tue 11 Aug 18:40 | 10.2 h | social behavioural opportunity, suitable for outdoor | 14/20 | skipped 6x |
| Log Afternoon Caffeine ☕ | Tue 11 Aug 14:10 | 10.2 h | physical behavioural opportunity | 19/20 | skipped 1x |
| Clean Actively for 20 Minutes 🧹 | Tue 11 Aug 09:20 | 10.2 h | - | 16/20 | skipped 3x, replaced 1x |
| Try Walk-Run Intervals 🏃 | Wed 12 Aug 18:40 | 10.6 h | habitual behaviour | 15/20 | skipped 5x |
| Write One Kind No ✍️ | Wed 12 Aug 12:00 | 10.6 h | psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Ask One Person for Support 💬 | Wed 12 Aug 17:40 | 10.6 h | habitual behaviour, social behavioural opportunity | 20/20 | - |
| Play a Guided Meditation 🧘 | Wed 12 Aug 12:50 | 10.6 h | psychological behavioural capability | 16/20 | skipped 3x, replaced 1x |
| Message One New Contact 💬 | Thu 13 Aug 12:50 | 13.2 h | physical behavioural opportunity, psychological behavioural capability | 19/20 | skipped 1x |
| Eat Dinner Earlier 🗓️ | Thu 13 Aug 17:40 | 13.2 h | habitual behaviour, social behavioural opportunity, suitable for outdoor | 16/20 | skipped 3x, replaced 1x |
| Do 20 Minutes of Cardio 💪 | Thu 13 Aug 19:20 | 13.2 h | habitual behaviour, suitable for outdoor | 20/20 | - |
| Plan Sitting Breaks 🗓️ | Thu 13 Aug 12:00 | 13.2 h | physical behavioural opportunity, psychological behavioural capability | 18/20 | skipped 1x, replaced 1x |
| Walk 4,000 to 6,000 Steps 🚶 | Mon 10 Aug 20:10 | 11.2 h | - | 17/20 | skipped 3x |
| Plan a Coffee Chat ☕ | Fri 14 Aug 11:30 | 10.8 h | - | 18/20 | skipped 2x |
| Clean Actively for 10 Minutes 🧹 | Fri 14 Aug 15:30 | 10.8 h | - | 18/20 | replaced 1x, skipped 1x |
| Write Tomorrow's List ✍️ | Fri 14 Aug 21:00 | 10.8 h | low physical opportunity to enact a behaviour | 19/20 | skipped 1x |
| Schedule a 30-Minute Walk 🚶 | Fri 14 Aug 15:40 | 10.8 h | - | 20/20 | - |
| Add Five Walk Minutes 🚶 | Sat 15 Aug 18:40 | 12.2 h | suitable for outdoor | 16/20 | skipped 4x |
| Write One Difficult Thought ✍️ | Sat 15 Aug 12:50 | 12.2 h | psychological behavioural capability | 18/20 | skipped 2x |
| Share a Meal 🌮 | Sun 16 Aug 11:30 | 12.4 h | - | 16/20 | skipped 4x |
| Walk 6,000 to 8,000 Steps 🚶 | Sun 16 Aug 19:50 | 12.4 h | low physical opportunity to enact a behaviour, raining or snowing | 16/20 | skipped 4x |

## Memory: completion rate of your placements so far (weeks 1-6)
| factor | value | placements | done / executed | rate |
|---|---|---|---|---|
| time of day | afternoon | 44 | 771 / 880 | 88% |
| time of day | evening | 32 | 560 / 640 | 88% |
| time of day | morning | 11 | 186 / 220 | 85% |
| day type | weekday | 80 | 1402 / 1600 | 88% |
| day type | weekend | 8 | 134 / 160 | 84% |
| day load | heavy (>9 h) | 88 | 1536 / 1760 | 87% |
| intensity | intensity 1 | 61 | 1072 / 1220 | 88% |
| intensity | intensity 2 | 21 | 358 / 420 | 85% |
| intensity | intensity 3 | 6 | 106 / 120 | 88% |
| observed context at the planned time | psychological behavioural capability | 34 | 592 / 680 | 87% |
| observed context at the planned time | physical behavioural opportunity | 24 | 418 / 480 | 87% |
| observed context at the planned time | habitual behaviour | 22 | 385 / 440 | 88% |
| observed context at the planned time | suitable for outdoor | 21 | 364 / 420 | 87% |
| observed context at the planned time | social behavioural opportunity | 17 | 295 / 340 | 87% |
| observed context at the planned time | raining or snowing | 4 | 70 / 80 | 88% |
| observed context at the planned time | low physical opportunity to enact a behaviour | 3 | 54 / 60 | 90% |

## Your lessons from last week
Completion stays high (about 87%) across times, loads and contexts, so differences are small and partly noise. Midday psychological-capability slots work well for planning and writing; early evening (about 18:40) and mid-afternoon have worked well for exercise. Weekend long walks and early-evening messaging were skipped somewhat more. I spread demanding tasks over separate days, keep them in dry slots where possible, and message contacts at midday.

Use this feedback to place this week's tasks where this person is most likely to follow through, and update your lessons.

# Output path
Write the JSON to: `C:\Users\20234396\OneDrive - TU Eindhoven\Industrial Engineering Year 4\BEP\Claude_LinkingtoCalendarBench\docs\test_llm_planner_v2\runs\unemployed_family_caregiver_0000\feedback_a\run_3\week_7_plan.json`
