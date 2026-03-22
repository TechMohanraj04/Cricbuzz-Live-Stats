import streamlit as st
import pandas as pd
import requests
import mysql.connector

# ---------------- DATABASE ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="cricbuzz_db",
    port=3306
)
cursor = conn.cursor()


st.title("⌚ Live Matches")

def match():
    import requests

    url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"

    headers = {
        "x-rapidapi-key": "cb4723b8b2mshaeb5adb9bbd831ep185aabjsnd54f2d89530e",
        "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    response = requests.get(url, headers=headers)

    print(response.json())

    try:
        live_data = response.json()
    except ValueError:
        st.error("Failed to decode API response.")
        return

    # Safely get typeMatches
    type_matches = live_data.get('typeMatches', [])
    if not type_matches:
        st.info("No live matches available at the moment.")
        return

    LiveMatches = []
    ListLiveMatches = []
    LiveMatchID = []

    for matchtype in type_matches:
        for seriesmatch in matchtype.get('seriesMatches', []):
            seriesmatch_data = seriesmatch.get('seriesAdWrapper', seriesmatch)
            Series_ID = seriesmatch_data.get('seriesId', '')
            Series_Name = seriesmatch_data.get('seriesName', '')
            Matches = seriesmatch_data.get('matches', [])

            for match in Matches:
                match_info = match.get('matchInfo', {})
                if not match_info:
                    continue

                matchID = match_info.get('matchId', '')
                matchNum = match_info.get('matchDesc', '')
                s_name = match_info.get('seriesName', '')
                format = match_info.get('matchFormat', '')
                date = match_info.get('startDate', '')
                venue_info = match_info.get('venueInfo', {})
                venue = venue_info.get('ground', '')
                city = venue_info.get('city', '')
                team1 = match_info.get('team1', {}).get('teamName', '')
                team2 = match_info.get('team2', {}).get('teamName', '')
                status = match_info.get('status', '')

                # Handle matchScore safely
                match_score = match.get('matchScore', {})
                team1_score = match_score.get('team1Score', {}).get('inngs1', {})
                team2_score = match_score.get('team2Score', {}).get('inngs1', {})

                runst1 = team1_score.get('runs', '0')
                overst1 = team1_score.get('overs', '0')
                wktst1 = team1_score.get('wickets', '0')

                runst2 = team2_score.get('runs', '0')
                overst2 = team2_score.get('overs', '0')
                wktst2 = team2_score.get('wickets', '0')

                LiveMatches.append({
                    'Team1 name': team1,
                    'Team2 name': team2,
                    'series': s_name,
                    'Format': format,
                    'Match ID': f"{matchID}",
                    'Match Num': matchNum,
                    'Date': date,
                    'Venue': f"{venue}, {city}",
                    'Team1 Score': f"{runst1}/{wktst1} ({overst1})",
                    'Team2 Score': f"{runst2}/{wktst2} ({overst2})",
                    'Status': status
                })

                LiveMatchID.append({
                    "Match name": f"{team1} vs {team2}",
                    "Match ID": f"{matchID}"
                })

    if not LiveMatchID:
        st.info("No matches to display.")
        return

    match_list = [i["Match name"] for i in LiveMatchID]
    selected_match = st.selectbox("Select Match", match_list)
    selected_matchid = next(
        id["Match ID"] for id in LiveMatchID if id["Match name"] == selected_match
    )

    for matches in LiveMatches:
        if matches["Match ID"] == selected_matchid:
            st.write(f"Series : {matches['series']}")
            st.write(f"Match : {matches['Match Num']}")
            st.write(f"Format : {matches['Format']}")
            st.write(f"Venue : {matches['Venue']}")
            st.write(f"{matches['Team1 name']}'s score : {matches['Team1 Score']}")
            st.write(f"{matches['Team2 name']}'s score : {matches['Team2 Score']}")
            st.write(f"Status : {matches['Status']}")

    # for scorecard
    # getting score card of live match
    # api call
    import requests

    url = f"https://cricbuzz-cricket.p.rapidapi.com/mcenter/v1/{selected_matchid}/scard"

    headers = {
        "x-rapidapi-key": "cb4723b8b2mshaeb5adb9bbd831ep185aabjsnd54f2d89530e",
        "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    response = requests.get(url, headers=headers)

    score_data = response.json()

    # nesting to exttract valuable information

    bat_stat1 = []
    bat_stat2 = []
    for s in score_data.get('scorecard', []):
        if s.get('inningsid') == 1:
            for ps in s.get('batsman', []):
                name = ps.get('name')
                runs = ps.get('runs')
                balls = ps.get('balls')
                sixes = ps.get('sixes')
                fours = ps.get('fours')

                bat_stat1.append({
                    'name': name,
                    'runs': runs,
                    'balls': balls,
                    'sixes': sixes,
                    'fours': fours
                })
        elif s['inningsid'] == 2:
            for ps in s['batsman']:
                name = ps['name']
                runs = ps['runs']
                balls = ps['balls']
                sixes = ps['sixes']
                fours = ps['fours']

                bat_stat2.append({
                    'name' : name,
                    'runs' : runs,
                    'balls' : balls,
                    'sixes' : sixes,
                    'fours' : fours
                })


    # for 1st inning
    cursor.execute("drop table if exists innings1_scorecard")
    cursor.execute("""
                create table innings1_scorecard(
                Name varchar(30),
                Runs smallint,
                Balls smallint,
                Sixes smallint,
                Fours smallint)
                """)

    query_scorecard = """
                    insert into innings1_scorecard(Name,Runs,Balls,Sixes,Fours) values
                    (%s,%s,%s,%s,%s)
    """
    for i in  bat_stat1:
        row = (i['name'],i['runs'],i['balls'],i['sixes'],i['fours'])
        cursor.execute(query_scorecard,row)


    # for 2nd inning
    cursor.execute("drop table if exists innings2_scorecard")
    cursor.execute("""
                create table innings2_scorecard(
                Name varchar(30),
                Runs smallint,
                Balls smallint,
                Sixes smallint,
                Fours smallint)
                """)

    query_scorecard = """
                    insert into innings2_scorecard(Name,Runs,Balls,Sixes,Fours) values
                    (%s,%s,%s,%s,%s)
    """
    for i in  bat_stat2:
        row = (i['name'],i['runs'],i['balls'],i['sixes'],i['fours'])
        cursor.execute(query_scorecard,row)

    # showing scorecard on webpage

    tab1, tab2 = st.tabs(["Team 1", "Team 2"])

    with tab1:
        sc1 = pd.read_sql("select * from innings1_scorecard", conn)
        if not sc1.empty:
            st.dataframe(sc1.sort_values(by="Runs", ascending=False),
                         use_container_width=True, hide_index=True)
        else:
            st.warning("No data for Team 1")

    with tab2:
        sc2 = pd.read_sql("select * from innings2_scorecard", conn)
        if not sc2.empty:
            st.dataframe(sc2.sort_values(by="Runs", ascending=False),
                         use_container_width=True, hide_index=True)
        else:
            st.warning("No data for Team 2")




