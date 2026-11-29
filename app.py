# import modules
from ddgs import DDGS
import argparse
import logging

# Parser Part 
parser = argparse.ArgumentParser(description="A lightweight command-line utility for web searching")

parser.add_argument("-q", "--query", type=str, required=True, help="Search Query")
parser.add_argument("-m", "--max-results", type=int, default=3, help="Maximum Results")
parser.add_argument("-r", "--region", type=str, default="wt-wt", help="Set search region")
parser.add_argument("-a", "--address", type=str, default=None, help="Search within a specific website")
parser.add_argument("-se", "--search-engine", type=str, default="yahoo", help="Select Search Engine")

args = parser.parse_args()

if args.address:
    query = f"site:{args.address} {args.query}"
else:
    query = args.query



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
        for item in results:
            print(f"Title: {item.get('title')}\n")
            print(f"Description:  {item.get('body')}\n")
            print(f"Link: {item.get('href')}\n")
            print("-" * 50)
except:
    logging.exception("Web Search Failed")
    print("Search failed. Check the log file for details.")