# --------------------------------------------------------------------------
# MAIN ENTRYPOINT (Simplified and Corrected)
#
# This file initializes the crew and kicks off the tasks.
# We have removed the event handler to fix the import errors.
# --------------------------------------------------------------------------

import os
from dotenv import load_dotenv
load_dotenv()

os.environ['CREWAI_DISABLE_TELEMETRY'] = 'true'

from .crew import EliteCrew

def run():
    """
    This function is the main entrypoint for the application.
    """
    # UPDATED INPUT: Focused on an Airbnb Cleaning Service
    inputs = {
        'user_input': """
        I want to start a premium Airbnb cleaning and turnover service in Spartanburg County.
        I need a business plan to guide my launch.

        The plan needs to include:
        1.  A clear mission statement.
        2.  A market analysis of the short-term rental market in Spartanburg.
        3.  A marketing strategy to connect with Airbnb hosts.
        4.  A 3-year financial forecast, including startup costs (cleaning supplies, insurance),
            pricing strategy (per clean, or by property size), and projected revenue and profit.
            Use realistic numbers for a solo operator starting out, with plans to hire help.
        """
    }
    
    # Instantiate your crew and kick it off.
    # The output will now use the built-in verbose logging.
    crew_result = EliteCrew().crew().kickoff(inputs=inputs)

    print("\n\n########################")
    print("## Crew Final Result:")
    print("########################\n")
    print(crew_result)


if __name__ == "__main__":
    run()

