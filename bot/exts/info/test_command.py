from discord.ext.commands import Cog, Context, command

from bot.bot import Bot


class TestCommand(Cog):
    """Simple test command."""

    def __init__(self, bot: Bot) -> None:
        self.bot = bot

    @command(name="test")
    async def test_command(self, ctx: Context) -> None:
        """Sends 'Hello World!' 10 times."""
        message = "\n".join(["Hello World!"] * 10)
        await ctx.send(message)


async def setup(bot: Bot) -> None:
    """Load the TestCommand cog."""
    await bot.add_cog(TestCommand(bot))
