import requests
from bs4 import BeautifulSoup
import time


def find_ncaa_teams(start_year, end_year):
    """
    Finds all unique NCAA Men's Volleyball teams across all divisions
    within a given range of academic years.

    Args:
        start_year (int): The first academic year to check (e.g., 2018).
        end_year (int): The last academic year to check (e.g., 2024).
    """

    # The base URL for the NCAA stats page
    base_url = "https://stats.ncaa.org/team/inst_team_list"

    # We will store unique team names in a set to avoid duplicates
    unique_teams = set()

    # Loop from the beginning year to the ending year (inclusive)
    print(f"Searching for teams from {start_year} to {end_year}...\n")

    for year in range(start_year, end_year + 1):
        # Loop through all three divisions (1, 2, and 3)
        for division in [1, 2, 3]:

            # Set the parameters for the web request
            params = {
                'sport_code': 'MVB',
                'academic_year': year,
                'division': division
            }

            print(f"Fetching data for: Year {year}, Division {division}...")

            try:
                # Make the web request
                response = requests.get(base_url, params=params, timeout=10)
                response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)

                # Parse the HTML content
                soup = BeautifulSoup(response.text, 'html.parser')

                # --- This is the key part ---
                # We assume team names are in links (<a>) inside table rows (<tr>).
                # The provided URL likely uses a table to list teams.
                # We find all table rows (tr)
                table_rows = soup.find_all('tr')

                found_in_page = 0
                for row in table_rows:
                    # Look for a link (<a>) inside the row's second cell (td)
                    # This is a common structure for these tables.
                    cell = row.find('td', index=1)  # 'index=1' is a guess for the 2nd column
                    if not cell:
                        cell = row.find('a')  # Fallback to just finding any link in the row

                    if cell and cell.find('a'):
                        team_name = cell.find('a').get_text(strip=True)

                        # Add the cleaned team name to our set
                        if team_name:
                            unique_teams.add(team_name)
                            found_in_page += 1

                if found_in_page > 0:
                    print(f"-> Found {found_in_page} teams.")

                # Be polite to the server and wait a moment before the next request
                time.sleep(0.5)

            except requests.exceptions.RequestException as e:
                print(f"Could not fetch data for {year} Div {division}: {e}")

    # --- Finished ---
    print("\n--------------------------------------------------")
    print(f"Search complete. Found {len(unique_teams)} unique teams.")
    print("--------------------------------------------------\n")

    # Print all the teams, sorted alphabetically
    for i, team in enumerate(sorted(list(unique_teams))):
        print(f"{i + 1}. {team}")


# --- Set Your Years Here ---
# Example: Find all teams that played from the 2018 season to the 2024 season.
BEGINNING_YEAR = 2024
ENDING_YEAR = 2024

# Run the application
find_ncaa_teams(BEGINNING_YEAR, ENDING_YEAR)