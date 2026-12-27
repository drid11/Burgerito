import discord
import time
from discord.ext import commands
from discord.ui import Button,View


#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class SpywareCogs(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message_delete(self, message):

        guild = message.guild

        if guild == None:
            return

        logs = guild.get_channel(1581368970429075668)

        if logs == None:
            return

        deleter = "inconnu"
        try:
            async for entry in guild.audit_logs(
                limit=5,
                action=discord.AuditLogAction.message_delete
            ):
                if entry.target and entry.target.id == message.author.id:
                    deleter = entry.user
                    break

        except discord.Forbidden:
            pass

        except discord.HTTPException:
            pass

        timestamp = int(time.time())

        embed = discord.Embed(
            title="🗑️ message supprimé",
            description=(
                f"**Auteur :** {message.author.mention}\n"
                f"**Supprimé par :** {deleter}\n"
                f"**Salon :** {message.channel.mention}\n\n"
                f"**Contenu du message :**\n"
                f"{message.content[:3500] or 'message vide ou indisponible'}"
            ),
            colour=0xff0000
        )

        embed.add_field(
            name="info supplémentaires",
            value=f"il a été supprimé il y a <t:{timestamp}:R>"
        )

        embed.set_author(
            name="suppression de messages",
            icon_url="https://cdn.discordapp.com/attachments/1536991563350278156/1585713121195073607/461729-trash.png"
        )

        await logs.send(embed=embed)

    @commands.Cog.listener()
    async def on_message_edit(self, before, after):

        guild = before.guild

        if guild == None:
            return

        if before.content == after.content:
            return

        logs = guild.get_channel(1581368970429075668)

        if logs == None:
            return

        timestamp = int(time.time())

        embed = discord.Embed(
            title="🖊️message modifié",
            description=(
                f"**Auteur :**{before.author.mention}\n"
                f"**Salon:**{before.channel.mention}\n\n"
                f"**Ancien message:**\n"
                f"{before.content[:1500] or 'vide'}\n\n"
                f"**Nouveau message :**\n"
                f"{after.content[:1500] or 'vide'}\n\n"
                f"[voir le message]({after.jump_url})"
            ),
            colour=0xFFA500
        )

        embed.add_field(
            name="info supplémentaires",
            value=f"modifié il y a <t:{timestamp}:R>"
        )

        embed.set_author(
            name="modification de messages",
            icon_url="https://cdn.discordapp.com/attachments/1536991563350278156/1586087522889502751/1320-pepe-noted.gif"
        )

        await logs.send(embed=embed)



    @commands.Cog.listener()
    async def on_message(self,message):
            if message.author != self.bot.user:
             class Reponse(discord.ui.Modal, title="Répondre au membre"):
                contenu = discord.ui.TextInput(
                    label="Contenu du message",
                    placeholder="variable utile: {author.display_name} nom de l'auteur du msg"
                )

                async def on_submit(self, interaction: discord.Interaction):
                    await author.send(self.contenu)
                    await interaction.response.send_message(f"vous avez envoyé ```{self.contenu}``` a {author.mention}")

             if message.guild is None:


                 reponse_btn= Button(label='lui répondre', style=discord.ButtonStyle.primary)
                 timestamp = int(time.time())

                 content=message.content
                 author = message.author
                 logs = self.bot.get_channel(1581368970429075668)

                 async def btn_reponse_callback (interaction):
                    await interaction.response.send_modal(Reponse())




                 embed=discord.Embed(
                    title=f"le membre {author} a Dm burgerito",
                    description=f"il nous a envoyé ceci : ```{content}```<t:{timestamp}:R>,vous pouvez lui répondre ou ignorer son mp",
                    colour= 0x5539CC
                )
                 embed.set_author(name="message privé au bot",
                                 icon_url="https://cdn.discordapp.com/attachments/1536991563350278156/1586430399033385001/491418-red-envelope.gif?ex=6b3145f1&is=6b2ff471&hm=6de1d7261dfc6883ae4c84a7630500ef5e36ce0beb9d703f55fecb1791b1bf64&")
                 reponse_btn.callback= btn_reponse_callback
                 view= View()
                 view.add_item(reponse_btn)
                 await logs.send(embed=embed,view=view)






async def setup(bot):
    await bot.add_cog(SpywareCogs(bot))
