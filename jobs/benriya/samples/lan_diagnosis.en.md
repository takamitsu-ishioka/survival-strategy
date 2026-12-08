# Sample: Diagnostic Report for "Only This PC Loses Its LAN Connection"

> This is a real example of the shop owner diagnosing their own computer. When you request a diagnosis, you will receive a report like this one.

## The Customer's First Words

**"Only this PC loses its LAN connection. And restarting never finishes."**

| Estimated fee | Status of this case |
|---|---|
| 4,800 yen (minor issue, 1 case). Free if not resolved | **No payment yet.** Communication is now faster, but whether the disconnection problem is fixed will be checked on December 29 |

---

## 1. Diagnosis Results

**An old hub (a box that shares one LAN connection) appears to be the cause.** After removing the hub and connecting directly with a new cable, communication became about **10 times** faster.

| | Before replacement | After replacement |
|---|---:|---:|
| Connection mode | 10 Mbps, half duplex | **100 Mbps, full duplex** |
| Actual speed | 1.03 MB per second | **11.0 MB per second** |
| Time to send a 1 GB file (calculated) | About 16 minutes | **About 1.5 minutes** |

"Half duplex" is a state in which, like a walkie-talkie, sending and receiving can only be done by taking turns.

## 2. What We Ask You to Do

1. **Keep using the current direct connection.** Do not use the old hub  
2. **Do not change any other devices or settings until December 29.** If you do, we will no longer know what fixed the problem  
3. If the connection drops again, note **just the date and time**. We will investigate the rest from the computer's logs  

We also recommend waiting until after December 29 to replace the router with a new one.

## 3. What We Know and What We Don't Know Yet

| | Details | Evidence |
|---|---|---|
| **Certain** | Communication was abnormally slow. It is fixed now | Measured before and after the replacement |
| **Certain** | The LAN component was occasionally becoming unresponsive | Windows logs. Usually about 2 times a day, 269 times on a bad day |
| **Probable** | The hub was the cause of the slowness | 10 Mbps half duplex is common behavior for old hubs. However, the cable was replaced at the same time, so we cannot say for sure |
| **Unknown** | Whether "disconnecting" and "restart never finishing" are also fixed | In the last 70 days, there are 5 days with records of the power being forcibly turned off. Since it happens only occasionally, several weeks of observation are needed |

If it happens again, we will try the following, starting with those that cost nothing: power-saving settings → driver update → adding a LAN component.

## 4. The Path of the Diagnosis

| What we tried | Result | What we thought |
|---|---|---|
| Unplugging and replugging the cable | No change | Probably not a poor contact |
| Plugging into a different port on the router | No change | Probably not a faulty router port |
| Completely unplugging the PC's power | No change | Probably not a temporary glitch |
| Replacing the cable with a new one | **10 times faster** | "The culprit is the old cable!" |
| Right after that, a remark from the customer | | **"Actually, there was a hub in between before the replacement (lol)"** |

```text
Before   Router ── Hub ── PC
After    Router ───────── PC
```

We thought we had replaced only the cable, but the hub had been removed as well. So we **retracted** the diagnosis that "the culprit is the cable."

**Lesson: Before you start investigating, visually check what is connected to what, from one end to the other.** If we had looked at the start, we would have noticed the hub sooner.
