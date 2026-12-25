import discord
import time
from discord.ext import commands



#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class SpywareCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.Cog.listener()
    async def on_message_delete(self,message):
        guild = message.guild
        logs = guild.get_channel(1581368970429075668)
        async for entry in message.guild.audit_logs(
                limit=5,
                action=discord.AuditLogAction.message_delete
        ):
         if entry.target.id == message.author.id:
                deleter = entry.user

                channel = message.channel
                timestamp = int(time.time())
                embed = discord.Embed(
                title="🗑️message supprimé",
                description=f"le message: ``{message.content}`` a été supprimé par {deleter} dans <#{channel.id}>",
                colour=0xff0000
            )
                embed.add_field(name="info supplémentaires",
                            value=f"il a été écrit par {message.author} et supprimé il y a <t:{timestamp}:R> ")
                embed.set_author(name="suppression de messages",
                                 icon_url="https://cdn.discordapp.com/attachments/1536991563350278156/1585713121195073607/461729-trash.png?ex=6b2ffb6d&is=6b2ea9ed&hm=b827aa96d5369a9533b2dff64840e8c8f7f6da90c4d76264ec010400e0ed5878&")
                await logs.send(embed=embed)
                break
    @commands.Cog.listener()
    async def on_message_edit(self,before,after):

        guild = before.guild
        logs = guild.get_channel(1581368970429075668)
        channel = before.channel
        timestamp = int(time.time())
        embed = discord.Embed(
            title="🖊️message modifié",
            description=f"le message: ``{before.content}`` a été modifié et est passé a {after.content} par {before.author} dans <#{channel.id}>",
            colour=0xff0000
        )
        embed.add_field(name="info supplémentaires",
                        value=f"modifié il y a <t:{timestamp}:R> ")
        embed.set_author(name="modification de messages",
                         icon_url="https://cdn.discordapp.com/attachments/1536991563350278156/1586087522889502751/1320-pepe-noted.gif?ex=6b30069d&is=6b2eb51d&hm=2a33cebd1d6af0773459fead011fb8cf38ad89b057df6ca1a542d53377f4957d&")
        await logs.send(embed=embed)






async def setup(bot):
    await bot.add_cog(SpywareCogs(bot))
