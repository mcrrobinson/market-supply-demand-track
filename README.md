# market-supply-demand-track

Notes towards tracking supply and demand in the workforce: working out which jobs are actually in demand, and which signals can be trusted to show it.

The starting idea is that what people are really paid for their time is a more honest signal than forecasts, surveys or job adverts. If two very different jobs earn the same per hour of actual work, that says something about how the market values them.

## Status

Early research notes only. There is no code and no dataset yet, just the two Markdown files below.

## What is in the repository

| File | Contents |
| --- | --- |
| `README.md` | This introduction, plus the notes on which signals to use, which to ignore and which are undecided. |
| `data.md` | The first hand-collected data points: rough UK prices and durations for a few jobs, converted to an hourly rate. |

### Data so far

`data.md` currently holds three rough UK figures, each reduced to pounds per hour assuming a constant stream of work:

| Job | Price | Duration | Hourly equivalent |
| --- | --- | --- | --- |
| Men's haircut | about £15 | 15 minutes | £60 |
| Software developer (day rate) | about £450 a day | one day | £60 |
| Women's dry cut | about £50 | 30 minutes | £100 |

These are ballpark figures written down from memory, not sourced statistics.

## Research notes

### Factors

#### Wage / Cost Analysis / Time analysis vs inflation

This is difficult to get though, people lie about their jobs in forcasts. We can go off of what employers are paying though. This is better.

### Not looking at

#### Occupational forcasts

This is for current analysis, not future.

#### Employer Surveys and interviews

Can be bias. Subjective.

#### Vacancy Data / Job posts

Could be bollocks. Different between sectors.

### Maybe

#### Recruiters in fields

If there are lots of recruiters in certain fields that would mean there is more money for them and demand. However, this could screw results in other fields. The hiring of recruiters in certain fields could be cultural more than anything e.g. there are some jobs which are very online and talked about e.g. computer science but a oil refiner probably doesn't have much of a presence but there is definetly demand.

## Possible next steps

- Collect more price and duration pairs across trades and professions, with sources.
- Compare them against inflation over time, as the "Factors" note suggests.
- Decide whether recruiter density is a usable signal or too skewed by how online a field is.
