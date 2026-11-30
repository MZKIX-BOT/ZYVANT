import os, discord, asyncio
from discord.ext import commands
from discord.ui import View, Button, Select

TOKEN = os.getenv("TOKEN")
PANEL_CHANNEL_ID = 1480482138829754388
CATEGORY_ID = 1449016364558843924

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

GOLD = 0xD4AF37

class TicketControl(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="✦ Tutup Ticket", style=discord.ButtonStyle.danger, custom_id="close_lux", emoji="🔒")
    async def close(self, interaction: discord.Interaction, button: Button):
        embed = discord.Embed(
            title="✦ TICKET DITUTUP",
            description=f"Ticket ditutup oleh {interaction.user.mention}\nTerima kasih sudah order di **ZYVANT STORE** 🤍",
            color=GOLD
        )
        embed.set_footer(text="✦ project by mipi store ✦")
        await interaction.response.send_message(embed=embed)
        await asyncio.sleep(3)
        await interaction.channel.delete()

    @discord.ui.button(label="✦ Claim", style=discord.ButtonStyle.secondary, custom_id="claim_lux", emoji="👑")
    async def claim(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message(f"✦ Ticket ini di-handle oleh {interaction.user.mention} - Admin ZYVANT STORE")

class OrderSelect(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Robux Visend", emoji="⚡", description="Order Robux Visend - Fast & Murah"),
            discord.SelectOption(label="Robux TCC", emoji="💎", description="Order Robux TCC - Terpercaya"),
            discord.SelectOption(label="Item Limited", emoji="👑", description="Order Item Limited Roblox"),
            discord.SelectOption(label="Robux Via Komunitas", emoji="👥", description="Order Robux Via Komunitas"),
        ]
        super().__init__(placeholder="✦ Pilih Layanan ZYVANT STORE...", options=options, custom_id="select_lux")

    async def callback(self, interaction: discord.Interaction):
        guild = interaction.guild
        category = guild.get_channel(CATEGORY_ID)
        for ch in guild.channels:
            if ch.name == f"ticket-{interaction.user.name.lower()}":
                await interaction.response.send_message(f"Lu udah punya ticket di {ch.mention} ✨", ephemeral=True)
                return
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
            guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
        }
        channel = await guild.create_text_channel(name=f"ticket-{interaction.user.name}", category=category, overwrites=overwrites)
        embed = discord.Embed(
            title="✦ SELAMAT DATANG DI ZYVANT STORE",
            description=f"Hai {interaction.user.mention} 🤍\n\n**Layanan:** `{self.values[0]}`\n\nSilahkan isi format order:\n```\nUsername Roblox :\nNominal / Item :\nMetode Pembayaran :\n```\nAdmin akan segera melayani Anda.",
            color=GOLD
        )
        embed.set_footer(text="✦ project by mipi store ✦")
        await channel.send(embed=embed, view=TicketControl())
        await channel.send(content="✦ project by mipi store ✦")
        await interaction.response.send_message(f"✦ Ticket lu udah dibuat di {channel.mention}", ephemeral=True)

class PanelView(View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(OrderSelect())

async def send_panel(channel):
    embed = discord.Embed(
        title="✦ ─── ZYVANT STORE ─── ✦",
        description="**Premium Ticket System**\n\nSelamat datang di layanan eksklusif kami.\nSilahkan pilih layanan di bawah untuk memulai.\n\n> ⚡ **Robux Visend**\n> 💎 **Robux TCC**\n> 👑 **Item Limited**\n> 👥 **Robux Via Komunitas**",
        color=GOLD
    )
    embed.set_footer(text="✦ project by mipi store ✦")
    await channel.send(content="✦ project by mipi store ✦", embed=embed, view=PanelView())

@bot.event
async def on_ready():
    print(f"{bot.user} Online!")
    bot.add_view(PanelView())
    bot.add_view(TicketControl())
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash command")
    except Exception as e:
        print(e)
    # AUTO PANEL - GA PERLU KETIK /panel LAGI
    ch = bot.get_channel(PANEL_CHANNEL_ID)
    if ch:
        # Cek apakah panel udah ada, biar ga numpuk
        found = False
        async for msg in ch.history(limit=20):
            if msg.author == bot.user and msg.embeds:
                if "ZYVANT STORE" in str(msg.embeds[0].title):
                    found = True
                    break
        if not found:
            await send_panel(ch)
            print("Panel auto dikirim!")
        else:
            print("Panel udah ada, ga dikirim lagi")

@bot.tree.command(name="panel", description="Kirim panel ticket ZYVANT STORE")
async def panel_slash(interaction: discord.Interaction):
    await send_panel(interaction.channel)
    await interaction.response.send_message("✦ Panel ZYVANT STORE berhasil dikirim!", ephemeral=True)

@bot.command()
async def panel(ctx):
    await send_panel(ctx.channel)

bot.run(TOKEN)
