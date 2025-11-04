import asyncio

from browser_use import Agent


async def main():
    agent = Agent(
        headless=True,  # safer for environments without GUI
        browser_args=["--no-sandbox", "--disable-dev-shm-usage"],
    )
    await agent.run("Visit https://example.com")


if __name__ == "__main__":
    asyncio.run(main())
