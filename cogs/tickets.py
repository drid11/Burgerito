
from discord.ext import commands
import discord
#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class TicketsCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @commands.command(name="tickets")
    async def tickets(self,ctx):
        class Menu(discord.ui.Select):
            def __init__(self):
                options = [
                    discord.SelectOption(
                        label="vol de contenu",
                        description="donnes un maximum d'info sur le vol fait et le membre qui l'a fait ",

                    ),
                    discord.SelectOption(
                        label="comportement suspect",
                        description="signales un membre qui a un comportement qui ne respecte pas les règles du serveur",

                    ),
                    discord.SelectOption(
                        label="problème avec la modération",
                        description="signale un problème avec un staff afin que la team de modération résolve le conflit",

                    ),
                    discord.SelectOption(
                        label="incompréhension de sanction",
                        description="si tu n'as pas compris pourquoi tu as reçu une sanction",

                    ),
                    discord.SelectOption(
                        label="autre",
                        description="merci de donner un maximum d'informations sur ton problème",

                    )
                ]
                super().__init__(placeholder="raison de ton ticket", min_values=1, max_values=1, options=options)

            async def callback(self, interaction: discord.Interaction):
                GUILD = self.bot.get_guild(1579460792619761717)

                await interaction.response.send_message('ticket ouvert', ephemeral=True)
                mm = interaction.user

                member = interaction.user.display_name

                overwrites = {GUILD.default_role: discord.PermissionOverwrite(view_channel=False)}

                channel = await GUILD.create_text_channel(f'ticket de {member}', overwrites=overwrites)
                await channel.send(f"ouverture du salon de recrutement <@{interaction.user.id}> <@{applicant.id}>")
                perms = channel.overwrites_for(mm)
                perms.send_messages = True
                perms.view_channel = True
                await channel.set_permissions(mm, overwrite=perms)
                overwrites = {GUILD.default_role: discord.PermissionOverwrite(view_channel=False)}

                channel = await GUILD.create_text_channel(f'recrutement de {member}', overwrites=overwrites)
                await channel.send(f"ouverture du salon de recrutement <@{interaction.user.id}> <@{applicant.id}>")
                perms = channel.overwrites_for(mm)
                perms.send_messages = True
                perms.view_channel = True
                await channel.set_permissions(mm, overwrite=perms)

        class MenuView(discord.ui.View):
         def __init__(self):
             super().__init__()
             self.add_item(Menu())

        channel = ctx.channel.id
        if channel == 1580282463262081237:
            embed = discord.Embed(title="TICKETS",
                                  description="ouvre ton ticket avec le staff,reste respectueux dans ton ticket en ne mentionne pas de modérateurs,tu seras pris en charge très rapidement\ntout abus de ticket sera puni\n# raisons pour ouvrir ton ticket:\n**- vol de contenu**: donnes un maximum d'info sur le vol fait et le membre qui l'a fait \n**- comportement suspect**: signales un membre qui a un comportement qui ne respecte pas les règles du serveur\n**- problème avec la modération**: signale un problème ou un accro avec un staff afin que la team de modération résolve le conflit le plus rapidement possible\n**- incompréhension de sanction**: si tu n'as pas compris pourquoi tu as reçu une sanction\n**- autre**: merci de donner un maximum d'informations sur ton problème",
                                  colour=0x00b0f4)
            await ctx.send(embed=embed,view=MenuView())
        else:
            await ctx.reply('pas le bon salon, je suis pas content !!!!!!!! tu remplis ma console d\'erreurs ;-;')


async def setup(bot):
    await bot.add_cog(TicketsCogs(bot))
