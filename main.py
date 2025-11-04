import asyncio

from browser_use import Agent


async def main():
    agent = Agent(
        headless=True, browser_args=["--no-sandbox", "--disable-dev-shm-usage"]
    )

    instructions = """
    1. Visit https://prime.urbanpiper.com/
    2. Log in using the following credentials:
       - Email: your_email@example.com
       - Password: your_password_here
    3. Wait for the dashboard to load.
    4. Click on 'More'.
    5. Then click 'Store Reports'.
    6. Search for 'Order Transactions'.
    7. Click on 'Order Transactions'.
    8. Set the date filter to today's date.
    9. Click 'Download'.
    10. Go back and select 'Item Wise Order Transactions'.
    11. Again set the date filter and click 'Download'.
    """

    result = await agent.run(instructions)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
