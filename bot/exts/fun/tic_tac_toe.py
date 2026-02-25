import discord
from discord import ButtonStyle, Interaction
from discord.ext.commands import Cog, Context, command

from bot.bot import Bot
from bot.log import get_logger

log = get_logger(__name__)

class TicTacToeButton(discord.ui.Button):
    """A single TicTacToe Button."""

    def __init__(self, row: int, col: int):
        super().__init__(
            label="_",
            style=ButtonStyle.secondary,
            row=row,
            custom_id=f"ttt{row+1}{col+1}",
        )
        self.row_index = row
        self.col_index = col

    async def callback(self, interaction: Interaction) -> None:
        """
        Handle a button click in the Tic Tac Toe game.

        Updates the button label and style based on whose turn it is.
        Prevents overwriting an already selected square.
        """
        view: TicTacTieView = self.view # type: ignore[assignment]

        if self.label != "_":
            await interaction.response.send_message(
                "That spot is taken!",
                ephemeral=True,
            )
            return

        # Determine turn
        xs = sum(button.label == "X" for button in view.children)
        os = sum(button.label == "O" for button in view.children)

        x_turn = xs <= os

        self.label = "X" if x_turn else "O"
        self.style = (
            ButtonStyle.success if x_turn else ButtonStyle.danger
        )

        await interaction.response.edit_message(view=view)

class TicTacTieView(discord.ui.View):
    """View containing the 3x3 Grid."""

    def __init__(self):
        super().__init__(timeout=None)

        for row in range(3):
            for col in range(3):
                self.add_item(TicTacToeButton(row, col))

class TicTacToe(Cog):
    """TicTacToe Game."""

    def __init__(self, bot: Bot):
        self.bot = bot

    @command(name="tictactoe", aliases=("ttt",))
    async def tictactoe_command(self, ctx: Context) -> None:
        """Start a TicTacToeGame."""
        log.info(f"TicTacToe started by {ctx.author}")

        view = TicTacTieView()
        await ctx.send("Here we go!", view=view)


async def setup(bot: Bot) -> None:
    """Load the TicTacToe Cog."""
    await bot.add_cog(TicTacToe(bot))
