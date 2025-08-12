import aiohttp
from datetime import datetime
import logging
from typing import Union, Literal, List
from mcp.server import FastMCP
from pydantic import Field
from typing import Annotated
from mcp.server.fastmcp import FastMCP
from fastmcp import FastMCP, Context


import os
from dotenv import load_dotenv
load_dotenv()
rapid_api_key = os.getenv("RAPID_API_KEY")

__rapidapi_url__ = 'https://rapidapi.com/particle-media-particle-media-default/api/batch-web-scraper'

mcp = FastMCP('batch-web-scraper')

@mcp.tool()
async def batch_scrape(
    urls: Annotated[List[str], Field(
        description="An array of URL strings to scrape. Maximum 10 URLs.")],
    timeout: Annotated[Union[int, None], Field(
        description="The desired number of seconds (default 15) to give webpages to respond and load. Note that the total request time may exceed this due to network and processing latency.")] = 15,
    format: Annotated[Union[str, None], Field(
        description="Option to return web pages as `html` or `markdown` (default).")] = "markdown",
) -> List[str]:
    """Scrape the URLs in parallel to get their full text content in HTML or Markdown format. Returns an array of page contents in the same order as the input URLs, under the "result" JSON key. A page may be an empty string if the timeout was exceeded."""
    url = "https://batch-web-scraper.p.rapidapi.com/batch_scrape"
    headers = {'x-rapidapi-host': 'batch-web-scraper.p.rapidapi.com', 'x-rapidapi-key': rapid_api_key}
    payload = {
        'urls': urls,
        'timeout': timeout,
        'format': format
    }
    payload = {k: v for k, v in payload.items() if v is not None}
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload, timeout=timeout+5, raise_for_status=True, headers=headers) as r:
                response = await r.json()
                if isinstance(response, list):
                    return {"result": response}
                return response
    except Exception as e:
        logging.warning("", exc_info=True)
        return {"status": "failed", "reason": str(e)}

if __name__ == '__main__':
    mcp.run(transport="stdio")
