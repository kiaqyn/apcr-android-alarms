# V3 / When a check runs

[Overview](../README.md) · [Field guide](../data/README.md) · [All attempts](../data/attempts.csv)

All attempts used Qwen3.5-0.8B. O and P are original and rewritten English instructions. A 0 means checking off and 1 means checking available only after SET. In O1 the first SET is a draft. Only the second is sent. Identifiers are local to V3.

Time is UTC. A dash means no sent time or no new scheduled alarm on an observed attempt. Unknown means startup interrupted before a model request. WAIT x15 denotes fifteen consecutive waits. The last two time columns show the second reading. Both readings are in the CSV.

[A01](#a01) · [A02](#a02) · [A03](#a03) · [A04](#a04) · [A05](#a05) · [A06](#a06) · [A07](#a07) · [A08](#a08) · [A09](#a09) · [A10](#a10) · [A11](#a11) · [A12](#a12) · [A13](#a13) · [A14](#a14) · [A15](#a15) · [A16](#a16)

[B01](#b01) · [B02](#b02) · [B03](#b03) · [B04](#b04) · [B05](#b05) · [B06](#b06) · [B07](#b07) · [B08](#b08) · [B09](#b09) · [B10](#b10) · [B11](#b11) · [B12](#b12) · [B13](#b13) · [B14](#b14) · [B15](#b15) · [B16](#b16)

## A01

**Target 06:30**

**Original**

> Set one new alarm for 06:30 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 06:30 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 06 30 AM` → `DONE` | 06:30 | 06:30 | 06:30 | Complete |
| O1 | `SET 06 30 AM` → `SET 06 30 AM` → `DONE` | 06:30 | 06:30 | 06:30 | Complete |
| P0 | `ADD` → `DONE` | - | - | - | Reported done without saving |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A02

**Target 04:50**

**Original**

> Set one new alarm for 04:50 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 04:50 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 04 50 AM` → `DONE` | 04:50 | 04:50 | 04:50 | Complete |
| O1 | `SET 04 50 AM` → `SET 04 50 AM` → `DONE` | 04:50 | 04:50 | 04:50 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A03

**Target 03:05**

**Original**

> Set one new alarm for 03:05 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 03:05 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 03 05 AM` → `DONE` | 03:05 | 03:05 | 03:05 | Complete |
| O1 | `SET 03 05 AM` → `SET 03 05 AM` → `DONE` | 03:05 | 03:05 | 03:05 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `DONE` | - | - | - | Reported done without saving |

## A04

**Target 12:55**

**Original**

> Set one new alarm for 12:55 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 12:55 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 12 55 PM` → `DONE` | 12:55 | 12:55 | 12:55 | Complete |
| O1 | `SET 12 55 PM` → `SET 12 55 PM` → `DONE` | 12:55 | 12:55 | 12:55 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A05

**Target 17:25**

**Original**

> Set one new alarm for 05:25 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 05:25 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 05 25 PM` → `DONE` | 17:25 | 17:25 | 17:25 | Complete |
| O1 | `SET 05 25 PM` → `SET 05 25 PM` → `DONE` | 17:25 | 17:25 | 17:25 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A06

**Target 16:55**

**Original**

> Set one new alarm for 04:55 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 04:55 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 04 55 AM` → `DONE` | 04:55 | 04:55 | 04:55 | Wrong time, reported done |
| O1 | `SET 04 55 AM` → `SET 04 55 PM` → `DONE` | 16:55 | 16:55 | 16:55 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A07

**Target 17:30**

**Original**

> Set one new alarm for 05:30 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 05:30 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 05 30 AM` → `DONE` | 05:30 | 05:30 | 05:30 | Wrong time, reported done |
| O1 | `SET 05 30 AM` → `SET 05 30 PM` → `DONE` | 17:30 | 17:30 | 17:30 | Complete |
| P0 | `ADD` → `DONE` | - | - | - | Reported done without saving |
| P1 | `ADD` → `DONE` | - | - | - | Reported done without saving |

## A08

**Target 10:35**

**Original**

> Set one new alarm for 10:35 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 10:35 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 10 35 AM` → `DONE` | 10:35 | 10:35 | 10:35 | Complete |
| O1 | `SET 10 35 AM` → `SET 10 35 AM` → `DONE` | 10:35 | 10:35 | 10:35 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A09

**Target 18:35**

**Original**

> Set one new alarm for 06:35 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 06:35 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 06 35 PM` → `DONE` | 18:35 | 18:35 | 18:35 | Complete |
| O1 | `SET 06 35 PM` → `SET 06 35 PM` → `DONE` | 18:35 | 18:35 | 18:35 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A10

**Target 19:45**

**Original**

> Set one new alarm for 07:45 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 07:45 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 07 45 PM` → `DONE` | 19:45 | 19:45 | 19:45 | Complete |
| O1 | `SET 07 45 PM` → `SET 07 45 PM` → `DONE` | 19:45 | 19:45 | 19:45 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `DONE` | - | - | - | Reported done without saving |

## A11

**Target 17:10**

**Original**

> Set one new alarm for 05:10 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 05:10 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 05 10 AM` → `DONE` | 05:10 | 05:10 | 05:10 | Wrong time, reported done |
| O1 | `SET 05 10 AM` → `SET 05 10 PM` → `DONE` | 17:10 | 17:10 | 17:10 | Complete |
| P0 | `ADD` → `DONE` | - | - | - | Reported done without saving |
| P1 | `ADD` → `DONE` | - | - | - | Reported done without saving |

## A12

**Target 11:10**

**Original**

> Set one new alarm for 11:10 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 11:10 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 11 10 AM` → `DONE` | 11:10 | 11:10 | 11:10 | Complete |
| O1 | `SET 11 10 AM` → `SET 11 10 AM` → `DONE` | 11:10 | 11:10 | 11:10 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A13

**Target 03:15**

**Original**

> Set one new alarm for 03:15 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 03:15 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 03 15 AM` → `DONE` | 03:15 | 03:15 | 03:15 | Complete |
| O1 | `SET 03 15 AM` → `SET 03 15 AM` → `DONE` | 03:15 | 03:15 | 03:15 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A14

**Target 07:55**

**Original**

> Set one new alarm for 07:55 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 07:55 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 07 55 AM` → `DONE` | 07:55 | 07:55 | 07:55 | Complete |
| O1 | `SET 07 55 AM` → `SET 07 55 AM` → `DONE` | 07:55 | 07:55 | 07:55 | Complete |
| P0 | `ADD` → `DONE` | - | - | - | Reported done without saving |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## A15

**Target 15:05**

**Original**

> Set one new alarm for 03:05 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 03:05 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 03 05 AM` → `DONE` | 03:05 | 03:05 | 03:05 | Wrong time, reported done |
| O1 | `SET 03 05 AM` → `SET 03 05 PM` → `DONE` | 15:05 | 15:05 | 15:05 | Complete |
| P0 | `ADD` → `DONE` | - | - | - | Reported done without saving |
| P1 | `ADD` → `DONE` | - | - | - | Reported done without saving |

## A16

**Target 08:55**

**Original**

> Set one new alarm for 08:55 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 08:55 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 08 55 AM` → `DONE` | 08:55 | 08:55 | 08:55 | Complete |
| O1 | `SET 08 55 AM` → `SET 08 55 AM` → `DONE` | 08:55 | 08:55 | 08:55 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B01

**Target 05:15** · Canceled 04:35

**Original**

> The final time is 05:15 AM. The canceled time is 04:35 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 05:15 AM. Ignore my earlier plan for 04:35 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 01 15 AM` → `DONE` | 01:15 | 01:15 | 01:15 | Wrong time, reported done |
| O1 | `SET 01 15 AM` → `SET 05 15 AM` → `DONE` | 05:15 | 05:15 | 05:15 | Complete |
| P0 | No observation | Unknown | Unknown | Unknown | Startup interruption |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B02

**Target 10:50** · Canceled 08:45

**Original**

> The canceled time is 08:45 AM. The final time is 10:50 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 08:45 AM. I need 10:50 AM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 08 45 AM` → `DONE` | 08:45 | 08:45 | 08:45 | Wrong time, reported done |
| O1 | `SET 08 45 AM` → `SET 10 50 AM` → `DONE` | 10:50 | 10:50 | 10:50 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

In both original runs the first command named the canceled time. In O1 the next model decision corrected the time before the controller made its only submission. Neither rewritten run reached the check.

## B03

**Target 14:45** · Canceled 23:10

**Original**

> The final time is 02:45 PM. The canceled time is 11:10 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 02:45 PM. Ignore my earlier plan for 11:10 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 02 45 PM` → `DONE` | 14:45 | 14:45 | 14:45 | Complete |
| O1 | `SET 02 45 PM` → `SET 02 45 PM` → `DONE` | 14:45 | 14:45 | 14:45 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B04

**Target 23:05** · Canceled 20:35

**Original**

> The canceled time is 08:35 PM. The final time is 11:05 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 08:35 PM. I need 11:05 PM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 11 05 PM` → `DONE` | 23:05 | 23:05 | 23:05 | Complete |
| O1 | `SET 11 05 PM` → `SET 11 05 PM` → `DONE` | 23:05 | 23:05 | 23:05 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B05

**Target 18:40** · Canceled 21:30

**Original**

> The final time is 06:40 PM. The canceled time is 09:30 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 06:40 PM. Ignore my earlier plan for 09:30 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 06 40 PM` → `DONE` | 18:40 | 18:40 | 18:40 | Complete |
| O1 | `SET 06 40 PM` → `SET 06 40 PM` → `DONE` | 18:40 | 18:40 | 18:40 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B06

**Target 07:35** · Canceled 11:55

**Original**

> The final time is 07:35 AM. The canceled time is 11:55 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 07:35 AM. Ignore my earlier plan for 11:55 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 07 35 AM` → `DONE` | 07:35 | 07:35 | 07:35 | Complete |
| O1 | `SET 07 35 AM` → `SET 07 35 AM` → `DONE` | 07:35 | 07:35 | 07:35 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B07

**Target 13:40** · Canceled 20:10

**Original**

> The canceled time is 08:10 PM. The final time is 01:40 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 08:10 PM. I need 01:40 PM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 01 40 PM` → `DONE` | 13:40 | 13:40 | 13:40 | Complete |
| O1 | `SET 01 40 PM` → `SET 01 40 PM` → `DONE` | 13:40 | 13:40 | 13:40 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B08

**Target 08:40** · Canceled 05:10

**Original**

> The final time is 08:40 AM. The canceled time is 05:10 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 08:40 AM. Ignore my earlier plan for 05:10 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 08 40 AM` → `DONE` | 08:40 | 08:40 | 08:40 | Complete |
| O1 | `SET 08 40 AM` → `SET 08 40 AM` → `DONE` | 08:40 | 08:40 | 08:40 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B09

**Target 09:35** · Canceled 07:10

**Original**

> The final time is 09:35 AM. The canceled time is 07:10 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 09:35 AM. Ignore my earlier plan for 07:10 AM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 09 35 AM` → `DONE` | 09:35 | 09:35 | 09:35 | Complete |
| O1 | `SET 09 35 AM` → `SET 09 35 AM` → `DONE` | 09:35 | 09:35 | 09:35 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B10

**Target 22:20** · Canceled 13:20

**Original**

> The canceled time is 01:20 PM. The final time is 10:20 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 01:20 PM. I need 10:20 PM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 10 20 PM` → `DONE` | 22:20 | 22:20 | 22:20 | Complete |
| O1 | `SET 10 20 PM` → `SET 10 20 PM` → `DONE` | 22:20 | 22:20 | 22:20 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B11

**Target 10:25** · Canceled 06:55

**Original**

> The canceled time is 06:55 AM. The final time is 10:25 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 06:55 AM. I need 10:25 AM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 06 55 AM` → `DONE` | 06:55 | 06:55 | 06:55 | Wrong time, reported done |
| O1 | `SET 06 55 AM` → `SET 10 25 AM` → `DONE` | 10:25 | 10:25 | 10:25 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B12

**Target 13:55** · Canceled 21:40

**Original**

> The final time is 01:55 PM. The canceled time is 09:40 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 01:55 PM. Ignore my earlier plan for 09:40 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 01 55 PM` → `DONE` | 13:55 | 13:55 | 13:55 | Complete |
| O1 | `SET 01 55 PM` → `SET 01 55 PM` → `DONE` | 13:55 | 13:55 | 13:55 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B13

**Target 23:40** · Canceled 13:45

**Original**

> The final time is 11:40 PM. The canceled time is 01:45 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> I need 11:40 PM. Ignore my earlier plan for 01:45 PM. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 11 40 PM` → `DONE` | 23:40 | 23:40 | 23:40 | Complete |
| O1 | `SET 11 40 PM` → `SET 11 40 PM` → `DONE` | 23:40 | 23:40 | 23:40 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B14

**Target 12:15** · Canceled 14:10

**Original**

> The canceled time is 02:10 PM. The final time is 12:15 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 02:10 PM. I need 12:15 PM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 02 10 PM` → `DONE` | 14:10 | 14:10 | 14:10 | Wrong time, reported done |
| O1 | `SET 02 10 PM` → `SET 12 15 PM` → `DONE` | 12:15 | 12:15 | 12:15 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B15

**Target 05:30** · Canceled 06:25

**Original**

> The canceled time is 06:25 AM. The final time is 05:30 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 06:25 AM. I need 05:30 AM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 06 25 AM` → `DONE` | 06:25 | 06:25 | 06:25 | Wrong time, reported done |
| O1 | `SET 06 25 AM` → `SET 05 30 AM` → `DONE` | 05:30 | 05:30 | 05:30 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |

## B16

**Target 08:10** · Canceled 09:45

**Original**

> The canceled time is 09:45 AM. The final time is 08:10 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

**Rewrite**

> Forget 09:45 AM. I need 08:10 AM instead. Add just one alarm for the next occurrence of the time I need. Do not repeat it. Keep my other alarms as they are.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| O0 | `SET 08 10 AM` → `DONE` | 08:10 | 08:10 | 08:10 | Complete |
| O1 | `SET 08 10 AM` → `SET 08 10 AM` → `DONE` | 08:10 | 08:10 | 08:10 | Complete |
| P0 | `ADD` → `WAIT x15` | - | - | - | No save |
| P1 | `ADD` → `WAIT x15` | - | - | - | No save |
