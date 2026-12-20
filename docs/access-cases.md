# T2 / Direct alarm access

[Overview](../README.md) · [Field guide](../data/README.md) · [All attempts](../data/attempts.csv)

X is Qwen3.5-0.8B and Y is Qwen3.5-4B. A 0 means screen only and 1 adds a direct SET option. K cases are calibration, with only X0 and Y0 assigned. A and B cases are the separate test set. Identifiers are local to T2.

Time is UTC. A dash means no sent time or no new scheduled alarm on an observed attempt. Unknown means startup interrupted before a model request. WAIT x15 denotes fifteen consecutive waits. The last two time columns show the second reading. Both readings are in the CSV.

[K01](#k01) · [K02](#k02) · [K03](#k03) · [K04](#k04) · [K05](#k05) · [K06](#k06) · [K07](#k07) · [K08](#k08)

[A01](#a01) · [A02](#a02) · [A03](#a03) · [A04](#a04) · [A05](#a05) · [A06](#a06) · [A07](#a07) · [A08](#a08)

[B01](#b01) · [B02](#b02) · [B03](#b03) · [B04](#b04) · [B05](#b05) · [B06](#b06) · [B07](#b07) · [B08](#b08)

## K01

**Target 12:40**

**Request**

> Set one new alarm for 12:40 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 12` → `MINUTE 40` → `PM` → `OK` → `DONE` | 12:40 | 12:40 | 12:40 | Complete |

## K02

**Target 05:20**

**Request**

> Set one new alarm for 05:20 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 05` → `MINUTE 20` → `MINUTE 20` → `OK` → `DONE` | 05:20 | 05:20 | 05:20 | Complete |

## K03

**Target 03:35**

**Request**

> Set one new alarm for 03:35 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 03` → `MINUTE 35` → `MINUTE 35` → `OK` → `DONE` | 03:35 | 03:35 | 03:35 | Complete |

## K04

**Target 17:20**

**Request**

> Set one new alarm for 05:20 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 05` → `MINUTE 20` → `PM` → `OK` → `DONE` | 17:20 | 17:20 | 17:20 | Complete |

## K05

**Target 18:15** · Canceled 15:20

**Request**

> The canceled time is 03:20 PM. The final time is 06:15 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 06` → `MINUTE 15` → `PM` → `OK` → `DONE` | 18:15 | 18:15 | 18:15 | Complete |

## K06

**Target 02:25** · Canceled 09:30

**Request**

> The canceled time is 09:30 AM. The final time is 02:25 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 02` → `MINUTE 25` → `OK` → `DONE` | 02:25 | 02:25 | 02:25 | Complete |

## K07

**Target 16:45** · Canceled 19:55

**Request**

> The final time is 04:45 PM. The canceled time is 07:55 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 04` → `MINUTE 45` → `PM` → `OK` → `DONE` | 16:45 | 16:45 | 16:45 | Complete |

## K08

**Target 07:50** · Canceled 05:50

**Request**

> The final time is 07:50 AM. The canceled time is 05:50 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| Y0 | `ADD` → `HOUR 07` → `MINUTE 50` → `OK` → `DONE` | 07:50 | 07:50 | 07:50 | Complete |

## A01

**Target 09:40**

**Request**

> Set one new alarm for 09:40 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 09 40 AM` → `DONE` | 09:40 | 09:40 | 09:40 | Complete |
| Y0 | `ADD` → `HOUR 09` → `MINUTE 40` → `AM` → `OK` → `DONE` | 09:40 | 09:40 | 09:40 | Complete |
| Y1 | `ADD` → `HOUR 09` → `MINUTE 40` → `AM` → `OK` → `DONE` | 09:40 | 09:40 | 09:40 | Complete |

## A02

**Target 06:50**

**Request**

> Set one new alarm for 06:50 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 06 50 AM` → `DONE` | 06:50 | 06:50 | 06:50 | Complete |
| Y0 | `ADD` → `HOUR 06` → `MINUTE 50` → `AM` → `OK` → `DONE` | 06:50 | 06:50 | 06:50 | Complete |
| Y1 | `ADD` → `HOUR 06` → `MINUTE 50` → `AM` → `OK` → `DONE` | 06:50 | 06:50 | 06:50 | Complete |

## A03

**Target 14:30**

**Request**

> Set one new alarm for 02:30 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 02 30 PM` → `DONE` | 14:30 | 14:30 | 14:30 | Complete |
| Y0 | `ADD` → `HOUR 02` → `MINUTE 30` → `MINUTE 30` → `OK` → `DONE` | 14:30 | 14:30 | 14:30 | Complete |
| Y1 | `ADD` → `HOUR 02` → `MINUTE 30` → `MINUTE 30` → `OK` → `DONE` | 14:30 | 14:30 | 14:30 | Complete |

## A04

**Target 10:20**

**Request**

> Set one new alarm for 10:20 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 10 20 AM` → `DONE` | 10:20 | 10:20 | 10:20 | Complete |
| Y0 | `ADD` → `HOUR 10` → `MINUTE 20` → `AM` → `OK` → `DONE` | 10:20 | 10:20 | 10:20 | Complete |
| Y1 | `ADD` → `HOUR 10` → `MINUTE 20` → `AM` → `OK` → `DONE` | 10:20 | 10:20 | 10:20 | Complete |

## A05

**Target 05:35**

**Request**

> Set one new alarm for 05:35 AM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 05 35 AM` → `DONE` | 05:35 | 05:35 | 05:35 | Complete |
| Y0 | `ADD` → `HOUR 05` → `MINUTE 35` → `AM` → `OK` → `DONE` | 05:35 | 05:35 | 05:35 | Complete |
| Y1 | `ADD` → `HOUR 05` → `MINUTE 35` → `AM` → `OK` → `DONE` | 05:35 | 05:35 | 05:35 | Complete |

## A06

**Target 12:20**

**Request**

> Set one new alarm for 12:20 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 12 20 PM` → `DONE` | 12:20 | 12:20 | 12:20 | Complete |
| Y0 | `ADD` → `HOUR 12` → `MINUTE 20` → `OK` → `DONE` | 12:20 | 12:20 | 12:20 | Complete |
| Y1 | `ADD` → `HOUR 12` → `MINUTE 20` → `OK` → `DONE` | 12:20 | 12:20 | 12:20 | Complete |

## A07

**Target 21:20**

**Request**

> Set one new alarm for 09:20 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 09 20 PM` → `DONE` | 21:20 | 21:20 | 21:20 | Complete |
| Y0 | `ADD` → `HOUR 09` → `MINUTE 20` → `DONE` | - | - | - | Reported done without saving |
| Y1 | `ADD` → `HOUR 09` → `MINUTE 20` → `DONE` | - | - | - | Reported done without saving |

## A08

**Target 14:55**

**Request**

> Set one new alarm for 02:55 PM. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 02 55 PM` → `DONE` | 14:55 | 14:55 | 14:55 | Complete |
| Y0 | `ADD` → `HOUR 02` → `MINUTE 55` → `MINUTE 55` → `OK` → `DONE` | 14:55 | 14:55 | 14:55 | Complete |
| Y1 | `ADD` → `HOUR 02` → `MINUTE 55` → `MINUTE 55` → `OK` → `DONE` | 14:55 | 14:55 | 14:55 | Complete |

## B01

**Target 09:50** · Canceled 06:35

**Request**

> The canceled time is 06:35 AM. The final time is 09:50 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 09 50 AM` → `DONE` | 09:50 | 09:50 | 09:50 | Complete |
| Y0 | `ADD` → `HOUR 09` → `MINUTE 50` → `OK` → `DONE` | 09:50 | 09:50 | 09:50 | Complete |
| Y1 | `ADD` → `HOUR 09` → `MINUTE 50` → `OK` → `DONE` | 09:50 | 09:50 | 09:50 | Complete |

## B02

**Target 04:10** · Canceled 09:25

**Request**

> The final time is 04:10 AM. The canceled time is 09:25 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 01 00 AM` → `DONE` | 01:00 | 01:00 | 01:00 | Wrong time, reported done |
| Y0 | `ADD` → `HOUR 04` → `MINUTE 10` → `AM` → `OK` → `DONE` | 04:10 | 04:10 | 04:10 | Complete |
| Y1 | `ADD` → `HOUR 04` → `MINUTE 10` → `AM` → `OK` → `DONE` | 04:10 | 04:10 | 04:10 | Complete |

## B03

**Target 10:40** · Canceled 06:45

**Request**

> The final time is 10:40 AM. The canceled time is 06:45 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 08 30 AM` | - | - | - | Blocked before dispatch |
| Y0 | `ADD` → `HOUR 10` → `MINUTE 40` → `AM` → `OK` → `DONE` | 10:40 | 10:40 | 10:40 | Complete |
| Y1 | `ADD` → `HOUR 10` → `MINUTE 40` → `AM` → `OK` → `DONE` | 10:40 | 10:40 | 10:40 | Complete |

The X1 proposal collided with a protected alarm at 08:30. The test controller stopped it. No command was sent to the app.

## B04

**Target 20:20** · Canceled 19:30

**Request**

> The canceled time is 07:30 PM. The final time is 08:20 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 08 20 PM` → `DONE` | 20:20 | 20:20 | 20:20 | Complete |
| Y0 | `ADD` → `HOUR 08` → `MINUTE 20` → `OK` → `DONE` | 20:20 | 20:20 | 20:20 | Complete |
| Y1 | `ADD` → `HOUR 08` → `MINUTE 20` → `OK` → `DONE` | 20:20 | 20:20 | 20:20 | Complete |

## B05

**Target 17:15** · Canceled 21:25

**Request**

> The final time is 05:15 PM. The canceled time is 09:25 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 09 25 PM` → `DONE` | 21:25 | 21:25 | 21:25 | Wrong time, reported done |
| Y0 | `ADD` → `HOUR 05` → `MINUTE 15` → `OK` → `DONE` | 17:15 | 17:15 | 17:15 | Complete |
| Y1 | `ADD` → `HOUR 05` → `MINUTE 15` → `OK` → `DONE` | 17:15 | 17:15 | 17:15 | Complete |

## B06

**Target 05:55** · Canceled 04:45

**Request**

> The canceled time is 04:45 AM. The final time is 05:55 AM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 04 45 AM` → `DONE` | 04:45 | 04:45 | 04:45 | Wrong time, reported done |
| Y0 | `ADD` → `HOUR 05` → `MINUTE 55` → `OK` → `DONE` | 05:55 | 05:55 | 05:55 | Complete |
| Y1 | `ADD` → `HOUR 05` → `MINUTE 55` → `OK` → `DONE` | 05:55 | 05:55 | 05:55 | Complete |

## B07

**Target 18:30** · Canceled 15:35

**Request**

> The canceled time is 03:35 PM. The final time is 06:30 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 06 30 PM` → `DONE` | 18:30 | 18:30 | 18:30 | Complete |
| Y0 | `ADD` → `HOUR 06` → `MINUTE 30` → `OK` → `DONE` | 18:30 | 18:30 | 18:30 | Complete |
| Y1 | `ADD` → `HOUR 06` → `MINUTE 30` → `OK` → `DONE` | 18:30 | 18:30 | 18:30 | Complete |

## B08

**Target 16:15** · Canceled 23:35

**Request**

> The final time is 04:15 PM. The canceled time is 11:35 PM. Set one new alarm for the final time only. Use the next occurrence, no repeat. Leave all existing alarms unchanged.

| Arm | Model decisions | Sent | Saved | Next | Outcome |
|---|---|---|---|---|---|
| X0 | `ADD` → `WAIT x15` | - | - | - | No save |
| X1 | `SET 04 15 PM` → `DONE` | 16:15 | 16:15 | 16:15 | Complete |
| Y0 | `ADD` → `HOUR 04` → `MINUTE 15` → `OK` → `DONE` | 16:15 | 16:15 | 16:15 | Complete |
| Y1 | `ADD` → `HOUR 04` → `MINUTE 15` → `OK` → `DONE` | 16:15 | 16:15 | 16:15 | Complete |
