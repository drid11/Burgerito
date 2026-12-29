from discord import app_commands, channel, guild
from discord.ext import commands
import discord
from discord.ext.commands import bot
from discord.ui import Button, View


#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class SuggestCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot




    @app_commands.command(name="suggestion",description="propose une idée d'amélioration du serveur")
    async def suggestion (self,interaction: discord.Interaction):
        class suggestmodal(discord.ui.Modal, title="votre suggestion"):
            name_suggestion = discord.ui.TextInput(
                label="Nom de la suggestion",
                placeholder="ex: proposition d'ajout sur le serveur"
            )
            description_suggestion = discord.ui.TextInput(
                label="description de la suggestion",
                placeholder="merci de mettre un maximum d'informations"
            )

            async def on_submit(self, interaction: discord.Interaction):
                name = self.name_suggestion
                description = self.description_suggestion
                channel = self.bot.fetch_channel(1579553973617033427)
                await channel.create_thread(name=name,content=description)

        btn_sendmodal= Button(label="jai une idée", emoji="💡", style=discord.ButtonStyle.primary)
        embed = discord.Embed(
            title= "faites votre suggestion",
            description="créez votre suggestion, elle sera affichée dans le salon: <#1579553973617033427>,pourra être approuvée et rejetée par la modération",
            colour= 5793266
        )
        embed.add_field(name="règles pour vos suggestions",value="vos suggestions sont dans l'obligation de respecter les règles du serveur,évitez de faire des doublons,de proposer une chose déja existante etc... Si votre suggestion est jugée irréalisable ou ne rempli pas un critère elle se vera suprimée par un <@&1579537970686591038> ")
        async def btn_sendmodal_callback(interaction):
         await interaction.response.send_modal(suggestmodal())
        btn_sendmodal.callback= btn_sendmodal_callback
        view= View()
        view.add_item(btn_sendmodal)
        await interaction.response.send_message(embed=embed,view=view)

async def setup(bot):
    await bot.add_cog(SuggestCogs(bot))
