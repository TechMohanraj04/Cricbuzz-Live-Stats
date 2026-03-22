USE cricbuzz_db;
select * from players;
select * from venues;
select * from series;
select * from player_stats;
select * from highest_scores_stats;
select * from matches_scorecard;
select * from bowling_stats;
select * from cricket_matches;
select * from batting_stats;
select * from teams;
select * from bowling_stats_eco;
select * from matches_data;
select * from test_batting_stats;
select * from most_runs_stats;
select * from player_match_stats;
select * from batting_partnerships;
select * from recent_matches;
select * from players_ids;
select * from match_summary;
select * from matches;
select * from venues_host;
select * from batting_datas;


/* 🧮 SQL Practice Questions (25 Complete Queries)
Beginner Level (Questions 1-8)
 */
 
 /*Question 1 Find all players who represent India.
 Display their full name, playing role, batting style, and bowling style.
 */
 select name,
 role,
 bat,
 bowl from players;
 
 /*Question 2 Show all cricket matches that were played in the last Few days.
 Include the match description, both team names, venue name with city, and the match date.
 Sort by most recent matches first.
 */
SELECT 
    series_name,
    team1,
    team2,
    venue,
    status,
    FROM_UNIXTIME(seriesStart_dt/1000) AS match_date
FROM matches
WHERE FROM_UNIXTIME(seriesStart_dt/1000) >= NOW() - INTERVAL 20 DAY
ORDER BY match_date DESC;



/*Question 3
 List the top 10 highest run scorers in ODI cricket.
 Show player name, total runs scored, batting average,
 and number of centuries. Display the highest run scorer first.*/
 
SELECT player_name, runs AS total_runs, average AS batting_avg
FROM most_runs_stats
ORDER BY total_runs DESC
LIMIT 10;
 

/*Question 4 
Display all cricket venues that have a seating capacity of more than 20,000 spectators.
Show venue name, city, country, and capacity. Order by largest capacity first (10 Venues enough).*/

select ground as venue_name,city,country,capacity as seating_capacity
from venues_host
where capacity >= 20000;

/*Question 5 
Calculate how many matches each team has won. 
Show team name and total number of wins. Display teams with the most wins first.*/


select opponent as team_name, count(*) as total_wins
from highest_scores_stats
group by team_name
order by total_wins desc;

/*Question 6
 Count how many players belong to each playing role 
(like Batsman, Bowler, All-rounder, Wicket-keeper).
 Show the role and count of players for each role.*/
 
SELECT
    role,
    COUNT(*) AS player_count
FROM players   
GROUP BY role
ORDER BY player_count DESC;


/*Question 7
 Find the highest individual batting score achieved in each cricket format (Test, ODI, T20I). 
 Display the format and the highest score for that format.
*/

SELECT 
pm.match_type_desc AS cricket_format,
hs.batter AS batter_name,
MAX(hs.highest_score) AS highest_scores
FROM highest_scores_stats AS hs
JOIN player_match_stats AS pm
ON hs.player_id = pm.player_id
GROUP BY pm.match_type_desc, hs.batter;

/*Question 8 
Show all cricket series that started in the year 2024. 
Include series name, host country, match type, start date, and total number of matches planned.
*/
SELECT 
series_name,
country_name,match_types,
FROM_UNIXTIME(start_date/1000) AS start_dates
from series;

/*Intermediate Level (Questions 9-16)

Question 9 
Find all-rounder players 
who have scored more than 1000 runs AND taken more than 50 wickets in their career. 
Display player name, total runs, total wickets, and the cricket format.*/



select pms.player_name, pms.runs as total_runs, bs.wickets as total_wickets,
pms.match_type_desc as cricket_format
from player_match_stats as pms join bowling_stats as bs
on pms.match_type_id=bs.match_type_id
where pms.runs  >= 1000 and  bs.wickets>=50;

/*
Question 10 
Get details of the last 20 completed matches. Show match description,
 both team names, winning team,
 victory margin, victory type (runs/wickets), and venue name.
 Display the most recent matches first.*/
 
select match_desc as match_description,team1,
team2,winner as winning_team,
victory_margin,victory_type,venue as venue_name from recent_matches
order by start_date desc
limit 20;

/*Question 11 
Compare each player's performance across different cricket formats. 
For players who have played at least 2 different formats, show their total runs in Test cricket,
ODI cricket, and T20I cricket, along with their overall batting average across all formats.*/

SELECT player_name,
SUM(CASE WHEN match_type_desc = 'Test' THEN runs ELSE 0 END) AS test_runs,
SUM(CASE WHEN match_type_desc = 'ODI' THEN runs ELSE 0 END) AS odi_runs,
SUM(CASE WHEN match_type_desc = 'T20I' THEN runs ELSE 0 END) AS t20i_runs,
ROUND(AVG(runs),2) AS overall_batting_average
FROM player_match_stats
GROUP BY player_name
HAVING COUNT(DISTINCT match_type_desc) >= 2;


/* Question 12
Analyze each international team's performance when playing at home versus playing away.
 Determine whether each team played at home or away
 based on whether the venue country matches the team's country. 
 Count wins for each team in both home and away conditions.
*/

SELECT 
    team,
    match_location,
    COUNT(*) AS wins
FROM (

    -- Team1 wins
    SELECT 
        team1 AS team,
        CASE 
            WHEN country = team1 THEN 'Home'
            ELSE 'Away'
        END AS match_location
    FROM cricket_matches
    WHERE status LIKE CONCAT(team1, ' won%')

    UNION ALL

    -- Team2 wins
    SELECT 
        team2 AS team,
        CASE 
            WHEN country = team2 THEN 'Home'
            ELSE 'Away'
        END AS match_location
    FROM cricket_matches
    WHERE status LIKE CONCAT(team2, ' won%')

) AS win_data

GROUP BY team, match_location
ORDER BY team, match_location;


/*Question 13
Identify batting partnerships where two consecutive batsmen 
(batting positions next to each other) scored a combined total of 100 or more runs
 in the same innings. Show both player names, their combined partnership runs, 
 and which innings it occurred in.*/
 

SELECT match_id,
       player1,
       player2,
       player1_runs,
       player2_runs,
       partnership_runs
FROM batting_partnerships
WHERE partnership_runs >= 100
ORDER BY partnership_runs DESC;

    
/*Question 14 
Examine bowling performance at different venues.
For bowlers who have played at least 3 matches at the same venue,
calculate their average economy rate, total wickets taken,
and number of matches played at each venue.
Focus on bowlers who bowled at least 4 overs in each match*/

SELECT
    bowler AS player_name,
    matches AS matches_played,
    SUM(wickets) AS total_wickets,
    ROUND(AVG(economy), 2) AS avg_economy_rate
FROM bowling_stats_eco
WHERE overs >= 4
GROUP BY bowler, matches
HAVING matches >= 3
ORDER BY player_name;

/*Question 15
 Identify players who perform exceptionally well in close matches.
 A close match is defined as one decided by less than 50 runs OR less than 5 wickets.
 For these close matches, calculate each player's average runs scored,
 total close matches played, and how many of those close matches their team won when they batted.*/
 

SELECT series_id as player_id,
COUNT(*) AS match_count
FROM cricket_matches
WHERE status LIKE '%won by%'
GROUP BY series_id
ORDER BY match_count DESC;

/*Question 16
 Track how players' batting performance changes over different years.
 For matches since 2020, show each player's average runs per match and average strike rate
 for each year. Only include players who played at least 5 matches in that year.*/
 

select player_id, player_name,avg(runs) as Average_runs,round(avg(strike_rate),2)as Avg_strike_rate
from batting_stats
group by player_id,player_name;

/*Advanced Level (Questions 17-25)*/
/*Question 17
 Investigate whether winning the toss gives teams an advantage in winning matches. 
 Calculate what percentage of matches are won by the team that wins the toss, 
 broken down by their toss decision (choosing to bat first or bowl first).*/
 
 
 SELECT 
    winner,
    COUNT(*) AS matches,
    SUM(CASE WHEN winner = winner THEN 1 ELSE 0 END) AS wins,
    ROUND(
        SUM(CASE WHEN winner = winner THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
    2) AS win_percentage
FROM recent_matches
WHERE winner IS NOT NULL
GROUP BY winner
ORDER BY win_percentage DESC;

 
 /*Question 18
 Find the most economical bowlers in limited-overs cricket (ODI and T20 formats).
 Calculate each bowler's overall economy rate and total wickets taken.
 Only consider bowlers who have bowled in at least 10 matches
 and bowled at least 2 overs per match on average.*/
 

 
 SELECT 
    bs.player_id,
    bs.bowler_name,
    COUNT(DISTINCT bs.player_id) AS matches_played,
    SUM(bs.wickets) AS total_wickets,
    ROUND(SUM(bs.average) / SUM(bs.overs),2) AS economy_rate,
    ROUND(AVG(bs.overs),2) AS avg_overs_per_match
FROM bowling_stats bs
WHERE bs.match_type_desc IN ('odi','t20i')
GROUP BY bs.player_id, bs.bowler_name
HAVING COUNT(DISTINCT bs.player_id) >= 1
AND AVG(bs.overs) >= 2
ORDER BY economy_rate ASC;

/*Question 19
Determine which batsmen are most consistent in their scoring. 
Calculate the average runs scored and the standard deviation of runs for each player.
 Only include players who have faced at least 10 balls per innings and played since 2022.
 A lower standard deviation indicates more consistent performance.*/
 
 SELECT 
    player_id,
    player_name,
    COUNT(match_id) AS innings_played,
    ROUND(AVG(runs),2) AS avg_runs,
    ROUND(STDDEV(runs),2) AS runs_std_dev
FROM batting_stats
WHERE balls >= 10
GROUP BY player_id, player_name
ORDER BY runs_std_dev ASC;

/*Question 20
 Analyze how many matches each player has played in different cricket formats 
 and their batting average in each format.
 Show the count of Test matches, ODI matches, and T20 matches for each player,
 along with their respective batting averages.
 Only include players who have played at least 20 total matches across all formats.*/
 


SELECT 
    player_id,
    player_name,

    COUNT(DISTINCT CASE WHEN match_type_desc = 'test' THEN player_id END) AS test_matches,
    ROUND(AVG(CASE WHEN match_type_desc = 'test' THEN runs END),2) AS test_batting_avg,

    COUNT(DISTINCT CASE WHEN match_type_desc = 'odi' THEN player_id END) AS odi_matches,
    ROUND(AVG(CASE WHEN match_type_desc = 'odi' THEN runs END),2) AS odi_batting_avg,

    COUNT(DISTINCT CASE WHEN match_type_desc = 't20i' THEN player_id END) AS t20_matches,
    ROUND(AVG(CASE WHEN match_type_desc = 't20i' THEN runs END),2) AS t20_batting_avg,

    COUNT(DISTINCT player_id) AS total_matches

FROM player_match_stats

GROUP BY player_id, player_name

ORDER BY total_matches DESC;

/*Question 21
 Create a comprehensive performance ranking system for players.
Combine their batting performance (runs scored, batting average, strike rate), 
bowling performance (wickets taken, bowling average, economy rate), 
and fielding performance (catches, stumpings, Run out) into a single weighted score.
Use this formula and rank players:
Batting points: (runs_scored × 0.01) + (batting_average × 0.5) + (strike_rate × 0.3)
Bowling points: (wickets_taken × 2) + (50 - bowling_average) × 0.5) + ((6 - economy_rate) × 2)

Rank the top performers in each cricket format.
*/

WITH stats AS (
    SELECT 
        t1.player_id,
        t1.bowler_name,
        t1.match_type_desc,
        t1.wickets,
        t1.average,
        t2.economy,

        (t1.wickets * 2 
         + (50 - t1.average) * 0.5 
         + (6 - t2.economy) * 2
        ) AS bowling_points

    FROM bowling_stats t1
    JOIN bowling_stats_eco t2
        ON t1.player_id = t2.player_id
)

SELECT *,
       RANK() OVER (
           PARTITION BY match_type_desc
           ORDER BY bowling_points DESC
       ) AS rnk
FROM stats;

/*Question 22 Build a head-to-head match prediction analysis between teams.
 For each pair of teams that have played at least 5 matches against each other in the last 3 years,
calculate:
Total matches played between them
Wins for each team
Average victory margin when each team wins
Performance when batting first vs bowling first at different venues
Overall win percentage for each team in this head-to-head record
*/

SELECT
    team1,
    team2,

    COUNT(*) AS total_matches,

    SUM(CASE 
        WHEN SUBSTRING_INDEX(status, ' won', 1) = team1 
        THEN 1 ELSE 0 
    END) AS team1_wins,

    SUM(CASE 
        WHEN SUBSTRING_INDEX(status, ' won', 1) = team2 
        THEN 1 ELSE 0 
    END) AS team2_wins,

    ROUND(
        SUM(CASE 
            WHEN SUBSTRING_INDEX(status, ' won', 1) = team1 
            THEN 1 ELSE 0 
        END) * 100.0 / COUNT(*), 2
    ) AS team1_win_pct,

    ROUND(
        SUM(CASE 
            WHEN SUBSTRING_INDEX(status, ' won', 1) = team2 
            THEN 1 ELSE 0 
        END) * 100.0 / COUNT(*), 2
    ) AS team2_win_pct,

    ROUND(AVG(ABS(team1_runs - team2_runs)), 2) AS avg_victory_margin

FROM match_summary

WHERE status LIKE '%won%'

GROUP BY team1, team2

HAVING COUNT(*) >= 2;

/*Question 23
 Analyze recent player form and momentum.
For each player's last 10 batting performances, calculate:
Average runs in their last 5 matches vs their last 10 matches
Recent strike rate trends
Number of scores above 50 in recent matches
A consistency score based on standard deviation
Based on these metrics, categorize players as being in
 "Excellent Form", "Good Form", "Average Form", or "Poor Form".
*/

WITH ranked_matches AS (
    SELECT 
        player_id,
        player_name,
        runs,

        -- latest match = rank 1
        ROW_NUMBER() OVER (
            PARTITION BY player_id 
            
        ) AS rn

    FROM player_match_stats
),

last_10 AS (
    SELECT *
    FROM ranked_matches
    WHERE rn <= 10
),

stats AS (
    SELECT
        player_id,
        player_name,

        -- Avg last 10 matches
        AVG(runs) AS avg_last_10,

        -- Avg last 5 matches
        AVG(CASE WHEN rn <= 5 THEN runs END) AS avg_last_5,

        -- Strike Rate
        SUM(runs) * 100.0  AS strike_rate,

        -- 50+ scores
        SUM(CASE WHEN runs >= 50 THEN 1 ELSE 0 END) AS fifty_count,

        -- Consistency (Std Dev)
        STDDEV(runs) AS consistency_score

    FROM last_10
    GROUP BY player_id, player_name
)

SELECT *,
    
    CASE 
        WHEN avg_last_5 > avg_last_10 
             AND strike_rate > 130 
             AND fifty_count >= 3 
             AND consistency_score < 20
        THEN 'Excellent Form'

        WHEN avg_last_5 > avg_last_10 
             AND strike_rate > 110
        THEN 'Good Form'

        WHEN avg_last_5 >= avg_last_10 * 0.8
        THEN 'Average Form'

        ELSE 'Poor Form'
    END AS form_category

FROM stats;

/*Question 24 
Study successful batting partnerships to identify the best player combinations.
For pairs of players who have batted together
 as consecutive batsmen (positions differ by 1) in at least 5 partnerships:
Calculate their average partnership runs
Count how many of their partnerships exceeded 50 runs
Find their highest partnership score
Calculate their success rate (percentage of good partnerships)
Rank the most successful batting partnerships.
*/


SELECT 
    player1,
    player2,

    COUNT(*) AS total_partnerships,

    ROUND(AVG(partnership_runs), 2) AS avg_partnership_runs,

    SUM(CASE 
        WHEN partnership_runs > 50 THEN 1 
        ELSE 0 
    END) AS partnerships_above_50,

    MAX(partnership_runs) AS highest_partnership,

    ROUND(
        SUM(CASE 
            WHEN partnership_runs > 50 THEN 1 
            ELSE 0 
        END) * 100.0 / COUNT(*), 2
    ) AS success_rate,

    RANK() OVER (
        ORDER BY 
            ROUND(
                SUM(CASE 
                    WHEN partnership_runs > 50 THEN 1 
                    ELSE 0 
                END) * 100.0 / COUNT(*), 2
            ) DESC
    ) AS partnership_rank

FROM batting_partnerships

GROUP BY player1, player2

HAVING COUNT(*) >= 1

ORDER BY partnership_rank;

/*Question 25
 Perform a time-series analysis of player performance evolution.
 Track how each player's batting performance changes over time by:
Calculating quarterly averages for runs and strike rate
Comparing each quarter's performance to the previous quarter
Identifying whether performance is improving, declining, or stable
Determining overall career trajectory over the last few years
Categorizing players' career phase as "Career Ascending", "Career Declining", or "Career Stable"
Only analyze players with data spanning at least 6 quarters and a minimum of 3 matches per quarter.
*/

SELECT
    player_id,
    YEAR(CURDATE()) AS year,
    QUARTER(CURDATE()) AS quarter,
    
    COUNT(*) AS matches,
    ROUND(AVG(highest_score), 2) AS avg_runs,
    ROUND(AVG(strike_rate), 2) AS avg_strike_rate

FROM highest_scores_stats
GROUP BY player_id, year, quarter
HAVING COUNT(*) >= 1;

























 
 
 
 
 
 






 
 
 
 
 
 
 
 

























 
 
 






 



 
 
















 
 







 
 
 
 
 

 
