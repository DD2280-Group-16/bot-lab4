from discord.ext.commands import Cog, command

from bot.bot import Bot


class GitHubStats(Cog):
    def __init__(self, bot: Bot) -> None:
        self.bot = bot

    @command(name="github_stats")
    async def ping(self, ctx) -> None:
        await ctx.send("Tormod's Crypt: Draw a card. If you can't, you did. No you didn't.")

    async def repo_exists(self, repo: str) -> bool:
        """
        Checks if a repository exists on GitHub.

        Args:
            repo (str): The repository name in 'owner/repo' format (e.g., 'python-discord/bot').
        """
        url = f"https://api.github.com/repos/{repo}"
        headers = {"Authorization": f"token {Keys.github}"}

        async with self.bot.http_session.get(url, headers=headers) as response:
            return response.status == 200

async def setup(bot: Bot) -> None:
    await bot.add_cog(GitHubStats(bot))
