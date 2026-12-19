# import modules
from ddgs import DDGS
from interface import select_option
import argparse
import logging

# Set Search Engines

SEARCH_ENGINES = [
    "auto",
    "duckduckgo",
    "brave",
    "grokipedia",
    "mojeek",
    "startpage",
    "wikipedia",
    "yahoo",
    "annasarchive",
]

# Parser Part 
parser = argparse.ArgumentParser(description="A lightweight command-line utility for web searching")

parser.add_argument("-q", "--query", type=str, required=True, help="Search Query")
parser.add_argument("-m", "--max-results", type=int, default=3, help="Maximum Results")
parser.add_argument("-r", "--region", type=str, default="wt-wt", help="Set search region")
parser.add_argument("-a", "--address", type=str, default=None, help="Search within a specific website")
parser.add_argument("-se", "--search-engine", type=str, default="auto", help="Select Search Engine")

args = parser.parse_args()

# --address Part
if args.address:
    query = f"site:{args.address} {args.query}"
else:
    query = args.query

# -se select Part
search_engine = args.search_engine
if isinstance(search_engine, str) and search_engine.strip().lower() == "select":
    search_engine = select_option(SEARCH_ENGINES, prompt="Select a Search Engine:")

# Logging Part
logging.basicConfig(
    filename=".wsearchlog.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# Main Code (Web Search)
try:
    with DDGS() as ddgs:
        results = ddgs.text(query=query, max_results=args.max_results, region=args.region, backend=args.search_engine)
        labels = [f"{item.get('title', 'No title')} - {item.get('href', '')}" for item in results]
        selected = select_option(labels, prompt="Select a result:")
        for item in results:
            print(f"Title: {item.get('title')}\n")
            print(f"Description:  {item.get('body')}\n")
            print(f"Link: {item.get('href')}\n")
            print("-" * 50)
except:
    logging.exception("Web Search Failed")
    print("Search failed. Check the log file for details.")
