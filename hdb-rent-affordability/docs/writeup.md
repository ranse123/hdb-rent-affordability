# Write-up: Can a young renter afford to live here?

## Problem

Singapore rents rose sharply after COVID. HDB recorded 58,698 flats being rented out as at 31 March 2026, and URA reports private rents went up another 1.9% in 2025 and 1.3% in Q3 2026. Headlines usually talk about how much rents have gone up, but not about who can still afford them. We focused on one group: **young workers aged 25-29 who are starting out and have to rent**. Our question was simple: *with a typical starting salary, where in Singapore can you rent without spending more than 30% of your take-home pay?*

## Data and approach

We combined nine datasets. On the rent side we used HDB's rental approvals (218,000+ rentals since 2021, down to block level), HDB's quarterly median rents back to 2005, URA's private condo rents per project, and URA's rental index. For income we used MOM's 2025 wage table by age (median gross wage for 25-29 year olds in 227 occupations) and SingStat's income distribution for 25-29 year olds from 2010 to 2025. We also used LTA's MRT exit locations and the NUS HDB3D dataset to place every block on a map.

We turned gross pay into take-home pay (×0.8 for CPF) and set the affordable rent at 30% of that. Most young people rent a room, not a whole flat, and there is no official room rent data, so we estimated room rent as flat rent divided by the number of bedrooms. We then compared rent and budget town by town for three set-ups: renting a room, renting a whole flat alone, and sharing a flat with one other person.

Cleaning involved fixing MOM's print-formatted Excel tables, handling suppressed and "na" values without making up numbers, removing about 0.3% of extreme rents with an IQR rule, standardising flat type labels across datasets, and matching rental blocks to coordinates (88% exact match, with the rest filled from the nearest block on the same street).

## Findings

- The median 25-29 year old earns **$4,030** gross, so their 30% rent budget is about **$967 a month**.
- Even a **room** costs more than that in **every one of the 27 HDB towns**. It ranges from 33% of take-home in Bukit Panjang and Choa Chu Kang to 50% in Central.
- Only **16-46%** of 25-29 year olds earn enough to rent a room in a given town within the 30% rule.
- A whole 3-room flat is out of reach alone (78% to over 100% of take-home pay), and still costs 39-51% each when split between two people.
- From 2010 to 2025 HDB rents rose **79%** but young incomes only **55%**. The gap opened almost entirely after 2021. Room rent as a share of take-home pay went from about 24% in 2017-2020 to about 33-34% in 2023-2025.
- Being within 400 m of an MRT exit adds about **6%** to rent compared with being more than 1.2 km away, after controlling for town, flat type and time. That's roughly $78 a month on a typical room.
- Private condos are further out of reach: an OCR condo room is around $1,500 (47% of take-home).

## Recommendations

1. **For young renters:** the cheapest towns for a room are in the north and west (Bukit Panjang, Choa Chu Kang, Woodlands, Sembawang, Punggol, Sengkang). Picking a block 400-800 m from MRT instead of right next to it saves around 3% with only a few extra minutes of walking.
2. **For policymakers:** affordability is worst for service, sales and clerical jobs, where even a room in the cheapest town takes over 40% of take-home pay. Options worth looking at include more rooms or flats under the Rental Housing schemes for young singles, and publishing official room rent statistics so the gap can be measured properly.
3. **For employers in the city:** rents in central towns are the least affordable, so housing allowances or flexible work could widen where young staff can afford to live.

## Limitations

Room rents are estimated rather than observed. The HDB data only covers whole-flat rentals. MOM's occupation medians aren't weighted by the number of workers in each job, so we cross-checked them against SingStat. MRT distance is straight-line distance, not commute time. Private unit sizes are assumed.

## Future work

Real commute times with OneMap routing, the new housing supply pipeline, real room rent listings, live API refresh in the dashboard, and the full URA condo rent history.
