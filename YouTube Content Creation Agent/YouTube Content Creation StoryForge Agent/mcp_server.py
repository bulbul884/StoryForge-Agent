
import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from tavily import TavilyClient
from mcp.server.fastmcp import FastMCP


# 1. Find project root
ROOT_DIR = Path(__file__).resolve().parents[2]

# 2. Load API keys from root .env
load_dotenv(ROOT_DIR / ".env", override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GEMINI_API_KEY or not TAVILY_API_KEY:
    raise RuntimeError(
        "API keys missing. Check the root .env file."
    )

# 3. Initialize API clients
gemini_client = genai.Client(api_key=GEMINI_API_KEY)
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

MODEL_SCRIPT = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)

# 4. Create MCP server
mcp = FastMCP("Video Script Generator")


# 5. Search function
def search_web(query: str) -> str:

    response = tavily_client.search(
        query=query,
        max_results=3,
        topic="general"
    )

    results = response.get("results", [])

    if not results:
        return ""

    information = []

    for item in results:
        information.append(
            f"Title: {item.get('title', '')}\n"
            f"Content: {item.get('content') or item.get('snippet', '')}\n"
            f"URL: {item.get('url', '')}"
        )

    return "\n\n".join(information)


# 6. Tool 1: Latest information
@mcp.tool()
async def get_latest_info_mcp(query: str) -> str:
    """Search the web and return latest information."""

    if not query.strip():
        return "Please enter a topic to search."

    try:
        information = await asyncio.wait_for(
            asyncio.to_thread(search_web, query),
            timeout=20
        )

        if not information:
            return "No information found."

        return information

    except asyncio.TimeoutError:
        return "Tavily search timed out. Please try again."

    except Exception as error:
        return f"Search error: {str(error)}"


# 7. Tool 2: Generate video script
@mcp.tool()
async def get_video_script_mcp(query: str) -> str:
    """Search a topic and generate a short video script."""

    if not query.strip():
        return "Please enter a topic."

    try:
        # Search web
        information = await asyncio.wait_for(
            asyncio.to_thread(search_web, query),
            timeout=20
        )

        if not information:
            return "No information found for this topic."

        # Create prompt
        prompt = f"""
You are a professional short-video scriptwriter.

Create an engaging YouTube Shorts or Instagram Reels script.

Requirements:
- Start with a strong hook.
- Use simple conversational language.
- Keep it around 100-120 words.
- Use the research information below.
- End with a call to action.
- Return only the video script.

Topic: {query}

Research:
{information}
"""

        # Generate script
        response = await asyncio.wait_for(
            asyncio.to_thread(
                gemini_client.models.generate_content,
                model=MODEL_SCRIPT,
                contents=prompt
            ),
            timeout=35
        )

        if response and response.text:
            return response.text.strip()

        return "Gemini returned an empty response."

    except asyncio.TimeoutError:
        return "Request timed out. Please try again."

    except Exception as error:
        return f"Script generation error: {str(error)}"


# 8. Run MCP server
if __name__ == "__main__":
    mcp.run(transport="stdio")
