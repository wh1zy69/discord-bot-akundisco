import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}.")


@bot.command()
async def ping(ctx: commands.Context) -> None:
    """Responde con 'Pong!' para comprobar que el bot funciona."""
    await ctx.send("Pong!")


class RequestExchangeButton(discord.ui.Button):
    """Botón que responde con un mensaje temporal indicando que la función está en desarrollo."""

    def __init__(self) -> None:
        super().__init__(label="Request Exchange", style=discord.ButtonStyle.primary)

    async def callback(self, interaction: discord.Interaction) -> None:  # type: ignore[override]
        await interaction.response.send_message(
            "Exchange request feature coming soon.", ephemeral=True
        )


class ExchangeView(discord.ui.View):
    """Vista con botones para la información de intercambio."""

    def __init__(self) -> None:
        super().__init__(timeout=None)
        self.add_item(
            discord.ui.Button(
                label="View TOS",
                url="https://example.com/tos",
            )
        )
        self.add_item(RequestExchangeButton())


@bot.command()
async def exchange(ctx: commands.Context) -> None:
    """Muestra la información de 7 Exchange con botones."""

    description = (
        "7 Exchange offers a secure and trusted platform for converting your fiat currency into "
        "cryptocurrency—ensuring competitive rates and top-tier security every step of the way.\n\n"
        "Before getting started, please take a moment to review our Terms of Service and Fee rates.\n\n"
        "Ready to begin your exchange? Simply click the button below to open a support ticket. "
        "Our system is designed as a secure intermediary—our dedicated team oversees every transaction "
        "to ensure a seamless and reliable experience."
    )

    embed = discord.Embed(
        title="Welcome to 7 Exchange",
        description=description,
        color=discord.Color.blurple(),
    )

    await ctx.send(embed=embed, view=ExchangeView())


if __name__ == "__main__":
    bot.run(TOKEN)
