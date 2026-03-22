import streamlit as st
import pandas as pd
import Home
import Live
import playerstats
import sqlquery
import CRUD
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import Pages


# creating SQL connection

import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="cricbuzz_db",
    port=3306
)

cursor = conn.cursor()

print("Connected to MySQL successfully!")

cursor.execute("USE cricbuzz_db")

st.set_page_config(layout="wide")

# create a naviagation side bar
st.sidebar.title(" CrickBuzz Dashboard")

select = st.sidebar.radio(
    "Select Page",
    ["🏠 Home","⌚ Live Matches", "🔍 Search Players", "📊SQL Query", "🛠️ CRUD Operations"]
)

if select == "🏠 Home":
    Home.homepage()

# when live page selected
if select == "⌚ Live Matches":
    Live.match()
    st.sidebar.divider()
    st.sidebar.markdown("""
        Live Score Page: <br>
        - Real-time match data
        - Detailed scorecard
        - Series Information
        - Interactive match selection
    """, True)

# when player search page selected
elif select == "🔍 Search Players":
    playerstats.playerstatistics()
    # playerstat.playerstatistics()
    st.sidebar.divider()
    st.sidebar.markdown("""
        Player Search Page: <br>
        - Search any player
        - Detailed profile
        - Career statistics
    """, True)

# when SQL query page selected
elif select == "📊SQL Query":
    st.title("🏏 Database Query Questions")
    st.sidebar.divider()
    st.sidebar.markdown("""
        SQL Analytics Page: <br>
        - Practice SQL Questions
        - Selective Query Execution
        - Real Cricket Statistics
    """, True)

    question_list = [
        "1- Players representing India",
        "2 -Recent matches",
        "3- Top 10 highest run scorers in ODI",
        "4- Venue having capacity of more than 25,000 spectators",
        "5- Win count of each team",
        "6- Count of players belonging to each playing role",
        "7- Highest individual batting score in each format",
        "8- Series started in 2024",
        "9- All rounder player statistics",
        "10- Last 20 completed matches",
        "11- Player performance comparision across different formats",
        "12- Team performance at home vs away",
        "13- Batting partnership of cinsecutive batsmen",
        "14- Bowling performance at different venues",
        "15- Close match performing players",
        "16- Batting perfromance over the year",
        "17- Win percentage when winning the toss by toss decision",
        "18- Best Economical bowlers in limited overs",
        "19- Consistent batsmen",
        "20- Matches played in different format by each player",
        "21- Player ranking",
        "22- Head-to-head match prediction analysis between teams",
        "23- Recent form and momentum of player",
        "24- Best player combination",
        "25- Time-series analysis"
    ]

    selection = st.selectbox(
        "☑️ Select a question to analyse",
        question_list
    )

    # Question 1
    if selection == question_list[0]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question1()
            st.markdown("📊 Query Result:")

            # get data from database table

            query1 = """
                                select name,role, bat, bowl from players;
                            """
            players_table = pd.read_sql(query1, conn)

            # display on dashboard
            st.dataframe(players_table, use_container_width=True, hide_index=True)

    # Question 2
    elif selection == question_list[1]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question2()
            st.markdown("📊 Query Result:")

            query2 = """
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
            """

            # get data from database table
            matches = pd.read_sql(query2, conn)

            # display on dashboard
            st.dataframe(
                matches,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "match_description" : st.column_config.TextColumn(
                        "Match Description",
                        width= "large"
                    ),
                    "team1" : st.column_config.TextColumn(
                        "Team 1"
                    ),
                    "team2" : st.column_config.TextColumn(
                        "Team 2"
                    ),
                    "venue" : st.column_config.TextColumn(
                        "Venue"
                    ),
                    "match_date" : st.column_config.DateColumn(
                        "Date"
                    )
                }
            )
    # QUESTION 3
    elif selection == question_list[2]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question3()
            st.markdown("📊 Query Result:")
            query3 = """
                   SELECT player_name, runs AS total_runs, average AS batting_avg
                   FROM most_runs_stats
                   ORDER BY total_runs DESC
                   LIMIT 10;
               """
            # get data from database table
            top_scorers = pd.read_sql(query3, conn)

            # display on dashboard
            st.dataframe(
                top_scorers,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "name": st.column_config.TextColumn(
                        "Batsman Name"
                    ),
                    "runs": st.column_config.TextColumn(
                        "Runs Scored"
                    ),
                    "average": st.column_config.TextColumn(
                        "Batting Average"
                    ),
                    "innings": st.column_config.TextColumn(
                        "Innings Played"
                    )
                }
            )
    # QUESTION 4

    elif selection == question_list[3]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question4()
            st.markdown("📊 Query Result:")

            query4 = """
                    select ground as venue_name,city,country,capacity as seating_capacity
                    from venues_host
                    where capacity >= 20000;
                    """

            # get data from database table
            data4 = pd.read_sql(query4, conn)

            # display on dashboard
            st.dataframe(
                data4,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "venue": st.column_config.TextColumn(
                        "Venue"
                    ),
                    "city": st.column_config.TextColumn(
                        "City"
                    ),
                    "country": st.column_config.TextColumn(
                        "Country"
                    ),
                    "capacity": st.column_config.TextColumn(
                        "Capacity"
                    )
                }
            )

    # QUESTION 5

    elif selection == question_list[4]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question5()
            st.markdown("📊 Query Result:")
            query5 = """
                    select opponent as team_name, count(*) as total_wins
                    from highest_scores_stats
                    group by team_name
                    order by total_wins desc;
                """
            # get data from database table
            win_count = pd.read_sql(query5, conn)

            # display on dashboard
            st.dataframe(
                win_count,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "team": st.column_config.TextColumn(
                        "Team Name"
                    ),
                    "wincount": st.column_config.TextColumn(
                        "Count of wins"
                    )
                }
            )

    # QUESTION 6

    elif selection == question_list[5]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question6()
            st.markdown("📊 Query Result:")
            query6 = """
                    SELECT
                        role,
                        COUNT(*) AS player_count
                    FROM players   
                    GROUP BY role
                    ORDER BY player_count DESC;
                """
            # get data from database table
            player_role_count = pd.read_sql(query6, conn)

            # display on dashboard
            st.dataframe(
                player_role_count,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "playing_role": st.column_config.TextColumn(
                        "Playing Role"
                    ),
                    "count": st.column_config.TextColumn(
                        "Count of players"
                    )
                }
            )
    # QUESTION 7

    elif selection == question_list[6]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            #sqlquery.question7()
            st.markdown("📊 Query Result:")
            query7 = """
                    SELECT 
                        pm.match_type_desc AS cricket_format,
                        hs.batter AS batter_name,
                        MAX(hs.highest_score) AS highest_scores
                        FROM highest_scores_stats AS hs
                        JOIN player_match_stats AS pm
                        ON hs.player_id = pm.player_id
                        GROUP BY pm.match_type_desc, hs.batter;
                """
            # get data from database table
            win_count = pd.read_sql(query7, conn)

            # display on dashboard
            st.dataframe(
                win_count,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "format": st.column_config.TextColumn(
                        "Format"
                    ),
                    "wincount": st.column_config.TextColumn(
                        "Highest Score"
                    )
                }
            )

    # QUESTION 8

    elif selection == question_list[7]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question8()
            st.markdown("📊 Query Result:")
            query8 = """
                        SELECT 
                            series_name,
                            country_name,
                            match_types,
                            (start_date/1000) AS start_dates
                        FROM series;
                    """
            # get data from database table
            series_data = pd.read_sql(query8, conn)
            series_data["start_dates"] = pd.to_datetime(series_data["start_dates"])
            # display on dashboard
            st.dataframe(
                series_data,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "name": st.column_config.TextColumn(
                        "Series Name"
                    ),
                    "country_name": st.column_config.TextColumn(
                        "Host"
                    ),
                    "matchtypes": st.column_config.TextColumn(
                        "Match Type"
                    ),
                    "start_dates": st.column_config.DateColumn(
                        "Start Date",
                        format="YYYY-MM-DD"

                    )
                }
            )
    # QUESTION 9

    elif selection == question_list[8]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question9()
            st.markdown("📊 Query Result:")
            query9 = """
                        select pms.player_name, pms.runs as total_runs, bs.wickets as total_wickets,
                        pms.match_type_desc as cricket_format
                        from player_match_stats as pms join bowling_stats as bs
                        on pms.match_type_id=bs.match_type_id
                        where pms.runs  >= 1000 and  bs.wickets>=50;
                    """
            # get data from database table
            data9 = pd.read_sql(query9, conn)

            # display on dashboard
            st.dataframe(
                data9,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "name": st.column_config.TextColumn(
                        "Name"
                    ),
                    "wickets_test": st.column_config.TextColumn(
                        "Test Wickets"
                    ),
                    "wickets_odi": st.column_config.TextColumn(
                        "ODI Wickets"
                    ),
                    "wickets_t20": st.column_config.TextColumn(
                        "T20 Wickets"
                    ),
                    "wickets_ipl": st.column_config.TextColumn(
                        "IPL Wickets"
                    ),
                    "runs_test": st.column_config.TextColumn(
                        "Test Runs"
                    ),
                    "runs_odi": st.column_config.TextColumn(
                        "ODI Runs"
                    ),
                    "runs_t20": st.column_config.TextColumn(
                        "T20 Runs"
                    ),
                    "runs_ipl": st.column_config.TextColumn(
                        "IPL Runs"
                    )
                }
            )

    # QUESTION 10

    elif selection == question_list[9]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question10()
            st.markdown("📊 Query Result:")
            query10 = """
                        select match_desc as match_description,team1,
                        team2,winner as winning_team,
                        victory_margin,victory_type,venue as venue_name from recent_matches
                        order by start_date desc
                        limit 20;
                    """
            # get data from database table
            data10 = pd.read_sql(query10, conn)

            # display on dashboard
            st.dataframe(
                data10,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "matchdes": st.column_config.TextColumn(
                        "Match Description"
                    ),
                    "team1": st.column_config.TextColumn(
                        "Team1 Name"
                    ),
                    "team2": st.column_config.TextColumn(
                        "Team2 Name"
                    ),
                    "winner": st.column_config.TextColumn(
                        "Winning team"
                    ),
                    "margin": st.column_config.TextColumn(
                        "Victory Margin"
                    ),
                    "victype": st.column_config.TextColumn(
                        "Victory type"
                    ),
                    "venue": st.column_config.TextColumn(
                        "Venue name"
                    )
                }
            )

    # QUESTION 11

    elif selection == question_list[10]:
        st.markdown(f"#### {selection}")
        search = st.text_input(
            "Search a player",
            placeholder="like Virat Kohli, Sachin, Rohit, etc. "
        )


        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question11(id=selected_player_id)
            st.markdown("📊 Query Result:")
            query11 = """
                        SELECT player_name,
                        SUM(CASE WHEN match_type_desc = 'Test' THEN runs ELSE 0 END) AS test_runs,
                        SUM(CASE WHEN match_type_desc = 'ODI' THEN runs ELSE 0 END) AS odi_runs,
                        SUM(CASE WHEN match_type_desc = 'T20I' THEN runs ELSE 0 END) AS t20i_runs,
                        ROUND(AVG(runs),2) AS overall_batting_average
                        FROM player_match_stats
                        GROUP BY player_name
                        HAVING COUNT(DISTINCT match_type_desc) >= 2;
                    """
            # get data from database table
            data11 = pd.read_sql(query11, conn)

            # display on dashboard
            st.dataframe(
                data11,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "test": st.column_config.TextColumn(
                        "Test runs"
                    ),
                    "odi": st.column_config.TextColumn(
                        "ODI runs"
                    ),
                    "t20": st.column_config.TextColumn(
                        "T20 runs"
                    ),
                    "ipl": st.column_config.TextColumn(
                        "IPL runs"
                    ),
                    "overall_average": st.column_config.TextColumn(
                        "Overall Average"
                    )
                }
            )
    # QUESTION 12

    elif selection == question_list[11]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question12()
            st.markdown("📊 Query Result:")
            query12 = """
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
                    """
            # get data from database table
            data12 = pd.read_sql(query12, conn)

            # display on dashboard
            st.dataframe(
                data12,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "team_country": st.column_config.TextColumn(
                        "Team Country"
                    ),
                    "home_away": st.column_config.TextColumn(
                        "Home/Away"
                    ),
                    "wins": st.column_config.TextColumn(
                        "Win Count"
                    )
                }
            )

    # QUESTION 13

    elif selection == question_list[12]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question13()
            st.markdown("📊 Query Result:")
            query13 = """
                        SELECT match_id,
                               player1,
                               player2,
                               player1_runs,
                               player2_runs,
                               partnership_runs
                        FROM batting_partnerships
                        WHERE partnership_runs >= 100
                        ORDER BY partnership_runs DESC;
                    """
            # get data from database table
            data13 = pd.read_sql(query13, conn)

            # display on dashboard
            st.dataframe(
                data13,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "team_country": st.column_config.TextColumn(
                        "Team Country"
                    ),
                    "home_away": st.column_config.TextColumn(
                        "Home/Away"
                    ),
                    "wins": st.column_config.TextColumn(
                        "Win Count"
                    )
                }
            )

    # QUESTION 14

    elif selection == question_list[13]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question14()
            st.markdown("📊 Query Result:")
            query14 = """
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
                    """
            # get data from database table
            data14 = pd.read_sql(query14, conn)

            # display on dashboard
            st.dataframe(
                data14,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "playerid": st.column_config.TextColumn(
                        "Player ID"
                    ),
                    "playername": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "total_wickets": st.column_config.TextColumn(
                        "Total wickets"
                    ),
                    "venue": st.column_config.TextColumn(
                        "Venue"
                    ),
                    "average_eco": st.column_config.TextColumn(
                        "Average economy"
                    ),
                    "venue_count": st.column_config.TextColumn(
                        "Count of Venue"
                    )
                }
            )

            st.markdown("Focusing on players who bowled atleast 4 overs in each match:")
            query14_4 = """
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
                    """
            # get data from database table
            data14_4 = pd.read_sql(query14_4, conn)

            # display on dashboard
            st.dataframe(
                data14_4,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "playerid": st.column_config.TextColumn(
                        "Player ID"
                    ),
                    "playername": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "total_wickets": st.column_config.TextColumn(
                        "Total wickets"
                    ),
                    "venue": st.column_config.TextColumn(
                        "Venue"
                    ),
                    "average_eco": st.column_config.TextColumn(
                        "Average economy"
                    ),
                    "venue_count": st.column_config.TextColumn(
                        "Count of Venue"
                    )
                }
            )

    # QUESTION 15

    elif selection == question_list[14]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question15()
            st.markdown("📊 Query Result:")
            query15 = """
                        SELECT series_id as player_id,
                        COUNT(*) AS match_count
                        FROM cricket_matches
                        WHERE status LIKE '%won by%'
                        GROUP BY series_id
                        ORDER BY match_count DESC;
                    """
            # get data from database table
            data15 = pd.read_sql(query15, conn)

            # display on dashboard
            st.dataframe(
                data15,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "playerid": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "playername": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "average_runs": st.column_config.TextColumn(
                        "Average run"
                    ),
                    "win_count": st.column_config.TextColumn(
                        "Team Win count when played"
                    )
                }
            )
    # Question 16

    elif selection == question_list[15]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question16()
            st.markdown("📊 Query Result:")
            query16 = """
                        select player_id, player_name,avg(runs) as Average_runs,
                        round(avg(strike_rate),2)as Avg_strike_rate
                        from batting_stats
                        group by player_id,player_name;
                    """
            # get data from database table
            data16 = pd.read_sql(query16, conn)

            # display on dashboard
            st.dataframe(
                data16,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "playerid": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "playername": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "average_runs": st.column_config.TextColumn(
                        "Average run"
                    ),
                    "win_count": st.column_config.TextColumn(
                        "Team Win count when played"
                    )
                }
            )
    # Question 17

    elif selection == question_list[16]:
        st.markdown(f"### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question17()
            query17 = """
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
                    """
            # get data from database table
            data17 = pd.read_sql(query17, conn)

            # display on dashboard
            st.dataframe(
                data17,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "decision": st.column_config.TextColumn(
                        "Toss decision"
                    ),
                    "total_matches": st.column_config.TextColumn(
                        "Total matches"
                    ),
                    "match_won_after_winning_toss": st.column_config.TextColumn(
                        "Number of matches won"
                    ),
                    "win_perc_after_winning_toss": st.column_config.TextColumn(
                        "Win %"
                    )
                }
            )
            st.markdown("###### based on recent completed matches where match gave a proper win/lose result")

    # QUESTION 18

    elif selection == question_list[17]:
        st.markdown(f"#### {selection}")
        if st.button("🏃🏻‍➡️ Execute Query"):
            # sqlquery.question18()
            query18 = """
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
                    """
            # get data from database table
            data18 = pd.read_sql(query18, conn)

            # display on dashboard
            st.dataframe(
                data18,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "id": st.column_config.TextColumn(
                        "Bowler ID"
                    ),
                    "name": st.column_config.TextColumn(
                        "Bowler name"
                    ),
                    "overall_eco": st.column_config.TextColumn(
                        "Overall Economy"
                    )
                }
            )

    # QUESTION 19

    elif selection == question_list[18]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query19 = """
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
                      """

            # get data from database table
            data19 = pd.read_sql(query19, conn)

            # display on dashboard
            st.dataframe(
                data19,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player_id": st.column_config.TextColumn(
                        "Player ID"
                    ),
                    "player_name": st.column_config.TextColumn(
                        "Player Name"
                    ),
                    "innings_played": st.column_config.NumberColumn(
                        "Innings Played"
                    ),
                    "avg_runs": st.column_config.NumberColumn(
                        "Average Runs"
                    ),
                    "runs_std_dev": st.column_config.NumberColumn(
                        "Runs Std Dev"
                    )
                }
            )

    # QUESTION 20

    elif selection == question_list[19]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query20 = """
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
                      """

            # get data from database table
            data20 = pd.read_sql(query20, conn)

            # display on dashboard
            st.dataframe(
                data20,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player_id": st.column_config.TextColumn("Player ID"),
                    "player_name": st.column_config.TextColumn("Player Name"),
                    "test_matches": st.column_config.NumberColumn("Test Matches"),
                    "test_batting_avg": st.column_config.NumberColumn("Test Avg"),
                    "odi_matches": st.column_config.NumberColumn("ODI Matches"),
                    "odi_batting_avg": st.column_config.NumberColumn("ODI Avg"),
                    "t20_matches": st.column_config.NumberColumn("T20 Matches"),
                    "t20_batting_avg": st.column_config.NumberColumn("T20 Avg"),
                    "total_matches": st.column_config.NumberColumn("Total Matches")
                }
            )

    # QUESTION 21

    elif selection == question_list[20]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query21 = """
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
                      """

            # get data from database table
            data21 = pd.read_sql(query21, conn)

            # display on dashboard
            st.dataframe(
                data21,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player_id": st.column_config.TextColumn("Player ID"),
                    "bowler_name": st.column_config.TextColumn("Bowler Name"),
                    "match_type_desc": st.column_config.TextColumn("Match Type"),
                    "wickets": st.column_config.NumberColumn("Wickets"),
                    "average": st.column_config.NumberColumn("Average"),
                    "economy": st.column_config.NumberColumn("Economy"),
                    "bowling_points": st.column_config.NumberColumn("Bowling Points"),
                    "rnk": st.column_config.NumberColumn("Rank")
                }
            )

    # Question 22

    elif selection == question_list[21]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query22 = """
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
                      """

            # get data from database table
            data22 = pd.read_sql(query22, conn)

            # display on dashboard
            st.dataframe(
                data22,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "team1": st.column_config.TextColumn("Team 1"),
                    "team2": st.column_config.TextColumn("Team 2"),
                    "total_matches": st.column_config.NumberColumn("Total Matches"),
                    "team1_wins": st.column_config.NumberColumn("Team 1 Wins"),
                    "team2_wins": st.column_config.NumberColumn("Team 2 Wins"),
                    "team1_win_pct": st.column_config.NumberColumn("Team 1 Win %"),
                    "team2_win_pct": st.column_config.NumberColumn("Team 2 Win %"),
                    "avg_victory_margin": st.column_config.NumberColumn("Avg Victory Margin")
                }
            )
    # Question 23

    elif selection == question_list[22]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query23 = """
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
                      """

            # get data from database table
            data23 = pd.read_sql(query23, conn)

            # display on dashboard
            st.dataframe(
                data23,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player_id": st.column_config.TextColumn("Player ID"),
                    "player_name": st.column_config.TextColumn("Player Name"),
                    "avg_last_10": st.column_config.NumberColumn("Avg Last 10"),
                    "avg_last_5": st.column_config.NumberColumn("Avg Last 5"),
                    "strike_rate": st.column_config.NumberColumn("Strike Rate"),
                    "fifty_count": st.column_config.NumberColumn("50+ Scores"),
                    "consistency_score": st.column_config.NumberColumn("Consistency"),
                    "form_category": st.column_config.TextColumn("Form Category")
                }
            )

    # Question 24

    elif selection == question_list[23]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query24 = """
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
                      """

            # get data from database table
            data24 = pd.read_sql(query24, conn)

            # display on dashboard
            st.dataframe(
                data24,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player1": st.column_config.TextColumn("Player 1"),
                    "player2": st.column_config.TextColumn("Player 2"),
                    "total_partnerships": st.column_config.NumberColumn("Total Partnerships"),
                    "avg_partnership_runs": st.column_config.NumberColumn("Avg Runs"),
                    "partnerships_above_50": st.column_config.NumberColumn("50+ Partnerships"),
                    "highest_partnership": st.column_config.NumberColumn("Highest Partnership"),
                    "success_rate": st.column_config.NumberColumn("Success Rate (%)"),
                    "partnership_rank": st.column_config.NumberColumn("Rank")
                }
            )

    # Question 25

    elif selection == question_list[24]:
        st.markdown(f"#### {selection}")

        if st.button("🏃🏻‍➡️ Execute Query"):
            query25 = """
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
                      """

            # get data from database table
            data25 = pd.read_sql(query25, conn)

            # display on dashboard
            st.dataframe(
                data25,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "player_id": st.column_config.TextColumn("Player ID"),
                    "year": st.column_config.NumberColumn("Year"),
                    "quarter": st.column_config.NumberColumn("Quarter"),
                    "matches": st.column_config.NumberColumn("Matches"),
                    "avg_runs": st.column_config.NumberColumn("Avg Runs"),
                    "avg_strike_rate": st.column_config.NumberColumn("Avg Strike Rate")
                }
            )


# when CRUDs page selected
elif select == "🛠️ CRUD Operations":
    st.title("🛠️ CRUD Operations")
    st.sidebar.divider()
    st.sidebar.markdown("""
        CRUD operations Page: <br>
        - Create/add players
        - View all players
        - Update player information
        - Delete player
    """, True)

    CRUD.title()

    choice = st.selectbox(
        "Chose an operation:",
        ["➕Create (Add Player)", "📖Read (Load Players)", "🖊️Update player (Edit Player)", "🗑️Delete (Remove Player)"]
    )

    if choice == "➕Create (Add Player)":
        # crud.create()
        CRUD.add()

    elif choice == "📖Read (Load Players)":
        CRUD.read()

    elif choice == "🖊️Update player (Edit Player)":
        CRUD.update()

    elif choice == "🗑️Delete (Remove Player)":
        CRUD.delete()

st.divider()
st.markdown("""
        # 📠 About This Dashboard
        This comprehensive Cricket Dashboard demonstrates:
        - APl Integration: Real-time data from Cricbuzz API
        - Database Operations: PostgreSQL with full CRUD functionality
        - Data Analysis: 15+ different SQL analytics queries
        - Interactive UI: Streamlit components
        - Player Statistics: Detailed batting and bowling stats of players
    """, True)










