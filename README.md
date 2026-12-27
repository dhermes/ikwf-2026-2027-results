```
uv run python -m entrypoints.determine_club_ids
# ^ Produces: _parsed-data/club-ids.json
uv run python -m entrypoints.rosters_raw_html
# ^ Produces: _raw-data/ikwf-rosters/{ID}.html
uv run python -m entrypoints.parse_rosters
# ^ Produces: _parsed-data/rosters.json
uv run python -m entrypoints.save_flowrestling_participants
# ^ Produces: _raw-data/flowrestling/{EVENT_ID}.json
uv run python -m entrypoints.save_flowrestling_result_csvs
# ^ Produces: _raw-data/flowrestling/{EVENT_ID}.csv
uv run python -m entrypoints.save_usabracketing_participants
# ^ Produces: _raw-data/usabracketing/{EVENT_ID}.participants-html.json
uv run python -m entrypoints.transform_usabracketing_participants
# ^ Produces: _raw-data/usabracketing/{EVENT_ID}.participants.json
uv run python -m entrypoints.save_usabracketing_result_html
# ^ Produces: _raw-data/usabracketing/{EVENT_ID}.results-html.json
uv run python -m entrypoints.match_teams
# ^ Produces / iterates on: _parsed-data/event-teams.json
uv run python -m entrypoints.match_teams_prefix
# ^ Updates: _parsed-data/event-teams.json
uv run python -m entrypoints.match_athletes
# ^ Produces / iterates on: _parsed-data/event-athletes.json
uv run python -m entrypoints.transform_matches
# ^ Produces: _parsed-data/event-matches.json
uv run python -m entrypoints.update_matched_athletes
# ^ Updates: _parsed-data/event-athletes.json
uv run python -m entrypoints.match_athlete_any_club
# ^ Updates: _parsed-data/event-athletes.json
uv run python -m entrypoints.join_matches
# ^ Produces: _parsed-data/all-results.json
uv run python -m entrypoints.validate_age
# ^ Produces: _parsed-data/age-infractions.csv
uv run python -m entrypoints.store_weigh_ins
# ^ Produces: _parsed-data/weigh-ins.json
uv run python -m entrypoints.store_win_loss
# ^ Produces: _parsed-data/win-loss.json
uv run python -m entrypoints.site_weight_classes
# ^ Produces: _parsed-data/classes-for-site.json
# ^ Uses:
#   - _parsed-data/rosters.json
#   - _parsed-data/win-loss.json
#   - _parsed-data/weigh-ins.json
#   - _parsed-data/2026-info.json
uv run python -m entrypoints.show_transfers
# ^ Produces: _parsed-data/transfers.csv

# Remaining tasks needed
# - Allow tots to have a `primary` weight if they have wrestled some bantam
# - Validate gender against `division`
# - Store a mapping from USAW number to SOS (strength of schedule); TBD how
```

Supporting data:

- `_parsed-data/2026-state-qualifiers.json`: List of all state qualifiers
  (including placements) from 2026, indexed by USAW number
- `_parsed-data/2026-info.json`: Simplified list of 2026 postseason results,
  indexed by USAW number
- `_parsed-data/male-female.json`: Mapping by USAW number to gender (Male /
  Female)
- `_parsed-data/rosters.json`: "Living" document of club rosters throughout the
  season

## Season tournaments

| Raw                | Date       | Tournament                                                          | URL                                                                                                                                          |
| ------------------ | ---------- | ------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
|                    | 2026-12-05 | Falcon Funfrawl                                                     | https://www.flowrestling.org/events/2rNsh5qAhlIqQ86P/information                                                                             |
| :white_check_mark: | 2026-12-05 | 2026 EWC Beginners and Girls Tournament Sponsored by Koibito Poke   | https://www.usabracketing.com/events/4fa1b4ba-5f02-4899-bd38-56cde9a63cce                                                                    |
| :white_check_mark: | 2026-12-05 | Southern Illinois Bulldogs Tot Bash                                 | https://www.usabracketing.com/events/5452735b-da0a-448c-8800-8b3db9d89055                                                                    |
| :white_check_mark: | 2026-12-06 | Lawrence County Terry Hoke Tournament                               | https://www.flowrestling.org/events/2qdBO57fZBD6dGNa/information                                                                             |
| :white_check_mark: | 2026-12-06 | 2026 Xtreme Challenge                                               | https://www.flowrestling.org/events/2zp4eg9XWhv9xjy5/information                                                                             |
| :white_check_mark: | 2026-12-06 | 2026 Mick Ruettiger Invitational                                    | https://www.flowrestling.org/events/2Ae7hSb1Lj7AQlvi/information                                                                             |
| :white_check_mark: | 2026-12-06 | 2026 Oak Forest Green and White                                     | https://www.flowrestling.org/events/2yWflIDS1P1Zxtz5/information                                                                             |
| :white_check_mark: | 2026-12-06 | Elias George Kids Club Tournament                                   | https://www.flowrestling.org/events/2Gnic3VWuywyNy1B/information                                                                             |
| :white_check_mark: | 2026-12-06 | Lil` Coalers Clash                                                  | https://www.flowrestling.org/events/2EI8aEvo0RSDNnLN/information                                                                             |
| :white_check_mark: | 2026-12-06 | Tiger Takedown                                                      | https://www.flowrestling.org/events/2L2p69DTiIkEM0nD/information                                                                             |
| :white_check_mark: | 2026-12-06 | Warrensburg-Latham Cardinal Cradle Classic / Tim Wittmer Memorial   | https://www.usabracketing.com/events/fe8065dc-b62b-489e-a265-d3783da92b18                                                                    |
| :white_check_mark: | 2026-12-06 | 43rd Annual Bulls Wrestling Tournament                              | https://www.usabracketing.com/events/a3492131-d6a4-4a2a-940d-dc5463639547                                                                    |
| :white_check_mark: | 2026-12-06 | Fox Lake Beginners Tournament                                       | https://www.usabracketing.com/events/5b1c55e8-dc00-4e0a-a425-ef7103e8a644                                                                    |
| :white_check_mark: | 2026-12-06 | Peoria Razorback Season Opener                                      | https://www.usabracketing.com/events/5d2c96c9-683e-4adc-bba2-92c8f6b1292d                                                                    |
| :white_check_mark: | 2026-12-06 | Capture The Eagle                                                   | https://www.usabracketing.com/events/4e4e9a9c-36cb-4aa1-8d45-1b5aac1cc18a                                                                    |
| :white_check_mark: | 2026-12-06 | Railer Rumble                                                       | https://www.usabracketing.com/events/9c6f682e-9d13-4c07-9d2f-1f2cc6ea9770                                                                    |
| :white_check_mark: | 2026-12-06 | Clash of the Titans                                                 | https://www.usabracketing.com/events/ead3e15d-232c-41d4-a3d9-9a75197b9ca1                                                                    |
| :white_check_mark: | 2026-12-12 | 2026 O`Fallon Beginners/Girls Open                                  | https://www.flowrestling.org/events/2N8qEqcrLV6HPmaZ/information                                                                             |
| :white_check_mark: | 2026-12-12 | Mattoon Beginner Tournament                                         | https://www.flowrestling.org/events/2JmaFOJEiEwxZ0vC/information                                                                             |
| :white_check_mark: | 2026-12-12 | Roxana Rumble                                                       | https://www.flowrestling.org/events/2Pwlqtk9S5vAoQ9B/information                                                                             |
| :white_check_mark: | 2026-12-13 | Countdown to Christmas DGWC                                         | https://www.flowrestling.org/events/2CREUZuxztwFHuRg/information                                                                             |
| :white_check_mark: | 2026-12-13 | 2026 Orland Park Pioneer KickOff Classic                            | https://www.flowrestling.org/events/2RYrTCXrr2ixDg7p/information                                                                             |
| :white_check_mark: | 2026-12-13 | Belvidere Bandit Brawl                                              | https://www.flowrestling.org/events/2Uo4ZhHBg4NnLo4l/information                                                                             |
| :white_check_mark: | 2026-12-13 | 2026 Big Bash Beginner Bash                                         | https://www.flowrestling.org/events/2akC1JCGOlxAWaXR/information                                                                             |
| :white_check_mark: | 2026-12-13 | 2026 Beat the Streets Youth Brawl                                   | https://www.flowrestling.org/events/2jlecJT0qFgu21dd/information                                                                             |
| :white_check_mark: | 2026-12-13 | 2026 Force Challenge 20                                             | https://www.flowrestling.org/events/2mYNRGtM3QJQuQQj/information                                                                             |
| :white_check_mark: | 2026-12-13 | Rumble On The Red 2026                                              | https://www.flowrestling.org/events/2cSntACDa59GwyGy/information                                                                             |
| :white_check_mark: | 2026-12-13 | Aces Rumble `26                                                     | https://www.flowrestling.org/events/26A8Kch0ulPnWwaL/information                                                                             |
| :white_check_mark: | 2026-12-13 | John Nagy Throwdown 2026                                            | https://www.flowrestling.org/events/2v1yw7Pm3AtLnSIR/information                                                                             |
|                    | 2026-12-13 | Titan Rumble                                                        | https://www.flowrestling.org/events/2OuadBVoUYkKXVIY/information                                                                             |
| :white_check_mark: | 2026-12-12 | Murphysboro Beginners Bash                                          | https://www.usabracketing.com/events/ae67bc73-062b-4590-8dfb-df5360628f3b                                                                    |
| :white_check_mark: | 2026-12-12 | Steve Montez Beginner/Girls Open Tournament                         | https://www.usabracketing.com/events/d085fdb6-04d1-459a-b57c-60b465bd4044                                                                    |
| :white_check_mark: | 2026-12-13 | CICC Classic                                                        | https://www.usabracketing.com/events/1139be59-79de-4699-a0e7-b7477c78e70d                                                                    |
| :white_check_mark: | 2026-12-13 | DOOM Wrestling Tournament                                           | https://www.usabracketing.com/events/82378d66-222a-43c5-8057-91ae2419425b                                                                    |
| :white_check_mark: | 2026-12-13 | Murphy Open                                                         | https://www.usabracketing.com/events/ae11141c-54ea-4f72-adbf-0f664c7a7084                                                                    |
| :white_check_mark: | 2026-12-13 | Wilbur Borrero Classic                                              | https://www.usabracketing.com/events/fd01baff-7c33-4578-9882-be55249fdf34                                                                    |
|                    | 2026-12-13 | Illini Bluffs Kids Wrestling Tournament                             | https://www.usabracketing.com/events/ef339d7b-0f38-4b2c-b580-5aedca9cfac2                                                                    |
| :white_check_mark: | 2026-12-19 | 2026 Yeti Bash/Morris Kids WC                                       | https://www.flowrestling.org/events/2tGG8IKVYVaIqNwq/information                                                                             |
| :white_check_mark: | 2026-12-19 | 2026 Edwardsville Open                                              | https://www.flowrestling.org/events/2HvBLPzlOlSwjyWP/information                                                                             |
| :white_check_mark: | 2026-12-20 | 2026 Joe Tholl Sr. ELITE/OPEN                                       | https://www.flowrestling.org/events/27PJQdC1RcWvU6wO/information                                                                             |
| :white_check_mark: | 2026-12-20 | 2026 Mat Rat Invitational                                           | https://www.flowrestling.org/events/2dj8tEgNCkSI314T/information                                                                             |
| :white_check_mark: | 2026-12-20 | Clinton Christmas Challenge Wrestle for the Ring                    | https://www.flowrestling.org/events/2a6AUc4XZdmQeoso/information                                                                             |
| :white_check_mark: | 2026-12-20 | Cumberland Kids Open 2026                                           | https://www.flowrestling.org/events/2iwrlxTSCp5y9Fwf/information                                                                             |
| :white_check_mark: | 2026-12-20 | Peyton Smith Kids Open                                              | https://www.flowrestling.org/events/2n4uz7z2vDWoVJbK/information                                                                             |
| :white_check_mark: | 2026-12-20 | Pop Keeler Tournament                                               | https://www.flowrestling.org/events/2n6jQWL3UHLy0oam/information                                                                             |
| :white_check_mark: | 2026-12-20 | Stillman Valley Holiday Tournament                                  | https://www.flowrestling.org/events/28L783jFDRngpFoJ/information                                                                             |
| :white_check_mark: | 2026-12-20 | 2026 Rocket Blast                                                   | https://www.usabracketing.com/events/0f74068f-9fd1-4376-b38a-5c6967be6efc                                                                    |
| :white_check_mark: | 2026-12-20 | 309 Winter Classic                                                  | https://www.usabracketing.com/events/0678c96b-aff6-43aa-9fb5-c401dfacfa65                                                                    |
| :white_check_mark: | 2026-12-20 | Darby Pool                                                          | https://www.usabracketing.com/events/efacdc1b-4768-4903-a119-8aed72a92a15                                                                    |
| :white_check_mark: | 2026-12-20 | Jr. Porter Invite                                                   | https://www.usabracketing.com/events/6f27f183-8fa3-4adc-aac3-6089a2090abc                                                                    |
| :white_check_mark: | 2026-12-20 | Southern Illinois Bulldogs, Bulldog Brawl                           | https://www.usabracketing.com/events/1300ceda-6cc6-413e-af22-24156c0e21db                                                                    |
| :white_check_mark: | 2026-12-20 | Spartan Beginner Tournament                                         | https://www.usabracketing.com/events/952aa6bb-36d2-4c92-beb8-37a8002979c0                                                                    |
|                    | 2026-12-27 | 2026 Naperville Reindeer Rumble                                     | https://www.flowrestling.org/events/2W01hytkGrJ0XdZP/information                                                                             |
|                    | 2026-12-27 | DC Bolts Bash                                                       | https://www.flowrestling.org/events/2CXZl4zCQ7RM7WmB/information                                                                             |
|                    | 2026-12-27 | Granite City Kids Holiday Classic                                   | https://www.usabracketing.com/events/da9f663c-d93c-4425-a725-93732bd1fb2c / https://www.flowrestling.org/events/2cUiUkAdYUkK4w9Q/information |
|                    | 2026-12-27 | 2026 Betty Martinez Memorial                                        | https://www.flowrestling.org/events/27aWUL29FDrsY1kG/information                                                                             |
|                    | 2026-12-27 | Crawford County Open                                                | https://www.flowrestling.org/events/25Q3CiwIfCaonS1H/information                                                                             |
|                    | 2026-12-28 | Rockford Bad Boys & Girls Open                                      | https://www.usabracketing.com/events/2bb0f7cb-37d4-471b-af5f-3181642285f2                                                                    |
|                    | 2026-12-28 | Junior Midlands                                                     | https://www.usabracketing.com/events/b1fa5dd4-4ba0-4b1d-ab94-5f263ca5d551                                                                    |
|                    | 2026-12-30 | Brawlers Duals #2                                                   |                                                                                                                                              |
|                    | 2027-01-02 | 2027 Boneyard Bash                                                  | https://www.flowrestling.org/events/2u0ZZApYRSSBHbav/information                                                                             |
|                    | 2027-01-02 | Roughneck's Wrestling New Year's Challenge                          |                                                                                                                                              |
|                    | 2027-01-02 | Double D Demolition                                                 | https://www.flowrestling.org/events/2Y8DWOg1fSYgysGY/information                                                                             |
|                    | 2027-01-02 | King Of The Ring                                                    | https://www.flowrestling.org/events/2w4cKZw9YWrX0v26/information                                                                             |
|                    | 2027-01-03 | Monty Jahns Kid Tournament                                          | https://www.flowrestling.org/events/2gECHksGj0dqoVzn/information                                                                             |
|                    | 2027-01-03 | Highland Howl                                                       | https://www.usabracketing.com/events/b81dcc74-8193-4e74-99f9-ac5282b9b303                                                                    |
|                    | 2027-01-03 | Acorns Rookie Rumble                                                | https://www.flowrestling.org/events/2AQ3AstWidhaQkTm/information                                                                             |
|                    | 2027-01-03 | Sandwich Winter Wonder SLAM                                         | https://www.flowrestling.org/events/2xbvZmf9uRUVGLX6/information                                                                             |
|                    | 2027-01-03 | Bob Jahn Memorial                                                   | https://www.flowrestling.org/events/2tGKl2KsSjRsIlZZ/information                                                                             |
|                    | 2027-01-03 | Mattoon Battle for the Belt                                         | https://www.flowrestling.org/events/2dzREEAeosvT8KDo/information                                                                             |
|                    | 2027-01-03 | Little Giant Holiday Hammer                                         | https://www.flowrestling.org/events/2EYOZ33bV8wJT9Np/information                                                                             |
|                    | 2027-01-03 | Crushing Christmas Classic                                          | https://www.flowrestling.org/events/2vBI2Zx7XtBq6azj/information                                                                             |
|                    | 2027-01-03 | Midwest Classic                                                     | https://www.flowrestling.org/events/2YMYu91PFLqtY1hn/information                                                                             |
|                    | 2027-01-03 | Hub City Hammer Duals                                               |                                                                                                                                              |
|                    | 2027-01-09 | The Didi Duals 2027                                                 | https://www.flowrestling.org/events/2VIr5q9qcpQMhUTh/information                                                                             |
|                    | 2027-01-10 | Geneva Junior Vikings Youth Open                                    | https://www.flowrestling.org/events/2g8h1kO3gwrbHwVb/information                                                                             |
|                    | 2027-01-10 | Morton Youth Wrestling 2027                                         | https://www.usabracketing.com/events/4d586804-8440-4305-9e18-73e8f90050aa                                                                    |
|                    | 2027-01-10 | Mt. Zion Kids Club Open                                             | https://www.usabracketing.com/events/9b633db9-78d1-47dd-adf3-bb84595a9943                                                                    |
|                    | 2027-01-10 | Batavia Classic                                                     | https://www.usabracketing.com/events/4aea221c-440b-482c-898d-bd9721968919                                                                    |
|                    | 2027-01-10 | Wolfpack Open                                                       |                                                                                                                                              |
|                    | 2027-01-10 | Pontiac Kids Open 2027                                              | https://www.flowrestling.org/events/2zxjgmca3KKxu6Ec/information                                                                             |
|                    | 2027-01-10 | Little Devils Gauntlet                                              | https://www.usabracketing.com/events/8499e137-90c7-4a0f-9544-54cf9e904c28                                                                    |
|                    | 2027-01-10 | Coach Jim Craig Memorial                                            | https://www.flowrestling.org/events/2oOKbGQwulxgUkhW/information                                                                             |
|                    | 2027-01-10 | Cardinal Classic                                                    | https://www.flowrestling.org/events/2vyITAQRulWj1BXZ/information                                                                             |
|                    | 2027-01-10 | Stillman Valley Beginners Tournament                                | https://www.flowrestling.org/events/2IBVTOG2r0kp1yB4/information                                                                             |
|                    | 2027-01-10 | Chauncey Carrick Good Guys Tournament                               | https://www.usabracketing.com/events/98a8a631-3e89-4d8d-a60d-5504b08ae88a                                                                    |
|                    | 2027-01-10 | 2027 Carbondale Dog Fight & Alli Ragan Girls Open                   | https://www.flowrestling.org/events/2fivAjbCAnlrCZa1/information                                                                             |
|                    | 2027-01-10 | JAWS Battle in the Bowl                                             | https://www.flowrestling.org/events/2ZdatTQltypWTNN5/information                                                                             |
|                    | 2027-01-17 | Spartan 300                                                         | https://www.usabracketing.com/events/a1a9a521-47b0-4b44-9037-6589ab43e5aa                                                                    |
|                    | 2027-01-17 | Lil Reaper Classic                                                  | https://www.flowrestling.org/events/2SIXdpbfU9fLLhQx/information                                                                             |
|                    | 2027-01-17 | 2027 Hillsboro Jr. Toppers Tournament                               | https://www.flowrestling.org/events/2a7DSnAI2T5KxvoW/information                                                                             |
|                    | 2027-01-17 | 2027 Illini Kids Classic Elite                                      | https://www.flowrestling.org/events/2Y4f171qpXsHYdFf/information                                                                             |
|                    | 2027-01-17 | Big Cat Wrestling Tournament                                        |                                                                                                                                              |
|                    | 2027-01-17 | Meet in the MIddle                                                  |                                                                                                                                              |
|                    | 2027-01-17 | Fight on the Farm                                                   | https://www.flowrestling.org/events/25bPxgpPkpJSq960/information                                                                             |
|                    | 2027-01-24 | Annual Susan Collins Memorial Tournament                            | https://www.flowrestling.org/events/2LrVkE4RdAxstcfn/information                                                                             |
|                    | 2027-01-24 | Battle of Ragnarok                                                  | https://www.usabracketing.com/events/e72bc284-09b9-4547-9d4e-5c6e6db7c90b                                                                    |
|                    | 2027-01-24 | 5th Annual Ezra Hill Jr Memorial Tournament                         | https://www.flowrestling.org/events/2RVHqNGSof7Mn4p0/information                                                                             |
|                    | 2027-01-24 | Geist Grapplin Classic                                              | https://www.usabracketing.com/events/ecf4d28a-337e-4298-b176-07c7b9efdd07                                                                    |
|                    | 2027-01-24 | Custer-Stoudt Open                                                  |                                                                                                                                              |
|                    | 2027-01-24 | Blazer Bash                                                         | https://www.flowrestling.org/events/2ZbSAwuJzH7Xrd3E/information                                                                             |
|                    | 2027-01-24 | Cabin Fever                                                         | https://www.flowrestling.org/events/2cNx9TOGGxr56vgT/information                                                                             |
|                    | 2027-01-24 | Jersey Panther Pummel                                               |                                                                                                                                              |
|                    | 2027-01-24 | Cole Whitford Girls & Beginners Tournament                          | https://www.usabracketing.com/events/937ff6f9-a58a-4fba-99a2-caca8d666d7f / https://www.flowrestling.org/events/23Boxhzz1qP0bcqs/information |
|                    | 2027-01-24 | Harper Rookie Rumble                                                |                                                                                                                                              |
|                    | 2027-01-24 | AJ Jr Wildcats "On the Prowl"                                       |                                                                                                                                              |
|                    | 2027-01-24 | Cold Blooded Classic                                                | https://www.flowrestling.org/events/20DTc3hz84EpnM2j/information                                                                             |
|                    | 2027-01-31 | Hononegah Tomahawk Classic                                          | https://www.flowrestling.org/events/2HfaGN5Hqm3ON4kC/information                                                                             |
|                    | 2027-01-31 | Derrick Munos Invitational                                          | https://www.flowrestling.org/events/2TFEGEXQdQj79ZSF/information                                                                             |
|                    | 2027-01-31 | Hawk Wrestling Club Invitational                                    |                                                                                                                                              |
|                    | 2027-01-31 | Beat the Streets Southside Showdown                                 | https://www.flowrestling.org/events/2pODctL0YHgbdiV3/information                                                                             |
|                    | 2027-01-31 | LP Crunching Cavs Classic                                           | https://www.flowrestling.org/events/2aVVa6QHQwR3BSqJ/information                                                                             |
|                    | 2027-01-31 | IKWF Dual Meet State Championships                                  | https://www.usabracketing.com/events/1dfb1792-ebd2-4e64-96fe-00ee5540a756                                                                    |
|                    | 2027-01-31 | Bulldog Classic                                                     | https://www.usabracketing.com/events/f695bd9c-1924-464b-8c84-a4723b6a000d                                                                    |
|                    | 2027-01-31 | Olympia Spartan Showdown                                            | https://www.flowrestling.org/events/25NXHCU7mdfTodLs/information                                                                             |
|                    | 2027-01-31 | Daisy Fresh Wrestling Open                                          | https://www.usabracketing.com/events/71fd162b-a1c1-41c0-9dca-aba3c9ef520e                                                                    |
|                    | 2027-01-31 | O-Town Throwdown                                                    | https://www.flowrestling.org/events/2QaWVqG7Dg07RIle/information                                                                             |
|                    | 2027-01-31 | Celtic Open                                                         | https://www.flowrestling.org/events/2RQXGmqd5SUWXqB8/information                                                                             |
|                    | 2027-02-06 | Girls Rule Rumble                                                   | https://www.flowrestling.org/events/2UFA80FkaZnogBxO/information                                                                             |
|                    | 2027-02-06 | 2027 IK Future Finalist                                             | https://www.flowrestling.org/events/2Ioxxu7mrD92Mivr/information                                                                             |
|                    | 2027-02-06 | Metamora Kids Wrestling Tournament                                  |                                                                                                                                              |
|                    | 2027-02-07 | Lemont Bears Bash                                                   | https://www.flowrestling.org/events/2yIOfJxZJdNliZqV/information                                                                             |
|                    | 2027-02-07 | Battle for the Shield                                               | https://www.flowrestling.org/events/2i3n51iYzVxL2lyp/information                                                                             |
|                    | 2027-02-07 | Streator Bulldog Open                                               | https://www.flowrestling.org/events/2xhYNIUVlbCdzD7A/information                                                                             |
|                    | 2027-02-07 | Yorkville Fighting Foxes Invitational                               | https://www.usabracketing.com/events/3e59befe-fa3f-4c54-a03a-c12b98876b96                                                                    |
|                    | 2027-02-07 | Notre Dame Invitational                                             | https://www.usabracketing.com/events/6d856b6e-30d4-419b-b89d-f89e20018844                                                                    |
|                    | 2027-02-07 | Monticello Youth Open                                               | https://www.usabracketing.com/events/f8b5322f-bfb8-4058-9ef6-ad22058527be                                                                    |
|                    | 2027-02-07 | Red Rush Rumble                                                     | https://www.flowrestling.org/events/2poNcXffy44KauyR/information                                                                             |
|                    | 2027-02-07 | Panther Powerhouse Open                                             |                                                                                                                                              |
|                    | 2027-02-07 | Dave Mattio Classic                                                 | https://www.flowrestling.org/events/2cYGVwdatQUWiymH/information                                                                             |
|                    | 2027-02-13 | O'Fallon Panther Pummel and Ali Gutierrez Memorial Girls Tournament | https://www.flowrestling.org/events/2TaYXygAZ3c3q3Cc/information                                                                             |
|                    | 2027-02-14 | Ted Harvey Memorial                                                 | https://www.flowrestling.org/events/240QPF3WODOkpOWr/information                                                                             |
|                    | 2027-02-14 | Clash on the 'Bash                                                  |                                                                                                                                              |
|                    | 2027-02-14 | Triad Kids Open                                                     | https://www.flowrestling.org/events/20ZXCy5NG2IdIxSI/information                                                                             |
|                    | 2027-02-14 | Bronco Invite                                                       | https://www.flowrestling.org/events/2LXtpEQD5l0680wX/information                                                                             |
|                    | 2027-02-14 | Titan Clash                                                         | https://www.usabracketing.com/events/87513a9a-e743-4708-8ff3-f25d9268e217                                                                    |
|                    | 2027-02-14 | Winter Fiesta                                                       | https://www.flowrestling.org/events/2uFG6jZM7UmY4By9/information                                                                             |
|                    | 2027-02-14 | Tiger Town Tanglers Wrestling Tournament                            | https://www.usabracketing.com/events/ee29a0dd-f54e-4a40-8249-9eb1113b73c6                                                                    |
|                    | 2027-02-14 | Junior Thunderbolt                                                  | https://www.flowrestling.org/events/2p7obvQh1LxcYXk4/information                                                                             |
|                    | 2027-02-14 | Shamrock Slam                                                       |                                                                                                                                              |
|                    | 2027-02-14 | Wolves St. Valentine's Day Massacre                                 | https://www.flowrestling.org/events/2xtvUZDMtY8Thq4w/information                                                                             |
|                    | 2027-02-21 | Peoria Heights Youth Wrestling Tournament                           |                                                                                                                                              |
|                    | 2027-02-21 | Pioneer Rumble                                                      | https://www.flowrestling.org/events/2OySCloDSbEaMTxt/information                                                                             |
|                    | 2027-02-21 | Clipper Clash 2027                                                  | https://www.flowrestling.org/events/24pXWrVp3xiSqrIB/information                                                                             |
|                    | 2027-02-21 | Heart of a Lion                                                     | https://www.flowrestling.org/events/2kvzyd6YymlKHbss/information                                                                             |
