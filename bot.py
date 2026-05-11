import discord
from discord.ext import commands

# INTENTS
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ID RUOLO VERIFICATO
ROLE_ID = 1502705694300962837


# 🔘 VIEW PERSISTENTE (IMPORTANTISSIMO)
class VerifyView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="✅ Verificati",
        style=discord.ButtonStyle.green,
        custom_id="verify_button"
    )
    async def verify_button(self, interaction: discord.Interaction, button: discord.ui.Button):

        role = interaction.guild.get_role(ROLE_ID)

        if role is None:
            await interaction.response.send_message(
                "❌ Ruolo non trovato",
                ephemeral=True
            )
            return

        if role in interaction.user.roles:
            await interaction.response.send_message(
                "👍 Sei già verificato",
                ephemeral=True
            )
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(
                "✅ Ora sei verificato!",
                ephemeral=True
            )


# 🚀 BOT ONLINE
@bot.event
async def on_ready():
    bot.add_view(VerifyView())  # 🔥 FIX INTERAZIONI DOPO RIAVVIO
    print(f"Bot online: {bot.user}")


# 👋 BENVENUTO
@bot.event
async def on_member_join(member):

    channel = discord.utils.get(member.guild.text_channels, name="verify")

    if channel:
        await channel.send(
            f"👋 Benvenuto {member.mention}!\n"
            f"Clicca il bottone per verificarti."
        )


# 🧾 PANNELLO VERIFICA
@bot.command()
async def pannello(ctx):

    embed = discord.Embed(
        title="🔒 Verifica Server",
        description="Premi il bottone qui sotto per verificarti.",
        color=discord.Color.green()
    )

    await ctx.send(embed=embed, view=VerifyView())


# 🔑 TOKEN
bot.run("MTUwMjY5OTk4MjM4MDA3MzExMQ.GgqQG4.78h0vY53SDGrpAUgoOZNpFc5kPLXJA4Og-6b1k")