from discord.ext.commands import Cog, command

from bot.bot import Bot


class GitHubStats(Cog):
    def __init__(self, bot: Bot) -> None:
        self.bot = bot

    @command(name="github_stats")
    async def ping(self, ctx) -> None:
        await ctx.send("Tormod's Crypt: Draw a card. If you can't, you did. No you didn't.")


async def setup(bot: Bot) -> None:
    await bot.add_cog(GitHubStats(bot))
